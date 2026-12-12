"""Indexing a list file in one read: the records, the offsets, the snapshot and the hash.

Every function works on paths it is given and holds one block of the file, one line, and one
block of offsets in memory: memory does not grow with the file. The offsets file is the
core's format (docs/19, docs/20 · Indexing): little-endian `uint64`, the byte offset where
each record starts, then the end offset.
"""

from __future__ import annotations

import csv
import hashlib
import json
import struct
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import IO, Any

import yaml
from skein.rows.formats import split_record

from skein_drivers_files.formats import FormatError, iter_json_items

BLOCK = 1 << 20  # bytes read at a time
OFFSETS_BLOCK = 1 << 16  # offsets held before they are written
BOM = b"\xef\xbb\xbf"
LINE_FORMATS = ("csv", "tsv", "jsonl", "text")


class NeedsCopy(Exception):
    """A cloned file has blank lines, which are not records: write a copy without them."""


@dataclass
class Indexed:
    count: int = 0
    sha256: str = ""
    header: list[str] = field(default_factory=list)
    size: int = 0  # of the file the offsets describe
    bytes_read: int = 0


class OffsetsWriter:
    """Writes record starts to a file in blocks, then the end offset."""

    def __init__(self, stream: IO[bytes]) -> None:
        self._stream = stream
        self._pending: list[int] = []
        self.count = 0

    def start(self, offset: int) -> None:
        self._pending.append(offset)
        self.count += 1
        if len(self._pending) >= OFFSETS_BLOCK:
            self._flush()

    def _flush(self) -> None:
        self._stream.write(struct.pack(f"<{len(self._pending)}Q", *self._pending))
        self._pending = []

    def finish(self, end: int) -> None:
        self._pending.append(end)
        self._flush()


def _blocks(stream: IO[bytes], digest: Any, indexed: Indexed) -> Iterator[bytes]:
    while block := stream.read(BLOCK):
        digest.update(block)
        indexed.bytes_read += len(block)
        yield block


def _lines(stream: IO[bytes], digest: Any, indexed: Indexed) -> Iterator[bytes]:
    """The physical lines of the stream with their `\\n`, block by block."""
    carry = b""
    for block in _blocks(stream, digest, indexed):
        parts = (carry + block).split(b"\n")
        carry = parts.pop()
        for part in parts:
            yield part + b"\n"
    if carry:
        yield carry


def _check_csv(line: bytes, kind: str, number: int) -> list[str] | None:
    """The cells of a CSV or TSV line when they are needed: only a line with a quote can
    leave a field open, so the others are not parsed (the header always is)."""
    text = line.decode("utf-8").rstrip("\r\n")
    try:
        return split_record(text, kind)
    except csv.Error:
        raise FormatError(
            "multi-line records are not supported: a quoted field is still open", number
        ) from None


def index_lines(
    source: Path,
    kind: str,
    offsets: IO[bytes],
    copy: IO[bytes] | None,
    drop_blank_in_place: bool = False,
) -> Indexed:
    """Index a CSV, TSV, JSONL or text file. With `copy`, write the lines (without blank
    ones) to it as they are read and give offsets into the copy; without it, give offsets into
    the original. `drop_blank_in_place` (a clone) raises `NeedsCopy` at the first blank line."""
    digest = hashlib.sha256()
    indexed = Indexed()
    writer = OffsetsWriter(offsets)
    position = 0
    number = 0
    header_seen = kind not in ("csv", "tsv")
    with source.open("rb", buffering=0) as stream:
        for line in _lines(stream, digest, indexed):
            number += 1
            body = line[len(BOM) :] if number == 1 and line.startswith(BOM) else line
            if kind != "text" and not body.strip():
                if copy is not None:
                    continue  # blank lines are not copied: they are not records
                if drop_blank_in_place:
                    raise NeedsCopy
                position += len(line)
                continue
            try:
                if not header_seen:
                    indexed.header = _check_csv(body, kind, number) or []
                    header_seen = True
                else:
                    if kind in ("csv", "tsv"):
                        if b'"' in body:
                            _check_csv(body, kind, number)
                    elif kind == "jsonl":
                        json.loads(body)
                    else:
                        body.decode("utf-8")
                    writer.start(position)
            except UnicodeDecodeError as error:
                raise FormatError(
                    f"cannot decode the file as UTF-8: {error.reason}", number
                ) from None
            except json.JSONDecodeError as error:
                raise FormatError(f"not valid JSON: {error.msg}", number) from None
            if copy is not None:
                copy.write(line)
            position += len(line)
    writer.finish(position)
    indexed.count = writer.count
    indexed.sha256 = digest.hexdigest()
    indexed.size = position
    return indexed


class _Hashing:
    """A binary stream that hashes and counts what is read from it. `seek` starts the hash
    again: `iter_json_items` first reads from the start to look for the array, then reads the
    file again, and the hash must be of the file once."""

    def __init__(self, stream: IO[bytes]) -> None:
        self._stream = stream
        self.digest = hashlib.sha256()
        self.total = 0  # every byte read, scans included

    def read(self, size: int = -1) -> bytes:
        data = self._stream.read(size)
        self.digest.update(data)
        self.total += len(data)
        return data

    def tell(self) -> int:
        return self._stream.tell()

    def seek(self, offset: int, whence: int = 0) -> int:
        self.digest = hashlib.sha256()
        return self._stream.seek(offset, whence)


def index_structured(
    source: Path, kind: str, at: str, encoding: str, offsets: IO[bytes], copy: IO[bytes]
) -> Indexed:
    """Index a JSON or YAML file: write one item per line as JSONL to `copy`, and the offsets
    of those lines. JSON is streamed with `ijson`; YAML is loaded whole."""
    indexed = Indexed()
    writer = OffsetsWriter(offsets)
    position = 0
    hashing: _Hashing | None = None

    def items() -> Iterator[Any]:
        nonlocal hashing
        if kind == "json":
            with source.open("rb") as stream:
                hashing = _Hashing(stream)
                yield from iter_json_items(hashing, at, encoding)  # type: ignore[arg-type]
                while hashing.read(BLOCK):  # whatever follows the array is part of the file
                    pass
            return
        raw = source.read_bytes()
        indexed.sha256 = hashlib.sha256(raw).hexdigest()
        indexed.bytes_read = len(raw)
        try:
            data = yaml.safe_load(raw.decode(encoding))
        except yaml.YAMLError as error:
            mark = getattr(error, "problem_mark", None)
            raise FormatError(
                f"not valid YAML: {getattr(error, 'problem', error)}",
                mark.line + 1 if mark else None,
            ) from None
        except UnicodeDecodeError as error:
            raise FormatError(f"cannot decode the file as {encoding}: {error.reason}") from None
        if not isinstance(data, list):
            raise FormatError(
                "expected a list at the top of the YAML file, "
                f"found {'nothing' if data is None else type(data).__name__}"
            )
        yield from data

    for item in items():
        try:
            line = (json.dumps(item, ensure_ascii=False) + "\n").encode("utf-8")
        except (TypeError, ValueError) as error:
            raise FormatError(f"an item does not fit JSON: {error}") from None
        writer.start(position)
        copy.write(line)
        position += len(line)
    writer.finish(position)
    if hashing is not None:
        indexed.sha256 = hashing.digest.hexdigest()
        indexed.bytes_read = hashing.total
    indexed.count = writer.count
    indexed.size = position
    return indexed
