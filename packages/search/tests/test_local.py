"""LocalSearch."""

from __future__ import annotations

import json
import os
import shutil
import tempfile
import threading
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_search import Passage, Search
from skein_drivers_search.local import LocalSearch

DOCS = Path(__file__).parent / "project" / "docs"

QUERIES = [
    ("How many days until my refund is paid?", "docs/refunds.md"),
    ("How do I reset a forgotten password?", "docs/passwords.md"),
    ("When does the warranty on my laptop expire?", "docs/warranty.md"),
    ("Can I send a parcel to another country through customs?", "docs/shipping.md"),
    ("Where can I download an invoice as a PDF for tax?", "docs/invoices.md"),
]


def make_driver(folder: Path, **settings: Any) -> LocalSearch:
    return driver_for_test(LocalSearch, root=folder, settings=settings)


@pytest.fixture
def corpus(tmp_path: Path) -> Path:
    shutil.copytree(DOCS, tmp_path / "docs")
    return tmp_path


def paths(folder: Path) -> list[str]:
    return sorted(f"docs/{p.name}" for p in (folder / "docs").glob("*.md"))


def built(folder: Path, **settings: Any) -> tuple[LocalSearch, str]:
    search = make_driver(folder, **settings)
    return search, search.build(paths(folder), "out")


# ---- the suite ------------------------------------------------------------------------------


def _suite_driver() -> LocalSearch:
    folder = Path(tempfile.mkdtemp())
    (folder / "docs").mkdir()
    (folder / "docs" / "a.md").write_text("Refunds are paid in 14 days.\n", encoding="utf-8")
    search = make_driver(folder)
    search.build(["docs/a.md"], "built")
    shutil.copytree(folder / "built" / "search", folder / "text")  # the sample index is `text`
    return search


_Suite = contract_suite(Search, _suite_driver)


class TestLocalSearchContract(_Suite):  # type: ignore[valid-type, misc]
    def test_build(self) -> None:
        # The suite calls build(paths=["text"], out_dir="text"): the path must be a document
        # and, for `query`, also the folder of an index. Both cannot be true. build has its own
        # tests below.
        pytest.skip("the suite's sample path would have to be a document and an index folder")


# ---- build and query ------------------------------------------------------------------------


def test_the_best_passage_of_five_questions_is_in_the_expected_document(corpus: Path) -> None:
    search, index = built(corpus)
    assert index == "out/search"
    for question, expected in QUERIES:
        best = search.query(index, question, 3)
        assert best[0].source == expected, (question, [p.source for p in best])
        assert best[0].score > 0
        assert [p.score for p in best] == sorted((p.score for p in best), reverse=True)


def test_a_passage_has_its_offsets_and_keeps_its_heading(corpus: Path) -> None:
    search, index = built(corpus, passage_chars=160)
    [best] = search.query(index, "unused part of the month subscription cancelled", 1)
    text = (corpus / best.source).read_text(encoding="utf-8")
    own = text[best.start : best.stop]
    assert "subscription can be cancelled" in own
    assert best.text.endswith(own) and best.text.startswith("## Refunds for subscriptions")
    [later] = search.query(index, "Bank transfers statement", 1)
    assert later.text.startswith("## When a refund is paid\n")  # the heading is added in front
    assert (corpus / later.source).read_text()[later.start : later.stop] in later.text
    assert isinstance(best, Passage)


def test_ties_are_broken_by_source_then_start(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    for name in ("b.md", "a.md"):
        (tmp_path / "docs" / name).write_text(
            "same words here\n\nsame words here\n", encoding="utf-8"
        )
    search = make_driver(tmp_path, passage_chars=20)
    index = search.build(["docs/b.md", "docs/a.md"], "out")
    found = search.query(index, "same words", 10)
    assert [(p.source, p.start) for p in found] == [
        ("docs/a.md", 0),
        ("docs/a.md", 17),
        ("docs/b.md", 0),
        ("docs/b.md", 17),
    ]
    assert len({p.score for p in found}) == 1  # a real tie


def test_a_score_of_zero_is_not_returned_and_k_may_exceed_the_passages(corpus: Path) -> None:
    search, index = built(corpus)
    assert search.query(index, "zebra quasar", 5) == []
    assert search.query(index, "", 5) == []
    everything = search.query(index, "the", 1000)
    assert 0 < len(everything) < 1000
    assert all(p.score > 0 for p in everything)
    assert len(search.query(index, "the", 2)) == 2


def test_the_same_documents_give_byte_for_byte_the_same_index(corpus: Path) -> None:
    search = make_driver(corpus)
    search.build(paths(corpus), "one")
    search.build(paths(corpus), "two")
    search.build(paths(corpus), "one")  # idempotent: the same again
    for name in ("passages.jsonl", "terms.json"):
        first = (corpus / "one" / "search" / name).read_bytes()
        assert first == (corpus / "two" / "search" / name).read_bytes()
    assert sorted(p.name for p in (corpus / "one").iterdir()) == ["search"]  # nothing left over


def test_the_documents_are_read_in_the_order_given(corpus: Path) -> None:
    search = make_driver(corpus)
    search.build(["docs/refunds.md", "docs/plans.md"], "ab")
    search.build(["docs/plans.md", "docs/refunds.md"], "ba")
    sources = [
        json.loads(line)["source"]
        for line in (corpus / "ab/search/passages.jsonl").read_text().splitlines()
    ]
    assert sources[0] == "docs/refunds.md" and sources[-1] == "docs/plans.md"
    reverse = (corpus / "ba/search/passages.jsonl").read_text().splitlines()
    assert json.loads(reverse[0])["source"] == "docs/plans.md"


def test_the_index_files(corpus: Path) -> None:
    search, index = built(corpus, passage_chars=200)
    folder = corpus / index
    assert sorted(p.name for p in folder.iterdir()) == ["passages.jsonl", "terms.json"]
    terms = json.loads((folder / "terms.json").read_text(encoding="utf-8"))
    lines = [json.loads(x) for x in (folder / "passages.jsonl").read_text().splitlines()]
    assert terms["passages"] == len(lines) > 10
    assert set(lines[0]) == {"source", "start", "stop", "text"}
    assert terms["settings"] == {
        "passage_chars": 200, "extensions": [".md", ".txt"], "encoding": "utf-8",
    }  # fmt: skip
    import re

    words = [set(re.findall(r"\w+", line["text"].lower())) for line in lines]
    assert terms["df"] == {w: sum(w in found for found in words) for w in set().union(*words)}
    mean = sum(len(re.findall(r"\w+", line["text"].lower())) for line in lines) / len(lines)
    assert terms["mean_length"] == pytest.approx(mean)


def test_a_second_build_replaces_the_index_and_a_loaded_one_is_reloaded(corpus: Path) -> None:
    search = make_driver(corpus)
    index = search.build(["docs/refunds.md"], "out")
    assert search.query(index, "warranty laptops phones", 3) == []
    search.build(["docs/warranty.md"], "out")
    assert search.query(index, "warranty laptops phones", 1)[0].source == "docs/warranty.md"
    assert not [p for p in (corpus / "out").iterdir() if p.name != "search"]


def test_an_empty_list_and_an_empty_document_make_an_empty_index(tmp_path: Path) -> None:
    (tmp_path / "empty.md").write_text("", encoding="utf-8")
    search = make_driver(tmp_path)
    for documents in ([], ["empty.md"]):
        index = search.build(documents, "out")
        assert search.query(index, "anything", 3) == []


def test_build_memory_does_not_grow_with_the_size_of_the_documents(tmp_path: Path) -> None:
    import tracemalloc

    document = tmp_path / "big.txt"
    with document.open("w", encoding="utf-8") as out:
        for k in range(40_000):
            out.write(f"line {k % 50} of a long document with the same words again and again\n")
            if k % 5 == 0:
                out.write("\n")
    search = make_driver(tmp_path)
    tracemalloc.start()
    try:
        search.build(["big.txt"], "out")
        peak = tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()
    assert document.stat().st_size > 2_500_000
    assert peak < 3 * document.stat().st_size  # the text, its passages, and a few terms


# ---- errors ---------------------------------------------------------------------------------


def test_each_error_row(corpus: Path) -> None:
    search, index = built(corpus)
    (corpus / "docs" / "bad.txt").write_bytes(b"ok \xff\xfe")
    (corpus / "folder.md").mkdir()
    (corpus / "notes.pdf").write_text("x", encoding="utf-8")
    (corpus / "notindex").mkdir()
    cases: list[Callable[[], Any]] = [
        lambda: search.build(["docs/missing.md"], "o"),
        lambda: search.build(["folder.md"], "o"),
        lambda: search.build(["notes.pdf"], "o"),
        lambda: search.build(["docs/bad.txt"], "o"),
        lambda: search.query("notindex", "x"),
        lambda: search.query("nowhere", "x"),
    ]
    for call in cases:
        with pytest.raises(DriverError) as error:
            call()
        assert error.value.retryable is False
    with pytest.raises(DriverError, match=r"notes\.pdf"):
        search.build(["notes.pdf"], "o")
    with pytest.raises(DriverError, match=r"docs/bad\.txt"):
        search.build(["docs/bad.txt"], "o")
    with pytest.raises(ValueError, match="at least 1"):
        search.query(index, "x", 0)
    assert not (corpus / "o").exists() or not list((corpus / "o").iterdir())


def test_any_other_os_error_is_retryable(corpus: Path) -> None:
    search = make_driver(corpus)
    (corpus / "locked").mkdir()
    (corpus / "locked").chmod(0o500)
    try:
        with pytest.raises(DriverError) as error:
            search.build(["docs/refunds.md"], "locked/out")
    finally:
        (corpus / "locked").chmod(0o700)
    assert error.value.retryable is True


# ---- settings -------------------------------------------------------------------------------


def test_settings_passage_chars_extensions_and_encoding(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_text("one two three. " * 20, encoding="utf-8")
    (tmp_path / "b.rst").write_text("ocean waves", encoding="utf-8")
    (tmp_path / "c.txt").write_bytes("café über".encode("latin-1"))
    small = make_driver(tmp_path, passage_chars=60)
    big = make_driver(tmp_path, passage_chars=5000)

    def count(s: LocalSearch) -> int:
        index = s.build(["a.md"], f"o{id(s)}")
        return len((tmp_path / index / "passages.jsonl").read_text().splitlines())

    assert count(small) > 3 and count(big) == 1
    with pytest.raises(DriverError, match=r"b\.rst"):
        small.build(["b.rst"], "x")
    rst = make_driver(tmp_path, extensions=[".RST", ".md"])  # case does not matter
    index = rst.build(["b.rst"], "y")
    assert rst.query(index, "ocean", 1)[0].source == "b.rst"
    latin = make_driver(tmp_path, encoding="latin-1")
    index = latin.build(["c.txt"], "z")
    assert latin.query(index, "café", 1)[0].text == "café über"
    assert small.config.passage_chars == 60 and big.config.extensions == [".md", ".txt"]


def test_a_warning_names_the_settings_when_they_differ_from_the_index(corpus: Path) -> None:
    _, index = built(corpus, passage_chars=500)
    other = make_driver(corpus, passage_chars=900)
    assert other.query(index, "refund", 1)  # it still works
    [warning] = [r for r in other.log.records if r["level"] == "warning"]  # type: ignore[union-attr]
    assert warning["fields"]["built_with"]["passage_chars"] == 500
    assert warning["fields"]["now"]["passage_chars"] == 900
    same = make_driver(corpus, passage_chars=500)
    same.query(index, "refund", 1)
    assert not [r for r in same.log.records if r["level"] == "warning"]  # type: ignore[union-attr]


# ---- log and metrics ------------------------------------------------------------------------


def test_log_records_carry_no_text_of_documents_or_queries(corpus: Path) -> None:
    search, index = built(corpus, passage_chars=200)
    search.query(index, "a secret question about refunds", 2)
    records = search.log.records  # type: ignore[union-attr]
    assert [r["fields"]["op"] for r in records] == ["build", "query"]
    assert records[0]["fields"]["documents"] == 10 and records[0]["fields"]["passages"] > 10
    assert records[1]["fields"] == {"op": "query", "k": 2, "results": 2}
    assert all(r["driver"] == "search" and r["level"] == "debug" for r in records)
    text = json.dumps(records)
    assert "secret question" not in text and "Refunds" not in text and "refunded" not in text


def test_metrics(corpus: Path) -> None:
    search, index = built(corpus, passage_chars=200)
    search.query(index, "refund", 1)
    search.query(index, "warranty", 1)
    values = search.metrics.values  # type: ignore[union-attr]
    assert values["search_queries"] == 2 and values["search_passages_indexed"] > 10


def test_build_removes_its_own_left_over(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_text("The refund is paid in ten days.", encoding="utf-8")
    driver = make_driver(tmp_path)
    index = Path(driver.build(["a.md"], "out"))
    left = tmp_path / index.parent / f".{index.name}.old.{os.getpid()}"
    left.mkdir()
    (left / "file").write_text("x", encoding="utf-8")
    driver.build(["a.md"], "out")
    assert not left.exists()


def test_offsets_count_the_characters_of_a_file_with_windows_line_endings(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_bytes(b"One.\r\n\r\nRefunds are paid.\r\n")
    search = make_driver(tmp_path, passage_chars=20)
    [best] = search.query(search.build(["a.md"], "out"), "refunds", 1)
    text = (tmp_path / "a.md").read_bytes().decode("utf-8")
    assert text[best.start : best.stop] == "Refunds are paid."


def test_an_encoding_that_is_not_known(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_text("Refunds are paid.")
    with pytest.raises(DriverError, match="utf9") as error:
        make_driver(tmp_path, encoding="utf9").build(["a.md"], "out")
    assert error.value.kind == "invalid_request"


def test_two_threads_put_an_index_in_one_place(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The second starts when the first has moved the old index aside."""
    target = tmp_path / "search"
    for name in ("search", "one", "two"):
        (tmp_path / name).mkdir()
        (tmp_path / name / name).write_text(name)
    replace, failed = os.replace, []
    moved, second = threading.Event(), threading.Event()

    def slow(source: Path, to: Path) -> None:
        replace(source, to)
        if source == target and threading.current_thread().name == "one":
            moved.set()
            second.wait(1)  # with a lock the second cannot come, and this runs out

    def put(name: str) -> None:
        try:
            LocalSearch._put_in_place(tmp_path / name, target)
        except OSError as error:
            failed.append(error)
        finally:
            if name == "two":
                second.set()

    monkeypatch.setattr(os, "replace", slow)
    one, two = (threading.Thread(target=put, args=(n,), name=n) for n in ("one", "two"))
    one.start()
    assert moved.wait(5)
    two.start()
    one.join()
    two.join()
    assert failed == [] and [p.name for p in target.iterdir()] == ["two"]
