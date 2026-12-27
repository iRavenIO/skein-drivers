"""The index files of `LocalSearch` and the BM25 score (docs/search.md · Index, Query).

`passages.jsonl` holds one passage per line; `terms.json` the document frequency of every
term, the number of passages, the mean passage length and the settings used. Words are the
matches of `\\w+` in the lower-case text: no stop words, no stemming, so nothing depends on a
language.
"""

from __future__ import annotations

import json
import math
import posixpath
import re
from collections import Counter
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, TextIO

K1 = 1.5
B = 0.75
PASSAGES = "passages.jsonl"
TERMS = "terms.json"
_WORD = re.compile(r"\w+")


def tokens(text: str) -> list[str]:
    return _WORD.findall(text.lower())


class IndexWriter:
    """Writes `passages.jsonl` as passages are added and `terms.json` at the end. Memory grows
    with the number of distinct terms, not with the size of the documents."""

    def __init__(self, folder: Path) -> None:
        folder.mkdir(parents=True, exist_ok=True)
        self.folder = folder
        self._stream: TextIO = (folder / PASSAGES).open("w", encoding="utf-8", newline="\n")
        self._frequency: Counter[str] = Counter()
        self.count = 0
        self._length = 0

    def add(self, source: str, start: int, stop: int, text: str) -> None:
        words = tokens(text)
        self._frequency.update(set(words))
        self._length += len(words)
        self.count += 1
        record = {"source": source, "start": start, "stop": stop, "text": text}
        self._stream.write(json.dumps(record, ensure_ascii=False) + "\n")

    def finish(self, settings: dict[str, Any]) -> None:
        self._stream.close()
        terms = {
            "passages": self.count,
            "mean_length": self._length / self.count if self.count else 0.0,
            "settings": settings,
            "df": dict(sorted(self._frequency.items())),
        }
        text = json.dumps(terms, ensure_ascii=False, sort_keys=True, indent=None)
        (self.folder / TERMS).write_text(text + "\n", encoding="utf-8", newline="\n")

    def abort(self) -> None:
        self._stream.close()


@dataclass
class LoadedIndex:
    """An index in memory: the passages, and for each term the passages that have it."""

    settings: dict[str, Any]
    document_frequency: dict[str, int]
    mean_length: float
    passages: list[tuple[str, int, int, str]] = field(default_factory=list)
    lengths: list[int] = field(default_factory=list)
    postings: dict[str, list[tuple[int, int]]] = field(default_factory=dict)


def is_index(folder: Path) -> bool:
    return (folder / PASSAGES).is_file() and (folder / TERMS).is_file()


def load(folder: Path) -> LoadedIndex:
    """Read an index. Raises `ValueError` when its files are not what `IndexWriter` writes."""
    try:
        terms = json.loads((folder / TERMS).read_text(encoding="utf-8"))
        loaded = LoadedIndex(
            settings=dict(terms["settings"]),
            document_frequency={str(k): int(v) for k, v in terms["df"].items()},
            mean_length=float(terms["mean_length"]),
        )
        count = int(terms["passages"])
        with (folder / PASSAGES).open(encoding="utf-8") as stream:
            for number, line in enumerate(stream):
                record = json.loads(line)
                text = str(record["text"])
                words = Counter(tokens(text))
                loaded.passages.append(
                    (str(record["source"]), int(record["start"]), int(record["stop"]), text)
                )
                loaded.lengths.append(sum(words.values()))
                for word, times in words.items():
                    loaded.postings.setdefault(word, []).append((number, times))
    except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as error:
        raise ValueError(f"{folder} is not a readable index: {error}") from None
    if len(loaded.passages) != count:
        raise ValueError(
            f"{folder} is not a readable index: {PASSAGES} has a wrong number of lines"
        )
    return loaded


def idf(passages: int, frequency: int) -> float:
    return math.log(1.0 + (passages - frequency + 0.5) / (frequency + 0.5))


def folder_filter(folders: Iterable[str], base: Path) -> Callable[[str], bool]:
    """Whether a source is one of `folders` or is in one of them. A relative path, of a folder
    or of a source, starts at `base`; both are compared as POSIX paths."""

    def whole(path: str) -> str:
        return posixpath.normpath(posixpath.join(base.absolute().as_posix(), path))

    wanted = [whole(folder) for folder in folders]

    def inside(source: str) -> bool:
        path = whole(source)
        return any(path == folder or path.startswith(folder.rstrip("/") + "/") for folder in wanted)

    return inside


def score(
    index: LoadedIndex, text: str, k: int, inside: Callable[[str], bool] | None = None
) -> list[tuple[float, int]]:
    """The `k` best `(score, passage number)` for the words of `text`, best first; a passage
    that has none of the words is not returned. Ties are broken by source, then start.
    `inside` keeps only some sources; the statistics stay those of the whole index."""
    kept: dict[str, bool] = {}  # the answer of `inside`, once per source
    total = len(index.passages)
    scores: dict[int, float] = {}
    mean = index.mean_length or 1.0
    for word in dict.fromkeys(tokens(text)):  # each word once, in order
        postings = index.postings.get(word)
        if not postings:
            continue
        weight = idf(total, index.document_frequency.get(word, len(postings)))
        for number, times in postings:
            if inside is not None:
                source = index.passages[number][0]
                if source not in kept:
                    kept[source] = inside(source)
                if not kept[source]:
                    continue
            norm = 1.0 - B + B * index.lengths[number] / mean
            scores[number] = scores.get(number, 0.0) + weight * times * (K1 + 1) / (
                times + K1 * norm
            )
    ranked = sorted(
        (item for item in scores.items() if item[1] > 0),
        key=lambda item: (-item[1], index.passages[item[0]][0], index.passages[item[0]][1]),
    )
    return [(value, number) for number, value in ranked[:k]]
