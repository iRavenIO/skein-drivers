"""`index` of LocalFiles (T3.3)."""

from __future__ import annotations

import hashlib
import json
import struct
import time
import tracemalloc
from pathlib import Path
from typing import Any

import pytest
from skein.rows import read as core_read
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_files import LocalFiles


def make_driver(folder: Path, /, **settings: Any) -> LocalFiles:
    return driver_for_test(LocalFiles, root=folder, settings=settings)


def offsets_of(found: dict[str, Any], folder: Path) -> list[int]:
    data = (folder / found["index"]).read_bytes()
    return list(struct.unpack(f"<{len(data) // 8}Q", data))


def put(folder: Path, name: str, content: str | bytes) -> Path:
    path = folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    return path


def test_index_csv_gives_the_fields_of_rows_and_the_core_reads_them(tmp_path: Path) -> None:
    text = 'id,text\n1,"a, b"\n2,é\n3,last\n'
    put(tmp_path, "in/t.csv", text)
    files = make_driver(tmp_path)
    found = files.index("in/t.csv", "out")
    assert set(found) == {
        "source", "index", "count", "format", "size", "mtime_ns", "sha256", "header", "snapshot",
    }  # fmt: skip
    assert (found["count"], found["format"], found["header"]) == (3, "jsonl", ["id", "text"])
    assert found["sha256"] == hashlib.sha256(text.encode()).hexdigest()
    assert found["source"] == "out/t.jsonl" and found["index"] == "out/t.jsonl.idx"
    assert found["snapshot"] is True
    assert (tmp_path / "out" / "t.jsonl").read_text(encoding="utf-8") == (
        '{"id": "1", "text": "a, b"}\n{"id": "2", "text": "é"}\n{"id": "3", "text": "last"}\n'
    )
    assert found["size"] == (tmp_path / "out" / "t.jsonl").stat().st_size
    absolute = {**found, "source": str(tmp_path / found["source"]),
                "index": str(tmp_path / found["index"])}  # fmt: skip
    assert core_read(absolute, 0, 3) == [
        {"id": "1", "text": "a, b"},
        {"id": "2", "text": "é"},
        {"id": "3", "text": "last"},
    ]


def test_index_offsets_point_at_the_first_byte_of_each_record_then_the_end(tmp_path: Path) -> None:
    put(tmp_path, "t.csv", "id\r\n1\r\n22\r\n")  # stored as {"id": "1"} and {"id": "22"}
    found = make_driver(tmp_path).index("t.csv", "out")
    assert offsets_of(found, tmp_path) == [0, 12, 25]
    put(tmp_path, "t.tsv", "a\tb\nx\ty\n")  # stored as {"a": "x", "b": "y"}
    assert offsets_of(make_driver(tmp_path).index("t.tsv", "out"), tmp_path) == [0, 21]
    put(tmp_path, "l.txt", "id\r\n1\r\n22\r\n")  # a text file keeps its bytes
    assert offsets_of(make_driver(tmp_path).index("l.txt", "out"), tmp_path) == [0, 4, 7, 11]


@pytest.mark.parametrize(
    ("name", "content", "count", "rows"),
    [
        ("a.jsonl", '{"a": 1}\n{"a": "é"}\n', 2, [{"a": 1}, {"a": "é"}]),
        ("a.txt", "one\ntwo\r\nthree", 3, ["one", "two", "three"]),
        ("a.tsv", "a\tb\n1\t2\n", 1, [{"a": "1", "b": "2"}]),
    ],
)
def test_index_every_line_format_is_read_by_the_core(
    tmp_path: Path, name: str, content: str, count: int, rows: list[Any]
) -> None:
    put(tmp_path, name, content)
    found = make_driver(tmp_path).index(name, "out")
    assert found["count"] == count
    absolute = {**found, "source": str(tmp_path / found["source"]),
                "index": str(tmp_path / found["index"])}  # fmt: skip
    assert core_read(absolute, 0, count) == rows


def test_index_json_and_yaml_become_a_jsonl_copy(tmp_path: Path) -> None:
    put(tmp_path, "d.json", json.dumps({"data": [{"a": 1}, {"a": "é"}], "other": 1}))
    found = make_driver(tmp_path).index("d.json", "out", at="data.item")
    assert (found["format"], found["count"], found["source"]) == ("jsonl", 2, "out/d.jsonl")
    assert (tmp_path / "out" / "d.jsonl").read_text(encoding="utf-8") == '{"a": 1}\n{"a": "é"}\n'
    assert found["sha256"] == hashlib.sha256((tmp_path / "d.json").read_bytes()).hexdigest()
    assert found["snapshot"] is True and found["header"] == []
    put(tmp_path, "l.yaml", "- {x: 1}\n- {x: 2}\n")
    yaml_found = make_driver(tmp_path).index("l.yaml", "out")
    assert (yaml_found["format"], yaml_found["count"]) == ("jsonl", 2)
    assert (tmp_path / "out" / "l.jsonl").read_text() == '{"x": 1}\n{"x": 2}\n'
    assert offsets_of(yaml_found, tmp_path) == [0, 9, 18]


def test_index_a_json_file_with_trailing_data_hashes_the_whole_file(tmp_path: Path) -> None:
    text = json.dumps({"data": [1, 2, 3], "after": {"x": "y" * 200_000}})
    put(tmp_path, "d.json", text)
    found = make_driver(tmp_path).index("d.json", "out", at="data.item")
    assert found["count"] == 3
    assert found["sha256"] == hashlib.sha256(text.encode()).hexdigest()


def test_index_edge_cases_empty_no_final_newline_header_only_bom_and_unicode(
    tmp_path: Path,
) -> None:
    files = make_driver(tmp_path)
    for name in ("e.csv", "e.tsv", "e.jsonl", "e.txt", "e.json", "e.yaml"):
        put(tmp_path, name, "[]" if name.endswith("json") else "")
    for name, offsets in (("e.csv", [0]), ("e.tsv", [0]), ("e.jsonl", [0]), ("e.txt", [0])):
        found = files.index(name, "out")
        assert found["count"] == 0 and offsets_of(found, tmp_path) == offsets
    assert files.index("e.json", "out")["count"] == 0
    put(tmp_path, "h.csv", "a,b\n")
    found = files.index("h.csv", "out")
    assert (found["count"], found["header"]) == (0, ["a", "b"])
    assert offsets_of(found, tmp_path) == [0]
    put(tmp_path, "n.csv", "a\n1\n2")  # no final newline
    found = files.index("n.csv", "out")
    assert found["count"] == 2 and offsets_of(found, tmp_path) == [0, 11, 22]
    put(tmp_path, "n.txt", "a\n1\n2")
    assert offsets_of(files.index("n.txt", "out"), tmp_path) == [0, 2, 4, 5]
    put(tmp_path, "b.csv", b"\xef\xbb\xbfid,name\n1,\xc3\xa9\n")
    found = files.index("b.csv", "out")
    assert found["header"] == ["id", "name"] and found["count"] == 1
    put(tmp_path, "t.txt", "a\n\nb\n")  # a text file: every line is a record
    assert files.index("t.txt", "out")["count"] == 3


def test_index_blank_lines_are_not_records_and_not_in_the_snapshot(tmp_path: Path) -> None:
    put(tmp_path, "b.jsonl", '{"a": 1}\n\n  \n{"a": 2}\n')
    found = make_driver(tmp_path).index("b.jsonl", "out")
    assert found["count"] == 2
    assert (tmp_path / "out" / "b.jsonl").read_text() == '{"a": 1}\n{"a": 2}\n'
    absolute = {**found, "source": str(tmp_path / found["source"]),
                "index": str(tmp_path / found["index"])}  # fmt: skip
    assert core_read(absolute, 0, 2) == [{"a": 1}, {"a": 2}]


def test_index_errors_name_the_line_and_cannot_be_retried(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    put(tmp_path, "m.csv", 'id,text\n1,a\n2,"never closed\n')
    put(tmp_path, "bad.jsonl", '{"a": 1}\n{oops\n')
    put(tmp_path, "obj.json", '{"data": {"x": 1}}')
    put(tmp_path, "scalar.yaml", "a: 1\n")
    put(tmp_path, "bin.txt", b"ok\n\xff\n")
    cases = [
        ("m.csv", "record at line 3: unexpected end of data"),
        ("bad.jsonl", "not valid JSON.*line 2"),
        ("obj.json", "no array"),
        ("scalar.yaml", "expected a list"),
        ("bin.txt", "cannot decode.*line 2"),
        ("missing.csv", "no such file"),
    ]
    for name, message in cases:
        with pytest.raises(DriverError, match=message) as error:
            files.index(name, "out", at="data.item" if name == "obj.json" else "item")
        assert error.value.retryable is False
    assert not [p for p in (tmp_path / "out").iterdir() if p.name.endswith(".tmp")]
    assert not (tmp_path / "out" / "m.jsonl").exists()  # nothing half made is left


def test_index_is_idempotent(tmp_path: Path) -> None:
    put(tmp_path, "t.csv", "id\n1\n2\n")
    files = make_driver(tmp_path)
    first = files.index("t.csv", "out")
    copy, offsets = (
        (tmp_path / "out" / "t.jsonl").read_bytes(),
        (tmp_path / "out/t.jsonl.idx").read_bytes(),
    )
    second = files.index("t.csv", "out")
    for key in ("source", "index", "count", "format", "sha256", "header", "snapshot", "size"):
        assert first[key] == second[key]
    assert (tmp_path / "out" / "t.jsonl").read_bytes() == copy
    assert (tmp_path / "out/t.jsonl.idx").read_bytes() == offsets
    assert sorted(p.name for p in (tmp_path / "out").iterdir()) == ["t.jsonl", "t.jsonl.idx"]


def test_index_without_a_snapshot_describes_the_original(tmp_path: Path) -> None:
    put(tmp_path, "t.jsonl", "1\n2\n")
    files = make_driver(tmp_path, snapshot=False)
    found = files.index("t.jsonl", "out")
    assert found["snapshot"] is False and found["source"] == "t.jsonl"
    assert found["size"] == (tmp_path / "t.jsonl").stat().st_size
    assert found["mtime_ns"] == (tmp_path / "t.jsonl").stat().st_mtime_ns
    assert not (tmp_path / "out" / "t.jsonl").exists()
    assert (tmp_path / "out/t.jsonl.idx").is_file()
    put(tmp_path, "d.json", "[1, 2]")  # json and csv are always converted: a copy is a snapshot
    assert files.index("d.json", "out")["snapshot"] is True
    put(tmp_path, "c.csv", "id\n1\n")
    assert files.index("c.csv", "out")["snapshot"] is True


def test_index_refuses_to_write_over_the_original(tmp_path: Path) -> None:
    put(tmp_path, "t.jsonl", "1\n")
    with pytest.raises(DriverError, match="folder of the file itself"):
        make_driver(tmp_path).index("t.jsonl", ".")
    assert (tmp_path / "t.jsonl").read_text() == "1\n"


def test_index_other_encodings_are_refused_for_line_formats(tmp_path: Path) -> None:
    put(tmp_path, "t.jsonl", "1\n")
    files = make_driver(tmp_path, encoding="latin-1")
    with pytest.raises(DriverError, match="UTF-8") as error:
        files.index("t.jsonl", "out")
    assert error.value.retryable is False
    put(tmp_path, "t.csv", "id\né\n".encode("latin-1"))  # converted, so any encoding will do
    assert list(files.slice(files.index("t.csv", "out"), 0, 1)) == [{"id": "é"}]


def test_index_log_and_metrics(tmp_path: Path) -> None:
    put(tmp_path, "t.csv", "id\n1\n2\n")
    files = make_driver(tmp_path)
    files.index("t.csv", "out")
    [record] = [r for r in files.log.records if r["fields"].get("op") == "index"]  # type: ignore[union-attr]
    assert record["driver"] == "files"
    assert record["fields"]["rows"] == 2 and isinstance(record["fields"]["clone"], bool)
    assert files.metrics.values == {  # type: ignore[union-attr]
        "files_rows_indexed": 2,
        "files_bytes_indexed": 7,
        "files_bytes_read": 7,
    }


def write_jsonl(path: Path, rows: int, width: int = 90) -> None:
    pad = "x" * width
    with path.open("w", encoding="utf-8") as out:
        for k in range(rows):
            out.write(f'{{"id": {k}, "text": "{pad}"}}\n')


def peak_of(call: Any) -> tuple[Any, int, float]:
    tracemalloc.start()
    begin = time.perf_counter()
    try:
        before = tracemalloc.get_traced_memory()[0]
        value = call()
        peak = tracemalloc.get_traced_memory()[1] - before
    finally:
        tracemalloc.stop()
    return value, peak, time.perf_counter() - begin


def test_index_a_200_mb_file_keeps_memory_flat(tmp_path: Path) -> None:
    source = tmp_path / "big.jsonl"
    write_jsonl(source, 2_000_000)
    assert source.stat().st_size > 200_000_000
    files = make_driver(tmp_path, snapshot=False)
    found, peak, _ = peak_of(lambda: files.index("big.jsonl", "out"))
    assert found["count"] == 2_000_000
    assert peak < 100 * 1024 * 1024, f"peak {peak / 1e6:.0f} MB"
    assert (tmp_path / "out/big.jsonl.idx").stat().st_size == 8 * 2_000_001


@pytest.mark.slow
def test_index_a_2_gb_file_keeps_memory_flat(tmp_path: Path) -> None:
    source = tmp_path / "huge.jsonl"
    write_jsonl(source, 20_000_000)
    files = make_driver(tmp_path)
    found, peak, seconds = peak_of(lambda: files.index("huge.jsonl", "out"))
    size = source.stat().st_size / 1e9
    print(f"\nindexed {size:.1f} GB in {seconds:.0f} s, peak {peak / 1e6:.0f} MB")
    assert found["count"] == 20_000_000
    assert peak < 100 * 1024 * 1024
