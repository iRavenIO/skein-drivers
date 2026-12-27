# `skein_drivers_search`

The `search` driver: the passages of a set of documents that best match a text. This folder is the importable code of the package [`skein-drivers-search`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [__init__.py](__init__.py) | Exports `Search` and `Passage` |
| [contract.py](contract.py) | `Search` with `build` and `query`, and `Passage` |
| [local.py](local.py) | `LocalSearch` and its settings |
| [passages.py](passages.py) | Splits a document into passages |
| [bm25.py](bm25.py) | The index files and the BM25 score |
| `py.typed` | Says that the package ships type hints |

## How to use it

Bind `use = "skein_drivers_search.local:LocalSearch"` in `skein.toml`. Direct use:

From the repository root, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
import tempfile
from pathlib import Path

from skein.testing import driver_for_test

from skein_drivers_search.local import LocalSearch

with tempfile.TemporaryDirectory() as folder:
    Path(folder, "refunds.md").write_text("Refunds are paid within 14 days.")
    search = driver_for_test(LocalSearch, root=Path(folder), settings={})
    index = search.build(["refunds.md"], "index")
    print(search.query(index, "refunds")[0].source)
EOF
```

## Dependencies

- The core (`skein`) only.
- No other package imports this one.

## Rules here

- Settings: `passage_chars`, `extensions`, `encoding`. There are no secrets.
- A wrong or missing document is a `DriverError` of kind `invalid_request`.
- `build` is idempotent and `query` read-only. The core retries a failed call ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call)).
- Details: [docs/search.md](../../../../docs/search.md).

## Test

```console
uv run pytest packages/search -q
```
