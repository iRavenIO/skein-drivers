# The `search` driver

Package `skein-drivers-search`, import `skein_drivers_search`. Finds the passages of a set of documents that best match a text. It is what a step that grounds a model's answer in documents uses (`retrieve` in skein-steps).

## The contract

```python
# skein_drivers_search/contract.py
from dataclasses import dataclass

from skein import Driver, capability


@dataclass(frozen=True)
class Passage:
    source: str   # the document's path, as given to build
    start: int    # character offset of the passage in the document
    stop: int
    text: str
    score: float  # higher is better; comparable only within one query


class Search(Driver):
    """Find the passages of a set of documents that best match a text."""

    @capability(idempotent=True)
    def build(self, paths: list[str], out_dir: str) -> str:
        """Split the documents into passages and index them into out_dir. Returns the index path."""

    @capability(read_only=True)
    def query(
        self, index: str, text: str, k: int = 5, under: str | list[str] | None = None
    ) -> list[Passage]:
        """The k passages that best match the text, best first. `under`: only documents in
        this folder, or in one of these folders."""
```

`build` is idempotent: the same documents and settings give the same index. `query` changes nothing. A step that uses only `search` is **safe**.

The implementation is `skein_drivers_search.local:LocalSearch`. Entry point: `search = "skein_drivers_search.contract:Search"` in the group `skein.drivers`.

## `LocalSearch`

No dependency beyond the core. BM25 over words, built for corpora of up to a few hundred megabytes of text, which is what a support site or a policy folder is.

### Passages

1. A document is read as text (`encoding` setting). Only files with an extension in `extensions` are indexed; `build` given another file raises `DriverError(retryable=False)` naming it.
2. It is split into paragraphs at blank lines. A Markdown heading (`#` to `######`) starts a new paragraph and is remembered as the current heading.
3. Paragraphs are packed in order into passages of at most `passage_chars` characters. A paragraph longer than that is cut at the last sentence end (`. `, `! `, `? `, a newline) before the limit, or at the limit when there is none.
4. Each passage starts with the current heading on its own line, when there is one and the passage does not already start with it, so a passage keeps its context.
5. `start` and `stop` are the character offsets of the passage's own text in the document (without the added heading).

### Index

`build` writes into `out_dir/search/`:

| File | Content |
|---|---|
| `passages.jsonl` | one passage per line: `source`, `start`, `stop`, `text` |
| `terms.json` | the document frequency of every term, the number of passages, the mean passage length, the settings used |

and returns the path of that folder. A step that passes the index on as a `File` output through the core's result cache must return **both** files: the cache keeps files, not folders, and a hit brings the files back side by side. Words are found with the regular expression `\w+` on the lower-case text; nothing else is removed (no stop words, no stemming), so the result does not depend on a language.

### Query

BM25 with `k1 = 1.5` and `b = 0.75` over the terms of `text`. The passages are loaded once per `LocalSearch` object and index path and kept in memory. Passages with a score of 0 are not returned. Ties are broken by `source`, then `start`, so the order is always the same.

`under` limits a query to a folder, or to a list of folders. A relative path, of the folder or of a document, starts at the project root, so it makes no difference whether `build` was given `data/visa/a.md` or its absolute path: `data/visa` matches `data/visa/a.md` and not `data/visa2/a.md`. A leading `./` and a trailing `/` make no difference, and the path of one document matches that document. The scores stay those of the whole index, so the passages keep the order they have without `under`. No passage under the folder is an empty list, not an error.

### Settings

`config/drivers/<binding>.yaml`:

| Setting | Default | Meaning |
|---|---|---|
| `passage_chars` | `1200` | the largest passage, in characters |
| `extensions` | `[".md", ".txt"]` | the files `build` accepts |
| `encoding` | `"utf-8"` | of the documents |
| `call_retries` | `3` | the core's own setting: how often one call is tried; `1` turns it off |
| `call_retry_max_wait_s` | `60` | the core's own setting: the longest wait between two tries |

A call that fails with a rate limit, a timeout or an unavailable service is tried again by the core ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call)). **The worst case is call retries × step retries**: 3 × 3 = 9 tries with the defaults.

The settings in use are written in `terms.json`; `query` on an index built with other settings works and logs a warning naming them.

### Errors

| Situation | Kind | `retryable` |
|---|---|---|
| a missing document, a folder, an extension not in `extensions` | `invalid_request` | no |
| a document that cannot be decoded | `invalid_request`, naming it | no |
| `query` on a folder that is not an index | `invalid_request` | no |
| any other `OSError` | `unavailable` | yes |
| `k < 1` | none: a `ValueError` (a bug in the caller) | |

### Log and metrics

- `self.log.debug` per call: `op`, the number of documents and passages for `build`; `k` and the number of results for `query`. The text of a query and of the documents is never logged.
- Metrics: `search_passages_indexed`, `search_queries`.

### Details of the implementation

- Paragraphs are packed in order, also across a heading; the heading added in front is the one in force where the passage starts. `passage_chars` limits the passage's own text, not the added heading line.
- A heading is a line that is one to six `#`, a space or tab, and text. A cut inside a long paragraph is at the last `.`, `!` or `?` followed by a space or tab, or at the last line break; at the limit when there is none, which can fall inside a word.
- The stored and returned `text` of a passage is the passage with its added heading; `start` and `stop` give the own text in the document.
- Every distinct word of a query counts once. IDF is `ln(1 + (N - df + 0.5) / (df + 0.5))`.
- Relative paths are relative to the project root. `build` returns the index path in the form of `out_dir`. It writes into a temporary folder and moves it to `out_dir/search`, so there is never a half-written index there.
- The same list of documents gives byte for byte the same index. Memory grows with the number of distinct terms, not with the size of the documents.

## Later

An implementation with embeddings needs a model to compute them. A driver never calls another driver, so it will be its own class with its own provider client (`EmbeddingSearch`), on the same contract. It is not part of version 0.1.0.

## Fakes

`fixtures/search.yaml` answers `build` with an index path and `query` with a list of passages, as dicts with the fields of `Passage`.
