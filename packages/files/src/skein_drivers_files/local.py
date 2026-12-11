"""`LocalFiles`: the implementation of the `files` contract."""

from __future__ import annotations

import builtins
from collections.abc import Iterable
from typing import Any

from skein import Settings, setting

from skein_drivers_files.contract import Files, RowWriter


class LocalFiles(Files):
    """Files on the disk of the machine the job runs on."""

    class Config(Settings):
        root: str = setting(
            ".", doc="The folder relative paths start from, relative to the project root."
        )
        encoding: str = setting("utf-8", doc="The encoding of every text format.")

    config: Config  # the core sets it before a capability runs

    # The capabilities are written in T2.3.
    def read(self, path: str, format: str = "") -> Any:
        raise NotImplementedError

    def rows(
        self, path: str, format: str = "", at: str = "item", start: int = 0, limit: int = 0
    ) -> Iterable[Any]:
        raise NotImplementedError

    def exists(self, path: str) -> bool:
        raise NotImplementedError

    def list(self, pattern: str) -> builtins.list[str]:
        raise NotImplementedError

    def write(self, path: str, data: Any, format: str = "") -> str:
        raise NotImplementedError

    def writer(self, path: str, format: str = "") -> RowWriter:
        raise NotImplementedError
