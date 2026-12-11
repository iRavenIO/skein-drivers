"""`LocalFiles`: the implementation of the `files` contract, for files on the disk of the
machine the job runs on (docs/files.md)."""

from __future__ import annotations

import builtins
import contextlib
import os
import tempfile
import weakref
from collections.abc import Callable, Iterable, Iterator
from itertools import islice
from pathlib import Path
from typing import IO, Any, TypeVar

from skein import Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_files.contract import Files, RowWriter
from skein_drivers_files.formats import (
    FormatError,
    ItemWriter,
    detect,
    iter_items,
    iter_json_items,
    read_all,
    write_all,
)

T = TypeVar("T")


def _fail(error: Exception, path: str) -> DriverError:
    """The `DriverError` of an exception, with `retryable` as in docs/files.md · Errors."""
    if isinstance(error, DriverError):
        return error
    if isinstance(error, FileNotFoundError):
        return DriverError(f"{path}: no such file", retryable=False)
    if isinstance(error, IsADirectoryError | NotADirectoryError):
        return DriverError(f"{path}: not a file", retryable=False)
    if isinstance(error, UnicodeError):
        return DriverError(f"{path}: cannot decode the file: {error}", retryable=False)
    if isinstance(error, FormatError):
        return DriverError(f"{path}: {error}", retryable=False)
    if isinstance(error, OSError):
        return DriverError(f"{path}: {error.strerror or error}", retryable=True)
    raise error


def _newline(format: str) -> str | None:
    return "" if format in ("csv", "tsv") else None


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
            raise DriverError(f"{self._shown}: the writer is closed", retryable=False)
        try:
            self._items.write(item)
        except (OSError, FormatError) as error:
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

    config: Config  # the core sets it before a capability runs

    # ---- helpers ----------------------------------------------------------------------

    def _root(self) -> Path:
        base = self.project_root if self.project_root is not None else Path.cwd()
        return base / self.config.root

    def _resolve(self, path: str) -> Path:
        if not path:
            raise DriverError("the path is empty", retryable=False)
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
        return path.open("r", encoding=self.config.encoding, newline=_newline(format))

    def _guard(self, shown: str, work: Callable[[], T]) -> T:
        try:
            return work()
        except (OSError, FormatError, UnicodeError) as error:
            raise _fail(error, shown) from None

    def _temporary(self, target: Path, shown: str) -> tuple[IO[str], str]:
        """A new temporary file in the folder of `target` (made if it is missing)."""
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            descriptor, name = tempfile.mkstemp(
                dir=target.parent, prefix=f".{target.name}.", suffix=".tmp"
            )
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
            raise DriverError("start and limit cannot be negative", retryable=False)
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
            raise DriverError("the pattern is empty", retryable=False)
        self._debug(op="list", path=pattern)
        given = Path(pattern)
        if given.is_absolute():
            base, relative = Path(given.anchor), str(given.relative_to(given.anchor))
        else:
            base, relative = self._root(), pattern
        root = self._root()
        found: builtins.list[str] = []
        try:
            for item in base.glob(relative) if relative not in ("", ".") else ():
                if not item.is_file():
                    continue
                with contextlib.suppress(ValueError):
                    item = item.relative_to(root)
                found.append(item.as_posix())
        except (OSError, ValueError, NotImplementedError) as error:
            raise DriverError(
                f"{pattern}: not a usable pattern: {error}", retryable=False
            ) from None
        return sorted(found)

    def write(self, path: str, data: Any, format: str = "") -> str:
        target, kind = self._resolve(path), self._format(path, format)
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
        target, kind = self._resolve(path), self._format(path, format)
        self._debug(op="writer", path=path, format=kind)
        return LocalRowWriter(self, path, target, kind)

    # The large-source capabilities are written in T3.3 and T3.4.
    def index(self, path: str, out_dir: str, format: str = "", at: str = "item") -> dict[str, Any]:
        raise NotImplementedError

    def slice(self, rows: dict[str, Any], start: int, stop: int) -> Iterable[Any]:
        raise NotImplementedError

    def read_range(self, chunk: dict[str, Any]) -> bytes:
        raise NotImplementedError
