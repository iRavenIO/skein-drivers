"""The contract: what the `search` driver can do. No I/O, no dependency."""

from __future__ import annotations

from dataclasses import dataclass

from skein import Driver, capability


@dataclass(frozen=True)
class Passage:
    """A piece of a document that matches a query."""

    source: str  # the document's path, as given to build
    start: int  # character offset of the passage in the document
    stop: int
    text: str
    score: float  # higher is better; comparable only within one query


class Search(Driver):
    """Find the passages of a set of documents that best match a text."""

    @capability(idempotent=True)
    def build(self, paths: list[str], out_dir: str) -> str:
        """Split the documents into passages and index them into out_dir. Returns the index path."""
        raise NotImplementedError

    @capability(read_only=True)
    def query(
        self, index: str, text: str, k: int = 5, under: str | list[str] | None = None
    ) -> list[Passage]:
        """The k passages that best match the text, best first. `under`: only documents in
        this folder, or in one of these folders."""
        raise NotImplementedError
