"""The `files` contract for `s3://` addresses, against S3 in memory."""

from __future__ import annotations

import io
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError

from skein_drivers_s3 import S3Files

Make = Callable[..., S3Files]
Requests = tuple[S3Files, list[tuple[str, dict[str, Any]]]]
ROWS = [{"id": str(n), "text": f"Zeile {n} ü"} for n in range(5)]
JSONL = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in ROWS).encode()


def refused(call: Callable[[], Any], kind: str = "invalid_request") -> str:
    with pytest.raises(DriverError) as error:
        call()
    assert error.value.kind == kind
    return error.value.message


@pytest.mark.parametrize("name", ["a.jsonl", "a.csv", "a.tsv", "a.json", "a.yaml"])
def test_what_is_written_is_read(make: Make, name: str) -> None:
    driver = make()
    path = f"s3://plain/deep/{name}"
    assert not driver.exists(path)
    assert driver.write(path, ROWS) == path
    assert driver.exists(path)
    assert driver.read(path) == ROWS
    assert list(driver.rows(path, start=1, limit=2)) == ROWS[1:3]


def test_a_text(make: Make, store: Any) -> None:
    driver = make()
    driver.write("s3://plain/a.txt", "eins\nzwei ü\n")
    assert store.get_object(Bucket="plain", Key="a.txt")["Body"].read() == "eins\nzwei ü\n".encode()
    assert driver.read("s3://plain/a.txt") == "eins\nzwei ü\n"
    driver.write("s3://plain/empty.txt", "")
    assert driver.read("s3://plain/empty.txt") == ""


def test_a_path_that_is_no_address_is_a_local_file(make: Make, tmp_path: Path) -> None:
    driver = make()
    driver.write("out/a.jsonl", ROWS)
    assert (tmp_path / "out" / "a.jsonl").read_bytes() == JSONL
    assert driver.read("out/a.jsonl") == ROWS and driver.list("out/*") == ["out/a.jsonl"]
    with driver.writer("out/b.jsonl") as writer:
        writer.write(ROWS[0])
    rows = driver.index("out/a.jsonl", "idx")
    assert list(driver.slice(rows, 1, 3)) == ROWS[1:3]


@pytest.mark.parametrize(
    ("pattern", "found"),
    [
        ("s3://plain/*.csv", ["a.csv"]),
        ("s3://plain/**/*.csv", ["a.csv", "x/b.csv", "x/y/c.csv"]),
        ("s3://plain/x/*", ["x/b.csv", "x/d+1.txt"]),
        ("s3://plain/x/**", ["x/b.csv", "x/d+1.txt", "x/y/c.csv"]),
        ("s3://plain/x/d+?.txt", ["x/d+1.txt"]),
        ("s3://plain/x/[!a]*.csv", ["x/b.csv"]),
        ("s3://plain/none/*", []),
    ],
)
def test_list(make: Make, store: Any, pattern: str, found: list[str]) -> None:
    for key in ("x/y/c.csv", "a.csv", "x/b.csv", "x/d+1.txt", "folder/"):
        store.put_object(Bucket="plain", Key=key, Body=b"")
    assert make().list(pattern) == [f"s3://plain/{key}" for key in found]


def test_list_reads_every_page(make: Make, store: Any) -> None:
    for n in range(1005):
        store.put_object(Bucket="plain", Key=f"n/{n:04}.txt", Body=b"")
    assert len(make().list("s3://plain/n/*")) == 1005


def test_a_large_object_is_uploaded_in_parts(requests: Requests, store: Any) -> None:
    driver, sent = requests
    lines = ["x" * 99_999 + str(n % 10) for n in range(130)]  # 13 MB
    with driver.writer("s3://plain/big.txt") as writer:
        writer.write_many(lines)
    names = [name for name, _ in sent]
    assert names == [
        "CreateMultipartUpload",
        "UploadPart",
        "UploadPart",
        "UploadPart",
        "CompleteMultipartUpload",
    ]
    assert [len(p["Body"]) for name, p in sent if name == "UploadPart"][:2] == [5 << 20] * 2
    assert writer.count == 130
    body = store.get_object(Bucket="plain", Key="big.txt")["Body"].read()
    assert body.decode() == "".join(line + "\n" for line in lines)


def test_a_writer_that_fails_leaves_nothing(make: Make, store: Any) -> None:
    driver = make(multipart_chunk_mb=5)
    with pytest.raises(RuntimeError), driver.writer("s3://plain/big.txt") as writer:
        writer.write("x" * (6 << 20))
        raise RuntimeError
    assert "Contents" not in store.list_objects_v2(Bucket="plain")
    assert "Uploads" not in store.list_multipart_uploads(Bucket="plain")
    with driver.writer("s3://plain/a.jsonl") as writer:
        writer.write({})
    assert "the writer is closed" in refused(lambda: writer.write({}))


def test_errors_of_the_formats(make: Make, store: Any) -> None:
    driver = make()
    store.put_object(Bucket="plain", Key="bad.json", Body=b"{")
    assert "bad.json" in refused(lambda: driver.read("s3://plain/bad.json"))
    assert "csv" in refused(lambda: driver.write("s3://plain/a.csv", ["no object"]))
    assert "yaml has no writer" in refused(lambda: driver.writer("s3://plain/a.yaml"))
    assert not driver.exists("s3://plain/a.csv")


# ---- large sources ---------------------------------------------------------------------------


@pytest.mark.parametrize(("bucket", "mark"), [("versioned", "#version="), ("plain", "#etag=")])
def test_an_index_reads_the_original(
    make: Make, store: Any, tmp_path: Path, bucket: str, mark: str
) -> None:
    store.put_object(Bucket=bucket, Key="d/a.jsonl", Body=JSONL)
    driver = make()
    log: Any = driver.log
    rows = driver.index(f"s3://{bucket}/d/a.jsonl", "idx")
    assert rows["source"].startswith(f"s3://{bucket}/d/a.jsonl{mark}")
    assert (rows["count"], rows["format"], rows["size"]) == (5, "jsonl", len(JSONL))
    assert rows["snapshot"] is False
    assert [p.name for p in (tmp_path / "idx").iterdir()] == ["a.jsonl.idx"]  # no copy
    assert list(driver.slice(rows, 1, 4)) == ROWS[1:4]
    assert list(driver.slice(rows, 2, 2)) == []
    driver.index(f"s3://{bucket}/d/a.jsonl", "idx")
    told = [r["fields"] for r in log.records if r["message"] == "s3 pinning"]
    assert told == [{"bucket": bucket, "way": mark[1:-1]}]  # once for each bucket


def test_a_pinned_version_stays_when_the_object_changes(make: Make, store: Any) -> None:
    store.put_object(Bucket="versioned", Key="a.jsonl", Body=JSONL)
    driver = make()
    rows = driver.index("s3://versioned/a.jsonl", "idx")
    store.put_object(Bucket="versioned", Key="a.jsonl", Body=b"{}\n")
    assert list(driver.slice(rows, 0, 5)) == ROWS


def test_an_object_that_changes_fails_the_read(make: Make, store: Any) -> None:
    store.put_object(Bucket="plain", Key="a.jsonl", Body=JSONL)
    driver = make()
    rows = driver.index("s3://plain/a.jsonl", "idx")
    store.put_object(Bucket="plain", Key="a.jsonl", Body=JSONL.replace(b"Zeile", b"Seite"))
    text = "the object changed during the run"
    assert text in refused(lambda: list(driver.slice(rows, 0, 5)))
    chunk = {"start": 0, "stop": 3, **{k: rows[k] for k in ("source", "size", "mtime_ns")}}
    assert text in refused(lambda: driver.read_range({**chunk, "snapshot": False}))


def test_a_store_without_if_match_gets_a_copy(
    make: Make, store: Any, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    store.put_object(Bucket="plain", Key="a.jsonl", Body=JSONL)
    driver = make()
    monkeypatch.setattr(S3Files, "_keeps_if_match", lambda *_: False)
    rows = driver.index("s3://plain/a.jsonl", "idx")
    assert (rows["source"], rows["snapshot"]) == ("idx/a.jsonl", True)
    assert (tmp_path / "idx" / "a.jsonl").read_bytes() == JSONL
    store.delete_object(Bucket="plain", Key="a.jsonl")
    assert list(driver.slice(rows, 3, 5)) == ROWS[3:]


def test_an_object_from_before_the_versions(make: Make, store: Any) -> None:
    store.put_object(Bucket="plain", Key="old.jsonl", Body=JSONL)
    store.put_bucket_versioning(Bucket="plain", VersioningConfiguration={"Status": "Enabled"})
    store.put_object(Bucket="plain", Key="new.jsonl", Body=JSONL)
    driver = make()
    assert "#version=" in driver.index("s3://plain/new.jsonl", "idx")["source"]
    assert "#etag=" in driver.index("s3://plain/old.jsonl", "idx")["source"]


@pytest.mark.parametrize("name", ["a.csv", "a.json", "a.yaml"])
def test_other_formats_are_indexed_as_a_local_copy(make: Make, name: str) -> None:
    driver = make()
    driver.write(f"s3://plain/{name}", ROWS)
    rows = driver.index(f"s3://plain/{name}", "idx")
    assert (rows["source"], rows["format"], rows["count"]) == ("idx/a.jsonl", "jsonl", 5)
    assert list(driver.slice(rows, 4, 5)) == ROWS[4:]


def test_only_the_bytes_that_are_needed_are_asked_for(requests: Requests) -> None:
    driver, sent = requests
    driver.write("s3://plain/a.jsonl", ROWS)
    rows = driver.index("s3://plain/a.jsonl", "idx")
    length = len(JSONL) // 5
    sent.clear()
    assert list(driver.slice(rows, 1, 3)) == ROWS[1:3]
    [ranged] = [p for name, p in sent if name == "GetObject"]
    assert ranged["Range"] == f"bytes={length}-{3 * length - 1}" and "IfMatch" in ranged
    sent.clear()
    chunk = {**{k: rows[k] for k in ("source", "size", "mtime_ns", "snapshot")}}
    assert driver.read_range({**chunk, "start": 2, "stop": 9}) == JSONL[2:9]
    assert [p["Range"] for name, p in sent if name == "GetObject"] == ["bytes=2-8"]


def test_index_writes_into_a_local_folder(make: Make) -> None:
    text = refused(lambda: make().index("s3://plain/a.jsonl", "s3://plain/idx"))
    assert "index writes into a local folder" in text


@pytest.mark.parametrize("path", ["s3://plain/report#version=2", "s3://plain/n#etag=x.txt"])
def test_a_marked_address_is_not_written(make: Make, store: Any, path: str) -> None:
    store.put_object(Bucket="plain", Key="report", Body=b"KEEP ME")
    driver = make()
    for call in (lambda: driver.write(path, "new"), lambda: driver.writer(path)):
        with pytest.raises(DriverError, match="#version=") as error:
            call()
        assert (error.value.kind, error.value.retryable) == ("invalid_request", False)
    assert store.get_object(Bucket="plain", Key="report")["Body"].read() == b"KEEP ME"
    assert store.list_objects_v2(Bucket="plain")["KeyCount"] == 1


def test_a_local_name_with_a_mark_keeps_its_format(make: Make) -> None:
    driver = make()
    driver.write("loc#etag=1.csv", [{"a": "1"}])
    assert driver.read("loc#etag=1.csv") == [{"a": "1"}]


GLOB_KEYS = ("g/a", "g/b/c", "g/^", "g/x")


@pytest.mark.parametrize(
    ("pattern", "found"),
    [
        ("g/**", ["g/^", "g/a", "g/b/c", "g/x"]),
        ("g/b[!x]c", []),
        ("g/[^x]", ["g/^", "g/x"]),
        ("g/[!]]", ["g/^", "g/a", "g/x"]),
        ("g/[!]", []),
    ],
)
def test_globs_are_the_same_as_local(
    make: Make, store: Any, tmp_path: Path, pattern: str, found: list[str]
) -> None:
    for key in GLOB_KEYS:
        store.put_object(Bucket="plain", Key=key, Body=b"")
        (tmp_path / key).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / key).write_bytes(b"")
    driver = make()
    assert driver.list(f"s3://plain/{pattern}") == [f"s3://plain/{key}" for key in found]
    assert driver.list(pattern) == found


def test_a_bad_range_in_a_glob_is_refused(make: Make) -> None:
    with pytest.raises(DriverError) as error:
        make().list("s3://plain/[z-a]")
    assert (error.value.kind, error.value.retryable) == ("invalid_request", False)


@pytest.mark.parametrize("fault", ["short", "range ignored"])
def test_a_range_answer_with_other_bytes_is_unavailable(
    make: Make, store: Any, monkeypatch: pytest.MonkeyPatch, fault: str
) -> None:
    store.put_object(Bucket="plain", Key="x.txt", Body=b"0123456789" * 10)
    driver = make()
    real = driver.client.get_object

    def faulty(**params: Any) -> Any:
        if fault == "range ignored":
            del params["Range"]
            return real(**params)
        found = real(**params)
        found["Body"] = io.BytesIO(found["Body"].read()[:-10])
        return found

    monkeypatch.setattr(driver.client, "get_object", faulty)
    source = driver._resolve("s3://plain/x.txt")
    with pytest.raises(DriverError) as error, source.open("rb", buffering=0) as stream:
        stream.seek(5)
        stream.readall()
    assert (error.value.kind, error.value.retryable) == ("unavailable", True)
