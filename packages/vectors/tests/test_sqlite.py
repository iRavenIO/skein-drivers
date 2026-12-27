"""`SqliteVectors` with the real extension. Skipped where Python cannot load extensions."""

from __future__ import annotations

import math
import random
import sqlite3
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import run_flow

from skein_drivers_vectors import SqliteVectors

Make = Callable[..., SqliteVectors]
PROJECT = Path(__file__).parent / "project"
EAST, NORTH, WEST = [1.0, 0.0], [0.0, 1.0], [-1.0, 0.0]


def ids(hits: list[Any]) -> list[str]:
    return [hit.id for hit in hits]


def refused(call: Callable[[], Any]) -> str:
    with pytest.raises(DriverError) as error:
        call()
    assert (error.value.kind, error.value.retryable) == ("invalid_request", False)
    return error.value.message


def test_the_nearest_come_first(make: Make) -> None:
    driver = make()
    driver.upsert("n.db", "notes", ["e", "n", "w"], [EAST, NORTH, WEST], [{"x": 1}, {}, {}])
    hits = driver.query("n.db", "notes", [2.0, 0.2], k=2)
    assert ids(hits) == ["e", "n"]
    assert hits[0].distance == pytest.approx(1 - 2 / math.hypot(2, 0.2), abs=1e-6)
    assert hits[0].metadata == {"x": 1}
    assert ids(driver.query("n.db", "notes", EAST, k=10)) == ["e", "n", "w"]
    assert driver.count("n.db", "notes") == 3


def test_the_metric_l2_gives_the_distance_and_not_its_square(make: Make) -> None:
    driver = make(metric="l2")
    driver.upsert("n.db", "notes", ["far", "near"], [[3.0, 4.0], [0.0, 1.0]])
    hits = driver.query("n.db", "notes", [0.0, 0.0])
    assert [(h.id, h.distance) for h in hits] == [("near", 1.0), ("far", 5.0)]


def test_an_id_that_is_there_gets_the_new_vector(make: Make) -> None:
    driver = make()
    for _ in range(2):  # the same call again changes nothing
        driver.upsert("n.db", "notes", ["a", "b"], [EAST, NORTH], [{"v": 1}, {}])
    driver.upsert("n.db", "notes", ["a"], [WEST])
    assert driver.count("n.db", "notes") == 2
    hits = driver.query("n.db", "notes", WEST, k=5)
    assert ids(hits) == ["a", "b"] and hits[0].metadata == {}


def test_delete(make: Make) -> None:
    driver = make()
    driver.upsert("n.db", "notes", ["a", "b"], [EAST, NORTH])
    driver.delete("n.db", "notes", ["a", "unknown"])
    assert driver.count("n.db", "notes") == 1
    assert ids(driver.query("n.db", "notes", EAST)) == ["b"]


def test_collections_are_apart(make: Make) -> None:
    driver = make()
    driver.upsert("n.db", "notes", ["a"], [EAST])
    driver.upsert("n.db", "order", ["a", "b"], [[1.0, 2.0, 3.0], [1.0, 0.0, 0.0]])  # an SQL word
    driver.upsert("n.db", "notes_meta", ["z"], [EAST])  # like the table of `notes`
    assert [driver.count("n.db", c) for c in ("notes", "order", "notes_meta")] == [1, 2, 1]


VALUES: list[dict[str, Any]] = [
    {"n": 1},
    {"n": True},
    {"n": "1"},
    {"n": None},
    {},
    {"n": 1.5, "a.b": "x"},
]


@pytest.mark.parametrize(
    ("where", "found"),
    [
        ({"n": 1}, ["0"]),
        ({"n": True}, ["1"]),
        ({"n": "1"}, ["2"]),
        ({"n": None}, ["3"]),
        ({"n": 1.5, "a.b": "x"}, ["5"]),
        ({"n": 1.5, "a.b": "y"}, []),
        ({"' OR 1 --": "x"}, []),
    ],
)
def test_where(make: Make, where: dict[str, Any], found: list[str]) -> None:
    driver = make()
    driver.upsert("n.db", "notes", [str(n) for n in range(6)], [EAST] * 6, VALUES)
    assert ids(driver.query("n.db", "notes", EAST, k=6, where=where)) == found


def test_a_warning_when_the_filter_leaves_too_few(make: Make) -> None:
    driver = make(overfetch=2)
    names = [str(n) for n in range(10)]
    vectors = [[1.0, n / 10] for n in range(10)]
    driver.upsert("n.db", "notes", names, vectors, [{"far": n > 2} for n in range(10)])
    log: Any = driver.log
    assert ids(driver.query("n.db", "notes", EAST, k=2, where={"far": True})) == ["3"]
    [warning] = [r for r in log.records if r["level"] == "warning"]
    assert warning["fields"] == {"collection": "notes", "k": 2, "found": 1, "overfetch": 2}
    log.records.clear()
    # every vector was fetched, so a larger overfetch would find no more
    assert driver.query("n.db", "notes", EAST, k=5, where={"far": "x"}) == []
    assert not [r for r in log.records if r["level"] == "warning"]


def test_a_collection_keeps_its_dimension_and_metric(make: Make) -> None:
    driver = make()
    driver.upsert("n.db", "notes", ["a"], [EAST])
    three = [1.0, 2.0, 3.0]
    text = "collection notes has vectors of 2 numbers, not 3"
    assert text in refused(lambda: driver.upsert("n.db", "notes", ["b"], [three]))
    assert text in refused(lambda: driver.query("n.db", "notes", three))
    other = make(metric="l2")
    assert "the metric cosine, not l2" in refused(lambda: other.query("n.db", "notes", EAST))


def test_what_is_not_there(make: Make, tmp_path: Path) -> None:
    driver = make()
    assert "n.db: no such file" in refused(lambda: driver.count("n.db", "notes"))
    assert "no such file" in refused(lambda: driver.delete("n.db", "notes", ["a"]))
    assert not (tmp_path / "n.db").exists()
    driver.upsert("n.db", "notes", [], [])
    assert not (tmp_path / "n.db").exists()
    driver.upsert("deep/n.db", "notes", ["a"], [EAST])
    assert "has no collection other" in refused(lambda: driver.query("deep/n.db", "other", EAST))
    (tmp_path / "text.db").write_text("not a database, but long enough to look at" * 20)
    assert "not a database" in refused(lambda: driver.count("text.db", "notes"))


def test_vectors_that_cannot_be_used(make: Make) -> None:
    zeros = refused(lambda: make().upsert("n.db", "notes", ["a"], [[0.0, 0.0]]))
    assert "a vector of zeros has no direction" in zeros
    large = refused(lambda: make().upsert("n.db", "notes", ["a", "b"], [EAST, [1e300, 0.0]]))
    assert "non-finite value" in large
    assert "has no collection" in refused(lambda: make().count("n.db", "notes"))  # nothing stayed


def test_a_file_that_another_job_is_writing(
    make: Make, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("skein_drivers_vectors.sqlite.WAIT_S", 0.05)
    driver = make()
    driver.upsert("n.db", "notes", ["a"], [EAST])
    other = sqlite3.connect(tmp_path / "n.db", isolation_level=None)
    other.execute("BEGIN IMMEDIATE")
    with pytest.raises(DriverError) as error:
        driver.upsert("n.db", "notes", ["b"], [NORTH])
    other.close()
    assert error.value.kind == "unavailable" and error.value.retryable


def test_jobs_that_write_at_the_same_time(make: Make) -> None:
    driver = make()

    def write(job: int) -> None:
        driver.upsert("n.db", "notes", [f"{job}-{n}" for n in range(20)], [EAST] * 20)

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(write, range(8)))
    assert driver.count("n.db", "notes") == 160


def test_the_approximate_index(make: Make) -> None:
    numbers = random.Random(7)
    vectors = [[numbers.gauss(0, 1) for _ in range(16)] for _ in range(700)]
    names = [str(n) for n in range(700)]
    driver = make(index="ann", nbucket=4, nprobe=4, overfetch=10)
    driver.upsert("n.db", "notes", names[:400], vectors[:400])  # too few to train
    trained = "SELECT trained FROM skein_collections"
    file = driver._resolve("n.db")
    assert sqlite3.connect(file).execute(trained).fetchone() == (0,)
    driver.upsert("n.db", "notes", names[400:600], vectors[400:600])
    assert sqlite3.connect(file).execute(trained).fetchone() == (1,)
    driver.upsert("n.db", "notes", names[600:], vectors[600:])  # into the trained index
    for n in (0, 599, 699):
        [hit] = driver.query("n.db", "notes", vectors[n], k=1)
        assert hit.id == str(n)
        assert hit.distance == pytest.approx(0, abs=1e-6)  # the real distance, not a rough one


def test_a_feature(needs_vec1: None) -> None:
    result = run_flow(PROJECT / "flows" / "notes.skein", {"vector": [0.1, 1.0]}, root=PROJECT)
    assert result.status == "passed", result.explain()
    assert result.outputs("near") == {"id": "b"}


@pytest.mark.parametrize("call", ["count", "query", "upsert"])
def test_a_locked_file_is_unavailable(
    make: Make, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, call: str
) -> None:
    driver = make()
    driver.upsert("n.db", "notes", ["e"], [EAST])
    monkeypatch.setattr("skein_drivers_vectors.sqlite.WAIT_S", 0.05)
    calls: dict[str, Callable[[], Any]] = {
        "count": lambda: driver.count("n.db", "notes"),
        "query": lambda: driver.query("n.db", "notes", EAST),  # the precheck opens the file
        "upsert": lambda: driver.upsert("n.db", "notes", ["n"], [NORTH]),
    }
    other = sqlite3.connect(tmp_path / "n.db", isolation_level=None)
    try:
        other.execute("BEGIN EXCLUSIVE")
        with pytest.raises(DriverError) as error:
            calls[call]()
    finally:
        other.close()
    assert (error.value.kind, error.value.retryable) == ("unavailable", True)


@pytest.mark.parametrize("name", ["x_vec", "X_VEC", "sqlite_a", "SQLite_a"])
def test_a_name_that_sqlite_or_vec1_takes_is_refused(make: Make, name: str) -> None:
    assert "collection" in refused(lambda: make().upsert("n.db", name, ["e"], [EAST]))


@pytest.mark.parametrize(
    "call",
    [
        lambda d: d.upsert("n.db", "notes", ["a"], [[10**400, 1.0]]),
        lambda d: d.upsert("n.db", "notes", ["a"], [[1e39, 1.0]]),
        lambda d: d.upsert("n.db", "notes", ["a"], [[1e-60, 0.0]]),
        lambda d: d.upsert("n.db", "notes", ["\ud800"], [EAST]),
        lambda d: d.query("n.db", "notes", EAST, where={"v": 2**70}),
        lambda d: d.query("n.db", "notes", EAST, where={"v": math.nan}),
        lambda d: d.query("n.db", "notes", EAST, k=2**70),
    ],
    ids=["huge", "over-32-bit", "zero-in-32-bit", "surrogate", "where-huge", "where-nan", "k"],
)
def test_a_value_that_does_not_fit_is_refused(make: Make, call: Callable[[Any], Any]) -> None:
    driver = make()
    driver.upsert("n.db", "notes", ["e"], [EAST])
    refused(lambda: call(driver))


def test_upsert_checks_the_metric_again_under_the_lock(
    make: Make, monkeypatch: pytest.MonkeyPatch
) -> None:
    make(metric="l2").upsert("n.db", "notes", ["e"], [EAST])
    late = make()
    # as when the other job made the collection after the precheck
    monkeypatch.setattr(late, "precheck", lambda capability, params: None)
    assert "metric l2" in refused(lambda: late.upsert("n.db", "notes", ["z"], [[0.0, 0.0]]))


@pytest.mark.parametrize("where", [None, {"v": 1}])
def test_a_warning_when_the_index_gives_too_few(make: Make, where: dict[str, Any] | None) -> None:
    driver = make(index="ann", nbucket=4)
    names = [str(n) for n in range(600)]
    driver.upsert("n.db", "notes", names, [EAST] * 600, [{"v": 1}] * 600)
    log: Any = driver.log
    log.records.clear()
    found = driver.query("n.db", "notes", NORTH, k=600, where=where)
    assert len(found) < 600
    [warning] = [r for r in log.records if r["level"] == "warning"]
    assert "nprobe" in warning["message"] and warning["fields"]["found"] == len(found)
