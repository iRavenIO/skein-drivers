"""The contract: what the `files` driver can do. No I/O, no provider SDK."""

from __future__ import annotations

import builtins
from collections.abc import Iterable
from dataclasses import dataclass
from types import TracebackType
from typing import Any

from skein import Driver, capability


@dataclass
class RowWriter:
    """Adds items to a file one at a time; the file is replaced when the block ends.

    Used as a context manager. `count` is the number of items written. An implementation
    subclasses it; this class only fixes the shape. It is a dataclass so that a fake script
    can answer `writer` with `{count: 0}`."""

    count: int = 0

    def write(self, item: Any) -> None:
        """Add one item."""
        raise NotImplementedError

    def write_many(self, items: Iterable[Any]) -> None:
        """Add several items."""
        for item in items:
            self.write(item)

    def close(self) -> None:
        """Replace the target file with what was written."""
        raise NotImplementedError

    def abort(self) -> None:
        """Remove what was written; the target file is unchanged."""
        raise NotImplementedError

    def __enter__(self) -> RowWriter:
        return self

    def __exit__(
        self,
        kind: type[BaseException] | None,
        error: BaseException | None,
        trace: TracebackType | None,
    ) -> None:
        if error is None:
            self.close()
        else:
            self.abort()


class Files(Driver):
    """Read, stream, write and list files."""

    @capability(read_only=True)
    def read(self, path: str, format: str = "") -> Any:
        """The whole file, parsed."""
        raise NotImplementedError

    @capability(read_only=True)
    def rows(
        self, path: str, format: str = "", at: str = "item", start: int = 0, limit: int = 0
    ) -> Iterable[Any]:
        """The items of a file, one at a time, without loading the file."""
        raise NotImplementedError

    @capability(read_only=True)
    def exists(self, path: str) -> bool:
        """Whether a file is there."""
        raise NotImplementedError

    @capability(read_only=True)
    def list(self, pattern: str) -> builtins.list[str]:
        """The files matching a glob, sorted."""
        raise NotImplementedError

    @capability(idempotent=True)
    def write(self, path: str, data: Any, format: str = "") -> str:
        """Write the whole file atomically. Returns the path."""
        raise NotImplementedError

    @capability(idempotent=True)
    def writer(self, path: str, format: str = "") -> RowWriter:
        """A writer that adds items one at a time and replaces the file when closed."""
        raise NotImplementedError

    @capability(idempotent=True)
    def index(self, path: str, out_dir: str, format: str = "", at: str = "item") -> dict[str, Any]:
        """Read a list file once; write its snapshot and offsets into out_dir.

        Returns the fields of the core's `Rows`."""
        raise NotImplementedError

    @capability(read_only=True)
    def slice(self, rows: dict[str, Any], start: int, stop: int) -> Iterable[Any]:
        """Rows start to stop - 1 of an indexed file, parsed, without reading the ones before."""
        raise NotImplementedError

    @capability(read_only=True)
    def read_range(self, chunk: dict[str, Any]) -> bytes:
        """Bytes start to stop - 1 of a file."""
        raise NotImplementedError


def batched(items: Iterable[Any], size: int) -> Iterable[tuple[Any, ...]]:
    """Tuples of `size` items; the last may be shorter. Like `itertools.batched` (3.12)."""
    if size < 1:
        raise ValueError("size must be at least 1")
    batch: builtins.list[Any] = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield tuple(batch)
            batch = []
    if batch:
        yield tuple(batch)
