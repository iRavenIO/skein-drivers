"""`slice` and `read_range` of LocalFiles, and compatibility with the core's reader (T3.4)."""

from __future__ import annotations

import io
import json
import os
import struct
from pathlib import Path
from typing import Any

import pytest
from skein.rows import index as core_index
from skein.rows import read as core_read
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_files import LocalFiles


def make_driver(folder: Path, /, **settings: Any) -> LocalFiles:
    return driver_for_test(LocalFiles, root=folder, settings=settings)


def put(folder: Path, name: str, content: str | bytes) -> Path:
    path = folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    return path


def absolute(found: dict[str, Any], folder: Path) -> dict[str, Any]:
    return {**found, "source": str(folder / found["source"]), "index": str(folder / found["index"])}


SAMPLES = {
    "t.csv": 'id,text\n1,a\n2,"b, c"\n3,é\n4,d\n5,e\n',
    "t.tsv": "id\ttext\n1\ta\n2\tb c\n3\té\n4\td\n5\te\n",
    "t.jsonl": "".join(
        json.dumps({"id": k, "text": "é" * k}, ensure_ascii=False) + "\n" for k in range(5)
    ),
    "t.txt": "zero\none\ntwo\nthree\nfour\n",
    "t.json": json.dumps([{"id": k} for k in range(5)]),
    "t.yaml": "".join(f"- {{id: {k}}}\n" for k in range(5)),
}  # fmt: skip


@pytest.mark.parametrize("name", list(SAMPLES))
def test_the_core_reads_what_files_index_made_and_files_slice_reads_what_the_core_made(
    tmp_path: Path, name: str
) -> None:
    put(tmp_path, f"in/{name}", SAMPLES[name])
    files = make_driver(tmp_path)
    ours = files.index(f"in/{name}", "ours")
    theirs = core_index(tmp_path / "in" / name, tmp_path / "theirs")
    assert ours["count"] == theirs["count"] == 5
    assert ours["format"] == theirs["format"] and ours["header"] == theirs["header"]
    assert ours["sha256"] == theirs["sha256"]
    expected = core_read(theirs, 0, 5)
    assert core_read(absolute(ours, tmp_path), 0, 5) == expected  # the core reads ours
    assert list(files.slice(ours, 0, 5)) == expected  # we read ours
    assert list(files.slice(theirs, 0, 5)) == expected  # we read the core's


def test_slices_at_the_start_the_middle_the_end_and_a_partial_last_one(tmp_path: Path) -> None:
    put(tmp_path, "t.csv", SAMPLES["t.csv"])
    files = make_driver(tmp_path)
    found = files.index("t.csv", "out")

    def ids(a: int, b: int) -> list[str]:
        return [r["id"] for r in files.slice(found, a, b)]

    assert ids(0, 2) == ["1", "2"]
    assert ids(2, 4) == ["3", "4"]
    assert ids(3, 5) == ["4", "5"]
    assert ids(4, 5) == ["5"]
    assert ids(0, 0) == [] and ids(5, 5) == []
    assert ids(0, 5) == ["1", "2", "3", "4", "5"]
    assert [r["text"] for r in files.slice(found, 1, 3)] == ["b, c", "é"]  # header applied


def test_a_slice_outside_the_rows_is_a_bug_of_the_caller(tmp_path: Path) -> None:
    put(tmp_path, "t.csv", SAMPLES["t.csv"])
    files = make_driver(tmp_path)
    found = files.index("t.csv", "out")
    for start, stop in ((-1, 2), (3, 2), (0, 6), (6, 6)):
        with pytest.raises(ValueError, match="out of range"):
            files.slice(found, start, stop)


def test_a_slice_of_a_json_file_reads_its_jsonl_copy(tmp_path: Path) -> None:
    put(tmp_path, "d.json", json.dumps({"data": [{"id": k} for k in range(4)]}))
    files = make_driver(tmp_path)
    found = files.index("d.json", "out", at="data.item")
    assert list(files.slice(found, 1, 3)) == [{"id": 1}, {"id": 2}]


def test_a_changed_original_without_a_snapshot_fails_and_is_not_retried(tmp_path: Path) -> None:
    path = put(tmp_path, "t.jsonl", SAMPLES["t.jsonl"])
    files = make_driver(tmp_path, snapshot=False)
    found = files.index("t.jsonl", "out")
    assert [r["id"] for r in files.slice(found, 0, 2)] == [0, 1]
    path.write_text(SAMPLES["t.jsonl"] + '{"id": 6}\n', encoding="utf-8")
    with pytest.raises(DriverError, match="changed after it was indexed") as error:
        files.slice(found, 0, 2)
    assert error.value.retryable is False
    path.write_text(SAMPLES["t.jsonl"], encoding="utf-8")
    os.utime(path, ns=(found["mtime_ns"] + 5, found["mtime_ns"] + 5))  # same size, new mtime
    with pytest.raises(DriverError, match="changed"):
        files.slice(found, 0, 1)


def test_a_changed_original_with_a_snapshot_does_not_matter(tmp_path: Path) -> None:
    path = put(tmp_path, "t.csv", SAMPLES["t.csv"])
    files = make_driver(tmp_path)
    found = files.index("t.csv", "out")
    path.write_text("id,text\n9,changed\n", encoding="utf-8")
    assert [r["id"] for r in files.slice(found, 0, 5)] == ["1", "2", "3", "4", "5"]


def test_slice_errors(tmp_path: Path) -> None:
    put(tmp_path, "t.jsonl", '{"a": 1}\n{"a": 2}\n')
    files = make_driver(tmp_path)
    found = files.index("t.jsonl", "out")
    (tmp_path / "out" / "t.jsonl").write_text('{"a": 1}\n{oops!\n')  # damaged afterwards
    with pytest.raises(DriverError, match="not valid JSON") as error:
        list(files.slice(found, 0, 2))
    assert error.value.retryable is False
    (tmp_path / "out" / "t.jsonl").unlink()
    with pytest.raises(DriverError, match="no such file") as missing:
        list(files.slice(found, 0, 1))
    assert missing.value.retryable is False
    (tmp_path / "out" / "t.jsonl.idx").write_bytes(struct.pack("<2Q", 0, 9))  # shorter than count
    with pytest.raises(DriverError, match="shorter than the count"):
        files.slice(found, 0, 2)


def test_a_slice_logs_and_counts_what_it_reads(tmp_path: Path) -> None:
    put(tmp_path, "t.csv", SAMPLES["t.csv"])
    files = make_driver(tmp_path)
    found = files.index("t.csv", "out")
    files.metrics.values.clear()  # type: ignore[union-attr]
    rows = list(files.slice(found, 1, 3))
    assert len(rows) == 2
    assert files.metrics.values == {"files_rows_read": 2, "files_bytes_read": 54}  # type: ignore[union-attr]
    [record] = [r for r in files.log.records if r["fields"].get("op") == "slice"]  # type: ignore[union-attr]
    assert record["fields"]["start"] == 1 and record["fields"]["stop"] == 3


def test_a_slice_does_not_read_the_rows_before_it(tmp_path: Path, monkeypatch: Any) -> None:
    rows = 10_000_000
    line = b'{"k":1}\n'
    source = tmp_path / "ten.jsonl"
    source.write_bytes(line * rows)
    index = tmp_path / "ten.jsonl.idx"
    index.write_bytes(struct.pack(f"<{rows + 1}Q", *range(0, 8 * (rows + 1), 8)))
    found = {
        "source": str(source), "index": str(index), "count": rows, "format": "jsonl",
        "size": source.stat().st_size, "mtime_ns": source.stat().st_mtime_ns,
        "sha256": "", "header": [], "snapshot": True,
    }  # fmt: skip
    read_bytes: list[int] = []
    real_open = io.open

    def counting(file: Any, mode: str = "r", *args: Any, **kwargs: Any) -> Any:
        stream = real_open(file, mode, *args, **kwargs)
        if str(file) != str(source) or "b" not in mode:
            return stream

        class Counting:
            def __getattr__(self, name: str) -> Any:
                return getattr(stream, name)

            def read(self, size: int = -1) -> bytes:
                data: bytes = stream.read(size)
                read_bytes.append(len(data))
                return data

            def __enter__(self) -> Counting:
                return self

            def __exit__(self, *exc: object) -> None:
                stream.close()

        return Counting()

    monkeypatch.setattr(io, "open", counting)
    files = make_driver(tmp_path)
    got = list(files.slice(found, 9_000_000, 9_000_003))
    assert got == [{"k": 1}] * 3
    assert sum(read_bytes) == 24  # three rows of 8 bytes, none of the 9 million before


# ---- read_range ---------------------------------------------------------------------------


def chunk(path: Path, start: int, stop: int, snapshot: bool = True) -> dict[str, Any]:
    stat = path.stat()
    return {"source": str(path), "start": start, "stop": stop, "size": stat.st_size,
            "mtime_ns": stat.st_mtime_ns, "snapshot": snapshot}  # fmt: skip


def test_read_range_returns_the_bytes_at_the_edges(tmp_path: Path) -> None:
    path = put(tmp_path, "b.bin", bytes(range(100)))
    files = make_driver(tmp_path)
    assert files.read_range(chunk(path, 0, 10)) == bytes(range(10))
    assert files.read_range(chunk(path, 95, 100)) == bytes(range(95, 100))
    assert files.read_range(chunk(path, 40, 40)) == b""
    assert files.read_range(chunk(path, 0, 100)) == bytes(range(100))
    for start, stop in ((-1, 5), (6, 5), (0, 101)):
        with pytest.raises(ValueError, match="out of range"):
            files.read_range(chunk(path, start, stop))


def test_read_range_checks_the_original_unless_it_is_a_snapshot(tmp_path: Path) -> None:
    path = put(tmp_path, "b.bin", bytes(range(100)))
    files = make_driver(tmp_path)
    live, snap = chunk(path, 0, 10, snapshot=False), chunk(path, 0, 10, snapshot=True)
    assert files.read_range(live) == bytes(range(10))
    path.write_bytes(bytes(range(100)) + b"more")
    with pytest.raises(DriverError, match="changed after it was indexed") as error:
        files.read_range(live)
    assert error.value.retryable is False
    assert files.read_range(snap) == bytes(range(10))  # a snapshot does not change
    path.write_bytes(b"short")
    with pytest.raises(DriverError, match="shorter than the chunk"):
        files.read_range(snap)


def test_read_range_errors_log_and_metrics(tmp_path: Path) -> None:
    path = put(tmp_path, "b.bin", b"0123456789")
    files = make_driver(tmp_path)
    files.read_range(chunk(path, 2, 6))
    assert files.metrics.values == {"files_bytes_read": 4}  # type: ignore[union-attr]
    [record] = [r for r in files.log.records if r["fields"].get("op") == "read_range"]  # type: ignore[union-attr]
    assert record["fields"]["bytes"] == 4
    gone = chunk(path, 0, 1)
    path.unlink()
    with pytest.raises(DriverError, match="no such file") as error:
        files.read_range(gone)
    assert error.value.retryable is False
