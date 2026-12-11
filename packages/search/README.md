# skein-drivers-search

The `search` driver for Skein: the passages of a set of documents that best match a text. Implementation: `LocalSearch` (BM25 over words, no dependency beyond the core, for corpora of up to a few hundred megabytes).

## Install

```console
pip install skein-drivers-search
```

## Bind it

```toml
# skein.toml
[drivers.search]
use = "skein_drivers_search.local:LocalSearch"
```

```yaml
# config/drivers/search.yaml
passage_chars: 1200            # the largest passage, in characters
extensions: [".md", ".txt"]    # the files build accepts
encoding: utf-8
```

There is no secret. A setting can also come from the environment, for example `SKEIN_DRIVERS__SEARCH__PASSAGE_CHARS=800`.

## Use it in a step

```python
from pathlib import Path
from skein import File, Result, given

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
```

`query(index_folder, text, k)` then gives `Passage` objects (`source`, `start`, `stop`, `text`, `score`), best first. An example project with ten documents and five questions is in `tests/project/`.

Specification: [docs/search.md](../../docs/search.md). Wiki: [driver-search](../../wiki/driver-search.md)
