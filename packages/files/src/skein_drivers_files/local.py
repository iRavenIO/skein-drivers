"""`LocalFiles`: the implementation of the `files` contract, for files on the disk of the
machine the job runs on (docs/files.md)."""

from __future__ import annotations

import builtins
import codecs
import contextlib
import csv
import json
import os
import re
import stat
import struct
import uuid
import weakref
from collections.abc import Callable, Iterable, Iterator
from itertools import islice
from pathlib import Path
from typing import IO, Any, TypeVar

from skein import Settings, setting
from skein.rows.formats import split_record
from skein.sdk.driver import DriverError

from skein_drivers_files.clone import clone
from skein_drivers_files.contract import Files, RowWriter
from skein_drivers_files.formats import (
    FormatError,
    ItemWriter,
    csv_encoding,
    detect,
    iter_items,
    iter_json_items,
    read_all,
    write_all,
)
from skein_drivers_files.indexing import (
    BLOCK,
    LINE_FORMATS,
    Indexed,
    NeedsCopy,
    index_lines,
    index_structured,
)

T = TypeVar("T")
# Control characters, and the signs that turn the direction of writing. They can change what a
# terminal shows. Joiners stay, so emoji and the letters of every language stay as they are.
CONTROLS = re.compile("[\\x00-\\x1f\\x7f-\\x9f\\u061c\\u200e\\u200f\\u202a-\\u202e\\u2066-\\u2069]")


def _one_line(text: str) -> str:
    """The text on one line, without control characters: a parser quotes the file."""
    return " ".join(CONTROLS.sub(" ", text).split())


def _fail(error: Exception, path: str) -> DriverError:
    """The `DriverError` of an exception, with `retryable` as in docs/files.md · Errors."""
    if isinstance(error, DriverError):
        return error
    if isinstance(error, FileNotFoundError):
        return DriverError(_one_line(f"{path}: no such file"), kind="invalid_request")
    if isinstance(error, IsADirectoryError | NotADirectoryError):
        return DriverError(_one_line(f"{path}: not a file"), kind="invalid_request")
    if isinstance(error, UnicodeError):
        return DriverError(
            _one_line(f"{path}: cannot decode the file: {error}"), kind="invalid_request"
        )
    if isinstance(error, FormatError):
        return DriverError(_one_line(f"{path}: {error}"), kind="invalid_request")
    if isinstance(error, OSError):
        return DriverError(_one_line(f"{path}: {error.strerror or error}"), kind="unavailable")
    raise error


def _new_file(folder: Path, prefix: str) -> tuple[int, str]:
    """A new temporary file with the mode of a normal file under the umask."""
    name = str(folder / f"{prefix}{uuid.uuid4().hex}.tmp")
    return os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666), name


def _followed(target: Path) -> Path:
    """What a write replaces: of a symbolic link, its target."""
    return Path(os.path.realpath(target)) if target.is_symlink() else target


def _remove(handle: IO[str], temporary: str) -> None:
    with contextlib.suppress(OSError):
        handle.close()
    with contextlib.suppress(OSError):
        os.unlink(temporary)


class LocalRowWriter(RowWriter):
    """Writes into a temporary file in the target's folder; `close` replaces the target."""

    def __init__(self, owner: LocalFiles, shown: str, target: Path, format: str) -> None:
        super().__init__()
        self._owner, self._shown, self._target, self._format = owner, shown, target, format
        self._done = False
        self._handle, self._temporary = owner._temporary(target, shown)
        try:
            self._items = ItemWriter(format, self._handle)
        except FormatError as error:
            _remove(self._handle, self._temporary)
            raise _fail(error, shown) from None
        # A writer that is never closed leaves nothing behind once it is collected.
        self._cleanup = weakref.finalize(self, _remove, self._handle, self._temporary)

    def write(self, item: Any) -> None:
        if self._done:
            raise DriverError(f"{self._shown}: the writer is closed", kind="invalid_request")
        try:
            self._items.write(item)
        except (OSError, FormatError, UnicodeError) as error:
            raise _fail(error, self._shown) from None
        self.count = self._items.count

    def close(self) -> None:
        if self._done:
            return
        self._done = True
        try:
            self._items.finish()
            self._handle.flush()
            os.fsync(self._handle.fileno())
            size = os.fstat(self._handle.fileno()).st_size
            self._handle.close()
            os.replace(self._temporary, self._target)
        except (OSError, FormatError, UnicodeError) as error:
            self.abort()
            raise _fail(error, self._shown) from None
        self._cleanup.detach()
        self._items.discard()
        self._owner._written(self._shown, self._format, self.count, size)

    def abort(self) -> None:
        self._done = True
        self._items.discard()
        self._cleanup()


class LocalFiles(Files):
    """Files on the disk of the machine the job runs on."""

    class Config(Settings):
        root: str = setting(
            ".", doc="The folder relative paths start from, relative to the project root."
        )
        encoding: str = setting("utf-8", doc="The encoding of every text format.")
        snapshot: bool = setting(
            True,
            doc="index makes a snapshot of the file. With false, source is the original "
            "and every slice checks it for changes.",
        )

    config: Config  # the core sets it before a capability runs

    # ---- helpers ----------------------------------------------------------------------

    def _root(self) -> Path:
        base = self.project_root if self.project_root is not None else Path.cwd()
        return base / self.config.root

    def _resolve(self, path: str) -> Path:
        if not path:
            raise DriverError("the path is empty", kind="invalid_request")
        found = Path(path)
        return found if found.is_absolute() else self._root() / found

    def _format(self, path: str, format: str) -> str:
        try:
            return detect(path, format)
        except FormatError as error:
            raise _fail(error, path) from None

    def _debug(self, **fields: object) -> None:
        if self.log is not None:
            self.log.debug("files", **fields)

    def _count(self, name: str, number: float) -> None:
        if self.metrics is not None and number:
            self.metrics.add(name, number)

    def _written(self, shown: str, format: str, rows: int, size: int) -> None:
        self._count("files_rows_written", rows)
        self._debug(op="write", path=shown, format=format, rows=rows, bytes=size)

    def _open(self, path: Path, format: str) -> IO[str]:
        if format in ("csv", "tsv"):
            encoding = csv_encoding(self.config.encoding)
            return path.open("r", encoding=encoding, newline="")  # `csv` reads the line ends
        if format == "jsonl":  # also without a byte order mark, as `index` reads it
            return path.open("r", encoding=csv_encoding(self.config.encoding))
        return path.open("r", encoding=self.config.encoding)

    def _guard(self, shown: str, work: Callable[[], T]) -> T:
        try:
            return work()
        except (OSError, FormatError, UnicodeError) as error:
            raise _fail(error, shown) from None

    def _temporary(self, target: Path, shown: str) -> tuple[IO[str], str]:
        """A new temporary file in the folder of `target` (made if it is missing)."""
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            descriptor, name = _new_file(target.parent, f".{target.name}.")
            if target.exists():  # a file that is replaced keeps its mode
                os.chmod(name, stat.S_IMODE(target.stat().st_mode))
        except OSError as error:
            raise _fail(error, shown) from None
        return os.fdopen(descriptor, "w", encoding=self.config.encoding, newline="\n"), name

    # ---- the capabilities -------------------------------------------------------------

    def read(self, path: str, format: str = "") -> Any:
        target, kind = self._resolve(path), self._format(path, format)
        self._debug(op="read", path=path, format=kind)

        def work() -> Any:
            with self._open(target, kind) as stream:
                return read_all(kind, stream)

        return self._guard(path, work)

    def rows(
        self, path: str, format: str = "", at: str = "item", start: int = 0, limit: int = 0
    ) -> Iterable[Any]:
        target, kind = self._resolve(path), self._format(path, format)
        if start < 0 or limit < 0:
            raise DriverError("start and limit cannot be negative", kind="invalid_request")
        self._debug(op="rows", path=path, format=kind)
        return self._rows(path, target, kind, at, start, limit)

    def _rows(
        self, path: str, target: Path, kind: str, at: str, start: int, limit: int
    ) -> Iterator[Any]:
        count = 0
        stop = start + limit if limit else None
        try:
            if kind == "json":
                with target.open("rb") as binary:
                    items = iter_json_items(binary, at, self.config.encoding)
                    for item in islice(items, start, stop):
                        count += 1
                        self._count("files_rows_read", 1)
                        yield item
            else:
                with self._open(target, kind) as stream:
                    for item in islice(iter_items(kind, stream), start, stop):
                        count += 1
                        self._count("files_rows_read", 1)
                        yield item
        except (OSError, FormatError, UnicodeError) as error:
            raise _fail(error, path) from None
        finally:
            self._debug(op="rows.end", path=path, format=kind, rows=count)

    def exists(self, path: str) -> bool:
        target = self._resolve(path)
        self._debug(op="exists", path=path)
        return target.is_file()

    def list(self, pattern: str) -> builtins.list[str]:
        if not pattern:
            raise DriverError("the pattern is empty", kind="invalid_request")
        self._debug(op="list", path=pattern)
        given = Path(pattern)
        if given.is_absolute():
            base, relative = Path(given.anchor), str(given.relative_to(given.anchor))
        else:
            base, relative = self._root(), pattern
        root = self._root()
        found: builtins.list[str] = []
        if Path(relative).name == "**":  # any depth: the files too, on every Python
            relative = f"{relative}/*"
        try:
            for item in base.glob(relative) if relative not in ("", ".") else ():
                if not item.is_file():
                    continue
                with contextlib.suppress(ValueError):
                    item = item.relative_to(root)
                found.append(item.as_posix())
        except (OSError, ValueError, NotImplementedError) as error:
            raise DriverError(
                f"{pattern}: not a usable pattern: {error}", kind="invalid_request"
            ) from None
        return sorted(found)

    def write(self, path: str, data: Any, format: str = "") -> str:
        kind = self._format(path, format)
        target = _followed(self._resolve(path))
        handle, temporary = self._temporary(target, path)
        try:
            write_all(kind, data, handle)
            handle.flush()
            os.fsync(handle.fileno())
            size = os.fstat(handle.fileno()).st_size
            handle.close()
            os.replace(temporary, target)
        except (OSError, FormatError, UnicodeError) as error:
            _remove(handle, temporary)
            raise _fail(error, path) from None
        self._written(path, kind, len(data) if isinstance(data, builtins.list) else 0, size)
        return path

    def writer(self, path: str, format: str = "") -> RowWriter:
        kind = self._format(path, format)
        target = _followed(self._resolve(path))
        self._debug(op="writer", path=path, format=kind)
        return LocalRowWriter(self, path, target, kind)

    # ---- large sources ----------------------------------------------------------------

    def index(self, path: str, out_dir: str, format: str = "", at: str = "item") -> dict[str, Any]:
        source, kind = self._resolve(path), self._format(path, format)
        out = self._resolve(out_dir)
        stored = kind if kind in LINE_FORMATS else "jsonl"
        name = source.name if stored == kind else source.stem + ".jsonl"
        if kind in LINE_FORMATS and codecs.lookup(self.config.encoding).name != "utf-8":
            raise DriverError(
                f"{path}: index reads UTF-8 files (the offsets are bytes); "
                f"the encoding setting is {self.config.encoding}",
                kind="invalid_request",
            )
        try:
            if not source.is_file():
                raise FileNotFoundError(path)
            out.mkdir(parents=True, exist_ok=True)
            local = isinstance(source, Path) and (out / name).exists()
            if local and (out / name).samefile(source):
                raise DriverError(
                    f"{path}: out_dir is the folder of the file itself", kind="invalid_request"
                )
            found, cloned = self._index(source, kind, at, out, name)
        except (OSError, FormatError, UnicodeError) as error:
            raise _fail(error, path) from None
        in_place = kind in LINE_FORMATS and not self._copies(source)
        shown = path if in_place else str(Path(out_dir) / name)
        stat = (source if in_place else out / name).stat()
        fields = {
            "source": shown,
            "index": str(Path(out_dir) / (name + ".idx")),
            "count": found.count,
            "format": stored,
            "size": stat.st_size,
            "mtime_ns": stat.st_mtime_ns,
            "sha256": found.sha256,
            "header": found.header,
            "snapshot": not in_place,
        }
        self._count("files_rows_indexed", found.count)
        self._count("files_bytes_indexed", source.stat().st_size)
        self._count("files_bytes_read", found.bytes_read)
        self._debug(op="index", path=path, rows=found.count, clone=cloned)
        return fields

    # What a driver for files elsewhere does in another way (skein-drivers-s3).

    def _copies(self, source: Path) -> bool:
        """Whether `index` makes a snapshot of a JSONL or text file."""
        return self.config.snapshot

    def _until(self, source: Path, stop: int) -> Path:
        """The same file, of which nothing after byte `stop` will be read."""
        return source

    def _index(
        self, source: Path, kind: str, at: str, out: Path, name: str
    ) -> tuple[Indexed, bool]:
        """Write the snapshot and the offsets into `out`; temporary files first, then renamed."""
        offsets, offsets_name = _new_file(out, f".{name}.idx.")
        made: list[str] = [offsets_name]
        cloned = False
        try:
            with os.fdopen(offsets, "wb") as idx:
                if kind not in LINE_FORMATS:
                    copy, copy_name = _new_file(out, f".{name}.")
                    made.append(copy_name)
                    with os.fdopen(copy, "wb") as snapshot:
                        found = index_structured(
                            source, kind, at, self.config.encoding, idx, snapshot
                        )
                    os.replace(copy_name, out / name)
                elif not self._copies(source):
                    found = index_lines(source, kind, idx, None)
                else:
                    target = out / f".{name}.{uuid.uuid4().hex}.clone.tmp"
                    made.append(str(target))
                    found, cloned = self._index_snapshot(source, kind, idx, target)
                    os.replace(target, out / name)
            os.replace(offsets_name, out / (name + ".idx"))
        finally:
            for leftover in made:
                with contextlib.suppress(OSError):
                    os.unlink(leftover)
        return found, cloned

    def _index_snapshot(
        self, source: Path, kind: str, idx: IO[bytes], target: Path
    ) -> tuple[Indexed, bool]:
        """A clone of the file when the file system can make one, else a copy written while
        the file is read (one read, one write)."""
        if clone(source, target):
            try:
                return index_lines(source, kind, idx, None, drop_blank_in_place=True), True
            except NeedsCopy:
                target.unlink()
                idx.seek(0)
                idx.truncate()
        with target.open("wb") as copy:
            return index_lines(source, kind, idx, copy), False

    def _unchanged(self, source: Path, size: int, mtime_ns: int) -> None:
        """The original of an index without a snapshot must be as it was when indexed."""
        try:
            stat = source.stat()
        except OSError as error:
            raise _fail(error, str(source)) from None
        if (stat.st_size, stat.st_mtime_ns) != (size, mtime_ns):
            raise DriverError(
                f"{source}: the file changed after it was indexed", kind="invalid_request"
            )

    def slice(self, rows: dict[str, Any], start: int, stop: int) -> Iterable[Any]:
        count = int(rows["count"])
        if not 0 <= start <= stop <= count:
            raise ValueError(
                f"rows {start} to {stop} are out of range: the source has {count} rows"
            )
        shown = str(rows["source"])
        source, index = self._resolve(shown), self._resolve(str(rows["index"]))
        if not rows.get("snapshot", True):
            self._unchanged(source, int(rows["size"]), int(rows["mtime_ns"]))
        first, last = self._offsets(index, start, stop) if start < stop else (0, 0)
        self._debug(op="slice", path=shown, start=start, stop=stop)
        return self._slice(shown, source, rows, first, last)

    def _offsets(self, index: Path, start: int, stop: int) -> tuple[int, int]:
        try:
            with index.open("rb") as stream:
                stream.seek(8 * start)
                low = stream.read(8)
                stream.seek(8 * stop)
                high = stream.read(8)
        except OSError as error:
            raise _fail(error, str(index)) from None
        if len(low) < 8 or len(high) < 8:
            raise DriverError(
                f"{index}: the offsets file is shorter than the count", kind="invalid_request"
            )
        return struct.unpack("<Q", low)[0], struct.unpack("<Q", high)[0]

    def _slice(
        self, shown: str, source: Path, rows: dict[str, Any], first: int, last: int
    ) -> Iterator[Any]:
        kind = str(rows["format"])
        header = list(rows.get("header") or [])
        read = 0
        try:
            if first == last:
                return
            with self._until(source, last).open("rb") as stream:
                stream.seek(first)
                for line in _range_lines(stream, last - first):
                    read += len(line)
                    item = _parse_line(kind, line, header)
                    if item is _BLANK:
                        continue
                    self._count("files_rows_read", 1)
                    yield item
        except (OSError, FormatError, UnicodeError) as error:
            raise _fail(error, shown) from None
        finally:
            self._count("files_bytes_read", read)

    def read_range(self, chunk: dict[str, Any]) -> bytes:
        start, stop, size = int(chunk["start"]), int(chunk["stop"]), int(chunk["size"])
        if not 0 <= start <= stop <= size:
            raise ValueError(f"bytes {start} to {stop} are out of range: the file has {size} bytes")
        shown = str(chunk["source"])
        source = self._resolve(shown)
        if not chunk.get("snapshot", True):
            self._unchanged(source, size, int(chunk["mtime_ns"]))
        try:
            with self._until(source, stop).open("rb") as stream:
                stream.seek(start)
                data = stream.read(stop - start)
        except OSError as error:
            raise _fail(error, shown) from None
        if len(data) != stop - start:
            raise DriverError(
                f"{shown}: the file is shorter than the chunk", kind="invalid_request"
            )
        self._count("files_bytes_read", len(data))
        self._debug(op="read_range", path=shown, bytes=len(data))
        return data


_BLANK = object()


def _range_lines(stream: IO[bytes], length: int) -> Iterator[bytes]:
    """The lines of the next `length` bytes of the stream, read in blocks."""
    carry = b""
    remaining = length
    while remaining:
        block = stream.read(min(BLOCK, remaining))
        if not block:
            raise DriverError("the file is shorter than its index says", kind="invalid_request")
        remaining -= len(block)
        parts = (carry + block).split(b"\n")
        carry = parts.pop()
        for part in parts:
            yield part + b"\n"
    if carry:
        yield carry


def _parse_line(kind: str, line: bytes, header: list[str]) -> Any:
    text = line.decode("utf-8-sig").rstrip("\r\n")
    if kind == "text":
        return text
    if not text.strip():
        return _BLANK
    if kind in ("csv", "tsv"):
        try:
            cells = split_record(text, kind)
        except csv.Error:
            raise FormatError("a quoted field is still open at the end of the line") from None
        return {name: cells[k] if k < len(cells) else "" for k, name in enumerate(header)}
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        raise FormatError(f"not valid JSON: {error.msg}") from None
