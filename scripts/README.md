# `scripts`

Tools for people who work on this repository. They are not part of any package.

## Contents

| File | What it is |
|---|---|
| [new.py](new.py) | Makes a new driver package in `packages/<name>/` from [templates/driver](../templates/driver/README.md), or with `--generated <description>` from [templates/generated](../templates/generated/README.md) |
| [readme.py](readme.py) | Runs the flow at the top of a README and writes its output into the page |
| [versions.py](versions.py) | Fails when a package changed since the last tag and has no new version. `make check` runs it |
| [recall.py](recall.py) | Measures how many of the real nearest neighbours `SqliteVectors` finds |
| [facts.py](facts.py) | Cuts an OpenAPI description to the facts a driver is made from ([why](../docs/foreign-files.md)) |

## How to use it

```console
uv run python scripts/new.py driver slack
uv run python scripts/new.py driver bookshop --generated templates/generated/vendor/openapi.yaml
uv run python scripts/readme.py . packages/files
make recall
```

The first command creates `packages/slack/`, and the second `packages/bookshop/` from an OpenAPI description ([docs/openapi.md](../docs/openapi.md)). Run them only when you want the package. The third runs the flows of two READMEs, each in an empty folder, and changes a page only when its output is another one. The id of a run and the time of a line are always others, so they do not count. The fourth runs `recall.py` with 2,000 random vectors and 100 questions. It needs a Python whose `sqlite3` can load extensions.

To see the usage text of `new.py` without creating anything:

```console
uv run python scripts/new.py
```

It prints the text and ends with status 2.

## Dependencies

- `new.py` uses the standard library and copies a folder of `templates/`. With `--generated` it runs the generator of `skein-drivers-openapi`, and `ruff`.
- `readme.py` uses the standard library and starts the command `skein`.
- `recall.py` imports `skein_drivers_vectors` and the core's `skein.testing`.
- [Makefile](../Makefile) (`make recall`), [CONTRIBUTING.md](../CONTRIBUTING.md), [tests/test_new_driver.py](../tests/test_new_driver.py) and [tests/test_readmes.py](../tests/test_readmes.py) use them.

## Rules here

- A driver name is lower case: letters, digits and underscores.
- `new.py` never overwrites a package: it stops if `packages/<name>` exists.
- No script uses the network or reads a secret.

## Test

```console
uv run pytest tests/test_new_driver.py tests/test_new_generated_driver.py tests/test_readmes.py -q
```

They cover `new.py` and `readme.py`. No test runs `recall.py`.
