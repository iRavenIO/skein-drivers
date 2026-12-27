<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-search

The `search` driver for Skein finds the passages of a set of documents that best match a text.

```skein
FLOW: Find the passage that answers a question

  GIVEN the documents data/help/*.md
    AS [docs]
  THEN the best passage for "How long does a refund take?" is found in {docs.index}
    AS [found]
```

```text
$ skein run flows/answer.skein
flows/answer.skein  2 lines

ok       line 3  the documents data/help/*.md                              3.8 s
         [search] search
ok       line 5  the best passage for "How long does a refund take?"       4.1 s
                 is found in {docs.index}
         [search] search
         refunds.md: A refund takes 14 days. It goes to the card that paid.

passed   2 lines in 8.1 s
         metrics: driver_calls 2, search_passages_indexed 2, search_queries 1
         see it with: skein show 20261225-070010-8f5b
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.search]
use = "skein_drivers_search.local:LocalSearch"
```

`steps/passages.py` has the two steps:

```python
from pathlib import Path

from skein import File, Result, given, then


@given(
    "the documents {docs:files}",
    drivers={"search": ["build"]},
    outputs={"index": File, "passages": File},
    cache=True,
)
def index_documents(ctx, docs):
    """Index documents. Both files of the index are outputs: the result cache keeps files."""
    folder = Path(ctx.drivers.search.build([str(d.path) for d in docs], str(ctx.workdir)))
    return Result(0, outputs={
        "index": File(folder / "terms.json"),
        "passages": File(folder / "passages.jsonl"),
    })


@then(
    'the best passage for "{question}" is found in {index:file}',
    drivers={"search": ["query"]},
    outputs={"text": "required", "source": "required"},
)
def find_passage(ctx, question, index):
    """Ask the index for one passage."""
    [best] = ctx.drivers.search.query(str(index.path.parent), question, 1)
    ctx.log.info("%s: %s", Path(best.source).name, best.text.strip())
    return Result(0, outputs={"text": best.text, "source": best.source})
```

`data/help/refunds.md` is the first document:

```markdown
A refund takes 14 days. It goes to the card that paid.
```

`data/help/login.md` is the second:

```markdown
Reset your password on the login page. The link works for one hour.
```

## Install

```console
uv add skein-drivers-search
```

It has one implementation, `LocalSearch`: BM25 over words. It is made for documents of up to a few hundred megabytes.

## Settings

Write settings in `config/drivers/search.yaml`, or as variables such as `SKEIN_DRIVERS__SEARCH__PASSAGE_CHARS`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `passage_chars` | 1200 | The largest passage, in characters. |
| `extensions` | `[".md", ".txt"]` | The files that `build` accepts. |
| `encoding` | `utf-8` | The encoding of the documents. |

There is no secret.

## Methods

| Capability | What it does |
|---|---|
| `build(paths, out_dir)` | Splits the documents into passages, indexes them in `out_dir/search/` and returns that path. |
| `query(index, text, k=5, under=None)` | Returns the `k` passages that best match, best first, as `Passage` objects (`source`, `start`, `stop`, `text`, `score`). `under`: only documents in this folder, or in one of these folders. Repeatable. |

## Limits

- It compares words, not meaning: no stop words and no stemming.
- It is made for documents of up to a few hundred megabytes.

## When it fails

| Message | What to do |
|---|---|
| `not a file the index takes` | Add the extension to `extensions`. |
| `not an index made by build` | Give `query` the folder that `build` returned. |
| `is not a readable index` | Build the index again. |
| `k must be at least 1` | Give `k` of 1 or more. |

## What a query gives

`query(index_folder, text, k)` (with `under="data/visa"`: only the documents in that folder) gives `Passage` objects (`source`, `start`, `stop`, `text`, `score`), best first.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_search/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/search/src/skein_drivers_search/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/search/fixtures/README.md) | example answers for a fake of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/search/tests/README.md) | the tests; `tests/project/` is an example project with ten documents and five questions |

It needs the core (`skein`) only.

## Test it

```console
uv run pytest packages/search -q
```

## Not finished

- There is no search with embeddings.

## Documents

[docs/search.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/search.md) explains the driver in full. [driver-search](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-search.md) is the generated page of its capabilities and settings.
