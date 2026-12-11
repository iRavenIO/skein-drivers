"""Splitting a document into passages (docs/search.md · Passages). Works on a string: no files.

1. Paragraphs are separated by blank lines, and a Markdown heading (`#` to `######`) starts a
   new paragraph and becomes the current heading.
2. Paragraphs are packed in order into passages of at most `passage_chars` characters. A
   paragraph longer than that is cut at the last sentence end before the limit, or at the
   limit when there is none.
3. A passage that does not start with the current heading gets it on a line of its own in
   front, so that it keeps its context.
4. `start` and `stop` are character offsets in the document of the passage's own text, which
   is `text[start:stop]` (without the added heading). `\\r\\n`, `\\n` and `\\r` each end a line
   and are kept as they are in the offsets and in the text.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

_LINE = re.compile(r"[^\r\n]*(?:\r\n|\n|\r)|[^\r\n]+")
_HEADING = re.compile(r"#{1,6}[ \t]+\S")
_SENTENCE_END = re.compile(r"[.!?](?=[ \t])|(?=\r?\n)|(?=\r)")


@dataclass
class _Piece:
    start: int
    stop: int
    heading: str  # the heading line in force at `start` ("" before the first one)


def _paragraphs(text: str) -> list[_Piece]:
    pieces: list[_Piece] = []
    current: _Piece | None = None
    heading = ""
    for found in _LINE.finditer(text):
        content = found.group().rstrip("\r\n")
        if not content.strip():
            current = None
            continue
        first = found.start() + len(content) - len(content.lstrip())
        last = found.start() + len(content.rstrip())
        if _HEADING.match(content.lstrip()):
            heading = content.strip()
            current = _Piece(first, last, heading)
            pieces.append(current)
        elif current is None:
            current = _Piece(first, last, heading)
            pieces.append(current)
        else:
            current.stop = last
    return pieces


def _cut(text: str, piece: _Piece, limit: int) -> list[_Piece]:
    """A paragraph of at most `limit` characters as it is; a longer one in several pieces."""
    pieces: list[_Piece] = []
    start = piece.start
    while piece.stop - start > limit:
        window = text[start : start + limit + 1]
        ends = [m.end() for m in _SENTENCE_END.finditer(window) if 0 < m.end() <= limit]
        cut = start + (ends[-1] if ends else limit)
        stop = start + len(text[start:cut].rstrip())
        if stop <= start:  # the text before the cut is only white space
            stop = cut
        pieces.append(_Piece(start, stop, piece.heading))
        start = cut + (len(text[cut : piece.stop]) - len(text[cut : piece.stop].lstrip()))
        if start >= piece.stop:
            return pieces
    pieces.append(_Piece(start, piece.stop, piece.heading))
    return pieces


def split(text: str, passage_chars: int) -> list[tuple[int, int, str]]:
    """The passages of `text` as `(start, stop, passage)`: `text[start:stop]` is the passage
    without the heading that may be added in front of it. `passage_chars` must be at least 1."""
    if passage_chars < 1:
        raise ValueError("passage_chars must be at least 1")
    pieces = [
        part for paragraph in _paragraphs(text) for part in _cut(text, paragraph, passage_chars)
    ]
    passages: list[tuple[int, int, str]] = []
    k = 0
    while k < len(pieces):
        first, last = pieces[k], pieces[k]
        k += 1
        while k < len(pieces) and pieces[k].stop - first.start <= passage_chars:
            last = pieces[k]
            k += 1
        own = text[first.start : last.stop]
        shown = (
            own
            if not first.heading or own.startswith(first.heading)
            else (f"{first.heading}\n{own}")
        )
        passages.append((first.start, last.stop, shown))
    return passages
