"""The formats of the `files` driver: detection, readers and writers on open streams.

Nothing here opens a path. The text formats work on text streams (opened by the caller with
the `encoding` setting; CSV and TSV with `newline=""`). JSON items are the exception: `ijson`
reads bytes, so `iter_json_items` takes a binary stream and an encoding. Every parse error
is a `FormatError` with the line when it is known; the driver turns it into a `DriverError`.
"""

from __future__ import annotations

import codecs
import csv
import json
import tempfile
from collections.abc import Iterable, Iterator
from pathlib import Path
from typing import IO, Any

import ijson
import yaml

FORMATS = ("csv", "tsv", "json", "jsonl", "yaml", "text")

_EXTENSIONS = {
    ".csv": "csv",
    ".tsv": "tsv",
    ".json": "json",
    ".jsonl": "jsonl",
    ".ndjson": "jsonl",
    ".yaml": "yaml",
    ".yml": "yaml",
}


class FormatError(Exception):
    """A file that cannot be parsed, or data that does not fit the format."""

    def __init__(self, message: str, line: int | None = None) -> None:
        super().__init__(message if line is None else f"{message} (line {line})")
        self.message = message
        self.line = line


def detect(path: str | Path, format: str = "") -> str:
    """The format: the given one, else from the extension, else `text`."""
    if format:
        if format not in FORMATS:
            raise FormatError(f"unknown format {format!r}; use one of {', '.join(FORMATS)}")
        return format
    return _EXTENSIONS.get(Path(path).suffix.lower(), "text")


def _delimiter(format: str) -> str:
    return "\t" if format == "tsv" else ","


# ---- readers of the whole file -------------------------------------------------------------


def read_all(format: str, stream: IO[str]) -> Any:
    """The whole content, parsed: see the table of formats in docs/files.md."""
    if format == "text":
        return stream.read()
    if format in ("csv", "tsv"):
        return list(_csv_rows(format, stream))
    if format == "jsonl":
        return list(_jsonl_items(stream))
    if format == "json":
        try:
            return json.load(stream)
        except json.JSONDecodeError as error:
            raise FormatError(f"not valid JSON: {error.msg}", error.lineno) from None
    return _yaml(stream)


def _yaml(stream: IO[str]) -> Any:
    try:
        return yaml.safe_load(stream)
    except yaml.YAMLError as error:
        mark = getattr(error, "problem_mark", None)
        reason = getattr(error, "problem", None) or "not valid YAML"
        raise FormatError(f"not valid YAML: {reason}", mark.line + 1 if mark else None) from None


# ---- readers of the items, one at a time ---------------------------------------------------


def iter_items(format: str, stream: IO[str]) -> Iterator[Any]:
    """The items of a text-stream format, one at a time. Not `json`: see `iter_json_items`.
    A YAML file is loaded whole, and its top-level list is yielded."""
    if format in ("csv", "tsv"):
        yield from _csv_rows(format, stream)
    elif format == "jsonl":
        yield from _jsonl_items(stream)
    elif format == "text":
        for line in stream:
            yield line.rstrip("\r\n")
    elif format == "yaml":
        data = _yaml(stream)
        if not isinstance(data, list):
            raise FormatError(f"expected a list at the top of the YAML file, found {_kind(data)}")
        yield from data
    else:
        raise FormatError(f"{format} items are read with iter_json_items")


def _kind(value: Any) -> str:
    return "nothing" if value is None else type(value).__name__


def csv_encoding(encoding: str) -> str:
    """UTF-8 with a byte order mark at the start of the file is read without the mark."""
    return "utf-8-sig" if codecs.lookup(encoding).name == "utf-8" else encoding


def _csv_rows(format: str, stream: IO[str]) -> Iterator[dict[str, str]]:
    """The records of a CSV or TSV file. The core's `csv_records` gives the same ones, but it
    drops a cell without a column in silence; here that is an error with its line."""
    reader = csv.reader(stream, delimiter=_delimiter(format), strict=True)
    header: list[str] | None = None
    try:
        for cells in reader:
            if not cells or (len(cells) == 1 and cells[0].isspace()):
                continue  # a blank line, as in the core's reader
            if header is None:
                header = cells
                continue
            if len(cells) > len(header):
                raise FormatError(
                    f"{len(cells)} cells, but the header has {len(header)}", reader.line_num
                )
            yield {
                name: cells[position] if position < len(cells) else ""
                for position, name in enumerate(header)
            }
    except csv.Error as error:
        raise FormatError(f"not valid {format.upper()}: {error}", reader.line_num) from None


def _jsonl_items(stream: IO[str]) -> Iterator[Any]:
    for number, line in enumerate(stream, start=1):
        if not line.strip():
            continue
        try:
            yield json.loads(line)
        except json.JSONDecodeError as error:
            raise FormatError(f"not valid JSON: {error.msg}", number) from None


class _Utf8:
    """A binary stream of UTF-8 over a stream in another encoding (`ijson` reads UTF-8)."""

    def __init__(self, stream: IO[bytes], encoding: str) -> None:
        self._reader = codecs.getreader(encoding)(stream)

    def read(self, size: int = -1) -> bytes:
        return self._reader.read(size).encode("utf-8")


def _utf8(stream: IO[bytes], encoding: str) -> IO[bytes]:
    if codecs.lookup(encoding).name == "utf-8":
        return stream
    return _Utf8(stream, encoding)  # type: ignore[return-value]


def _has_array(stream: IO[bytes], array: str) -> bool:
    return any(
        prefix == array and event == "start_array"
        for prefix, event, _ in ijson.parse(stream, use_float=True)
    )


def iter_json_items(stream: IO[bytes], at: str = "item", encoding: str = "utf-8") -> Iterator[Any]:
    """The items under the `ijson` prefix `at` of a JSON file on a binary stream, one at a
    time, without loading the file. `at` that ends in `item` names an array, and a file with
    no array there is an error (found by a first pass that stops at the array, so the stream
    must be seekable). Floats come as `float`."""
    array = "" if at == "item" else at[: -len(".item")] if at.endswith(".item") else None
    try:
        if array is not None:
            start = stream.tell()
            found = _has_array(_utf8(stream, encoding), array)
            stream.seek(start)
            if not found:
                raise FormatError(f"no array at {at!r} in the JSON file")
        yield from ijson.items(_utf8(stream, encoding), at, use_float=True)
    except ijson.JSONError as error:
        raise FormatError(f"not valid JSON: {error}") from None
    except UnicodeError as error:
        raise FormatError(f"cannot decode the file as {encoding}: {error}") from None


# ---- writers of the whole value ------------------------------------------------------------


def write_all(format: str, data: Any, stream: IO[str]) -> None:
    """Write `data` as the whole file."""
    if format in ("csv", "tsv"):
        if not isinstance(data, list) or not all(isinstance(row, dict) for row in data):
            raise FormatError(f"{format} takes a list of dicts, got {_kind(data)}")
        _write_csv(format, data, stream)
    elif format == "json":
        try:
            stream.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        except (TypeError, ValueError) as error:
            raise FormatError(f"data does not fit JSON: {error}") from None
    elif format == "jsonl":
        if not isinstance(data, list):
            raise FormatError(f"jsonl takes a list, got {_kind(data)}")
        for item in data:
            stream.write(_dumps(item) + "\n")
    elif format == "yaml":
        try:
            yaml.safe_dump(data, stream, sort_keys=False, allow_unicode=True)
        except yaml.YAMLError as error:
            raise FormatError(f"data does not fit YAML: {error}") from None
    else:
        if isinstance(data, str):
            stream.write(data)
        elif isinstance(data, list) and all(isinstance(line, str) for line in data):
            stream.write("".join(line + "\n" for line in data))
        else:
            raise FormatError(f"text takes a string or a list of lines, got {_kind(data)}")


def _dumps(item: Any) -> str:
    try:
        return json.dumps(item, ensure_ascii=False)
    except (TypeError, ValueError) as error:
        raise FormatError(f"data does not fit JSON: {error}") from None


def _cell(value: Any) -> str:
    return "" if value is None else str(value)


def _check_blank(columns: list[str], row: dict[str, Any]) -> None:
    """With one column, a cell of spaces is a blank line, which a reader skips."""
    if len(columns) == 1 and _cell(row.get(columns[0])).isspace():
        raise FormatError("a row whose only cell is only spaces cannot be kept in CSV")


def _columns(rows: Iterable[dict[str, Any]]) -> list[str]:
    return list(dict.fromkeys(key for row in rows for key in row))


def _write_csv(format: str, rows: list[dict[str, Any]], stream: IO[str]) -> None:
    columns = _columns(rows)
    out = csv.writer(stream, delimiter=_delimiter(format), lineterminator="\n")
    if columns:
        out.writerow(columns)
    for row in rows:
        _check_blank(columns, row)
        out.writerow([_cell(row.get(column)) for column in columns])


# ---- writers of items, one at a time -------------------------------------------------------


class ItemWriter:
    """Writes items one at a time to a text stream; `finish` completes the file.

    CSV and TSV take their columns from the keys in the order they first appear, which is
    only known at the end: the items wait in a temporary file (JSON lines) and the CSV is
    written by `finish`. Memory stays flat."""

    def __init__(self, format: str, stream: IO[str]) -> None:
        if format == "yaml":
            raise FormatError("yaml has no writer: it is loaded whole; use write")
        self.format = format
        self.stream = stream
        self.count = 0
        self._spool: IO[str] | None = None
        if format in ("csv", "tsv"):
            self._spool = tempfile.TemporaryFile("w+", encoding="utf-8")  # noqa: SIM115 (closed by discard)
        elif format == "json":
            stream.write("[\n")

    def write(self, item: Any) -> None:
        if self.format in ("csv", "tsv"):
            if not isinstance(item, dict):
                raise FormatError(f"{self.format} takes dicts, got {_kind(item)}")
            assert self._spool is not None
            self._spool.write(_dumps(item) + "\n")
        elif self.format == "json":
            self.stream.write(("" if self.count == 0 else ",\n") + _dumps(item))
        elif self.format == "jsonl":
            self.stream.write(_dumps(item) + "\n")
        else:
            if not isinstance(item, str):
                raise FormatError(f"text takes lines (strings), got {_kind(item)}")
            self.stream.write(item + "\n")
        self.count += 1

    def finish(self) -> None:
        if self.format == "json":
            self.stream.write("\n]\n" if self.count else "]\n")
        elif self._spool is not None:
            spool = self._spool
            spool.seek(0)
            columns = _columns(json.loads(line) for line in spool)
            spool.seek(0)
            out = csv.writer(self.stream, delimiter=_delimiter(self.format), lineterminator="\n")
            if columns:
                out.writerow(columns)
            for line in spool:
                row = json.loads(line)
                _check_blank(columns, row)
                out.writerow([_cell(row.get(column)) for column in columns])
            self.discard()

    def discard(self) -> None:
        if self._spool is not None:
            self._spool.close()
            self._spool = None
