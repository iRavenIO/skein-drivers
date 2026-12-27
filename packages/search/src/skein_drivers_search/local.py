"""`LocalSearch`: BM25 over the passages of local documents (docs/search.md). No dependency
beyond the core."""

from __future__ import annotations

import contextlib
import os
import shutil
import tempfile
import threading
from pathlib import Path
from typing import Any

from skein import Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_search import bm25
from skein_drivers_search.contract import Passage, Search
from skein_drivers_search.passages import split

FOLDER = "search"

_SWAP = threading.Lock()  # while an index is put in place


class LocalSearch(Search):
    """Documents on the disk of the machine the job runs on, indexed with BM25."""

    class Config(Settings):
        passage_chars: int = setting(1200, doc="The largest passage, in characters.")
        extensions: list[str] = setting(
            [".md", ".txt"], doc="The files `build` accepts, by extension."
        )
        encoding: str = setting("utf-8", doc="The encoding of the documents.")

    config: Config  # the core sets it before a capability runs

    def __init__(self) -> None:
        self._loaded: dict[str, tuple[tuple[int, int], bm25.LoadedIndex]] = {}

    # ---- helpers ----------------------------------------------------------------------

    def _resolve(self, path: str) -> Path:
        found = Path(path)
        if found.is_absolute():
            return found
        return self._base() / found

    def _base(self) -> Path:
        return self.project_root if self.project_root is not None else Path.cwd()

    def _settings(self) -> dict[str, Any]:
        config = self.config
        return {
            "passage_chars": config.passage_chars,
            "extensions": sorted(e.lower() for e in config.extensions),
            "encoding": config.encoding,
        }

    def _debug(self, **fields: object) -> None:
        if self.log is not None:
            self.log.debug("search", **fields)

    def _document(self, path: str) -> str:
        """The text of a document, or a `DriverError` that says what is wrong with it."""
        target = self._resolve(path)
        extensions = {e.lower() for e in self.config.extensions}
        if target.suffix.lower() not in extensions:
            raise DriverError(
                f"{path}: not a file the index takes (extensions: {', '.join(sorted(extensions))})",
                kind="invalid_request",
            )
        try:
            # not read_text: it turns CRLF into LF, and the offsets would not fit the file
            return target.read_bytes().decode(self.config.encoding)
        except LookupError:
            text = f"the setting encoding is not one Python knows: {self.config.encoding}"
            raise DriverError(text, kind="invalid_request") from None
        except FileNotFoundError:
            raise DriverError(f"{path}: no such file", kind="invalid_request") from None
        except (IsADirectoryError, NotADirectoryError):
            raise DriverError(f"{path}: not a file", kind="invalid_request") from None
        except UnicodeError as error:
            raise DriverError(
                f"{path}: cannot decode the file as {self.config.encoding}: {error.reason}"
                if isinstance(error, UnicodeDecodeError)
                else f"{path}: cannot decode the file",
                kind="invalid_request",
            ) from None
        except OSError as error:
            raise DriverError(f"{path}: {error.strerror or error}", kind="unavailable") from None

    # ---- the capabilities --------------------------------------------------------------

    def build(self, paths: list[str], out_dir: str) -> str:
        """Index the documents, in the order given, into `out_dir/search/` (made in a
        temporary folder and put in place at the end)."""
        out = self._resolve(out_dir)
        try:
            out.mkdir(parents=True, exist_ok=True)
            work = Path(tempfile.mkdtemp(dir=out, prefix=f".{FOLDER}.", suffix=".tmp"))
        except OSError as error:
            raise DriverError(f"{out_dir}: {error.strerror or error}", kind="unavailable") from None
        writer: bm25.IndexWriter | None = None
        try:
            writer = bm25.IndexWriter(work)
            for path in paths:
                for start, stop, shown in split(self._document(path), self.config.passage_chars):
                    writer.add(path, start, stop, shown)
            writer.finish(self._settings())
            self._put_in_place(work, out / FOLDER)
        except OSError as error:
            raise DriverError(f"{out_dir}: {error.strerror or error}", kind="unavailable") from None
        finally:
            if writer is not None:
                with contextlib.suppress(OSError):
                    writer.abort()
            shutil.rmtree(work, ignore_errors=True)
        count = writer.count
        if self.metrics is not None and count:
            self.metrics.add("search_passages_indexed", count)
        self._debug(op="build", documents=len(paths), passages=count)
        self._loaded.pop(str(out / FOLDER), None)
        return str(Path(out_dir) / FOLDER)

    @staticmethod
    def _put_in_place(work: Path, target: Path) -> None:
        """Replace `target` by `work`: the old index is moved aside first, so there is never
        a half-written index at `target`."""
        old: Path | None = None
        with _SWAP:  # two threads with one target would move each other's index
            if target.exists():
                old = target.with_name(f".{target.name}.old.{os.getpid()}")
                shutil.rmtree(old, ignore_errors=True)  # of a build that stopped, with this pid
                os.replace(target, old)
            os.replace(work, target)
            if old is not None:
                shutil.rmtree(old, ignore_errors=True)

    def query(
        self, index: str, text: str, k: int = 5, under: str | list[str] | None = None
    ) -> list[Passage]:
        if k < 1:
            raise ValueError("k must be at least 1")
        loaded = self._index(index)
        folders = [under] if isinstance(under, str) else under
        inside = None if folders is None else bm25.folder_filter(folders, self._base())
        found = bm25.score(loaded, text, k, inside)
        if self.metrics is not None:
            self.metrics.add("search_queries", 1)
        self._debug(op="query", k=k, results=len(found))
        result = []
        for value, number in found:
            source, start, stop, shown = loaded.passages[number]
            result.append(Passage(source, start, stop, shown, value))
        return result

    def _index(self, path: str) -> bm25.LoadedIndex:
        folder = self._resolve(path)
        if not bm25.is_index(folder):
            raise DriverError(f"{path}: not an index made by build", kind="invalid_request")
        try:
            stat = (folder / bm25.TERMS).stat()
            stamp = (stat.st_mtime_ns, stat.st_size)
            cached = self._loaded.get(str(folder))
            if cached is not None and cached[0] == stamp:
                return cached[1]
            loaded = bm25.load(folder)
        except ValueError as error:
            raise DriverError(str(error), kind="invalid_request") from None
        except OSError as error:
            raise DriverError(f"{path}: {error.strerror or error}", kind="unavailable") from None
        if loaded.settings != self._settings() and self.log is not None:
            self.log.warning(
                "the index was built with other settings",
                index=path,
                built_with=loaded.settings,
                now=self._settings(),
            )
        self._loaded[str(folder)] = (stamp, loaded)
        return loaded
