from pathlib import Path

import pytest
from skein.testing import contract_suite, fake

from skein_drivers_files import Files, RowWriter, batched

FIXTURE = Path(__file__).parent.parent / "fixtures" / "files.yaml"

TestFakeFiles = contract_suite(Files, lambda: fake(Files, from_yaml=FIXTURE))


def test_the_contract_lists_nine_capabilities_with_their_flags() -> None:
    capabilities = {c.name: (c.read_only, c.idempotent) for c in Files.contract().capabilities}
    assert capabilities == {
        "read": (True, True),
        "rows": (True, True),
        "exists": (True, True),
        "list": (True, True),
        "write": (False, True),
        "writer": (False, True),
        "index": (False, True),
        "slice": (True, True),
        "read_range": (True, True),
    }


def test_a_fake_answers_from_the_script() -> None:
    files = fake(Files, from_yaml=FIXTURE)
    assert files.read("data/in.csv") == [  # type: ignore[attr-defined]
        {"id": "1", "text": "first"},
        {"id": "2", "text": "second"},
    ]
    assert files.exists("data/in.csv") is True  # type: ignore[attr-defined]
    assert files.list("data/*.csv") == ["data/a.csv", "data/b.csv"]  # type: ignore[attr-defined]
    assert files.write("out/x.json", {}) == "out/result.json"  # type: ignore[attr-defined]
    assert [name for name, _ in files.calls][:2] == ["read", "exists"]


def test_batched_makes_tuples_and_the_last_may_be_shorter() -> None:
    assert list(batched(range(5), 2)) == [(0, 1), (2, 3), (4,)]
    assert list(batched([], 3)) == []
    assert list(batched("abc", 3)) == [("a", "b", "c")]
    assert list(batched(iter([1, 2]), 5)) == [(1, 2)]


def test_batched_is_lazy_and_refuses_a_size_below_one() -> None:
    seen: list[int] = []

    def source() -> object:
        for k in range(10):
            seen.append(k)
            yield k

    first = next(iter(batched(source(), 3)))  # type: ignore[arg-type]
    assert first == (0, 1, 2) and seen == [0, 1, 2]
    for size in (0, -1):
        with pytest.raises(ValueError):
            list(batched([1], size))


def test_a_row_writer_is_a_context_manager_that_closes_or_aborts() -> None:
    events: list[str] = []

    class Spy(RowWriter):
        def write(self, item: object) -> None:
            events.append(f"write {item}")
            self.count += 1

        def close(self) -> None:
            events.append("close")

        def abort(self) -> None:
            events.append("abort")

    with Spy() as out:
        out.write_many([1, 2])
    assert events == ["write 1", "write 2", "close"] and out.count == 2
    events.clear()
    with pytest.raises(RuntimeError), Spy():
        raise RuntimeError("stop")
    assert events == ["abort"]


def test_the_fake_answers_the_large_source_capabilities() -> None:
    files = fake(Files, from_yaml=FIXTURE)
    found = files.index("in.csv", "out")  # type: ignore[attr-defined]
    assert found["count"] == 2 and found["format"] == "csv" and found["snapshot"] is True
    assert files.slice(found, 0, 2) == [{"id": "1", "text": "first"}, {"id": "2", "text": "second"}]  # type: ignore[attr-defined]
    assert files.read_range({"source": "x", "start": 0, "stop": 5}) == b"hello"  # type: ignore[attr-defined]
