# skein-drivers

Driver packages for [Skein](https://github.com/iRavenIO/Skein). A driver is how a step reaches the outside world: a contract (what it can do) and implementations (how).

| Package | Contract | Implementations | Docs |
|---|---|---|---|
| `skein-drivers-files` | `Files`: read, stream, write and list CSV, TSV, JSON, JSONL, YAML and text | `LocalFiles` | [docs/files.md](docs/files.md) |
| `skein-drivers-model` | `Model`: text and structured answers from a chat model | `OpenAIModel`, `AnthropicModel` | [docs/model.md](docs/model.md) |
| `skein-drivers-search` | `Search`: the passages of a set of documents that best match a text | `LocalSearch` (BM25) | [docs/search.md](docs/search.md) |

Status: version 0.1.0, built for the core's version 0.2.1 (see [CHANGELOG.md](CHANGELOG.md)).

**Drivers do the data work.** Every read and write of data happens in a driver, called by a step, inside a job that runs on a worker, wherever that worker is. The Skein engine only sends jobs and decides what runs next; it never opens a data file ([core docs/20](https://github.com/iRavenIO/Skein/blob/main/docs/20-language-0.2.1.md#the-engine-writes-no-data)).

- One page per driver: [wiki/](wiki/Home.md).
- Adding a driver: [CONTRIBUTING.md](CONTRIBUTING.md). Every package is checked against the core's interface 0 by `skein lint` in CI.

## Using a driver

```toml
# skein.toml
[drivers.files]
use = "skein_drivers_files:LocalFiles"

[drivers.model]
use = "skein_drivers_model.openai:OpenAIModel"

[drivers.search]
use = "skein_drivers_search.local:LocalSearch"
```

```yaml
# config/drivers/model.yaml
model: <the model name>
```

```console
export SKEIN_DRIVERS__MODEL__API_KEY=...     # secrets come only from the environment
skein config model                           # where each setting came from
```

How settings and the run log work: [Skein docs/17](https://github.com/iRavenIO/Skein/blob/main/docs/17-settings-and-services.md).

## Install and check

```console
uv add "skein-drivers-files @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/files" \
       "skein-drivers-search @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/search" \
       "skein-drivers-model[openai] @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/model"
```

In a clone of this repository (the core comes from GitHub, pinned by `uv.lock`):

```console
uv sync --all-extras
make check                       # ruff, mypy, tests without network, skein lint, wiki up to date
uv run pytest -m live -q         # real APIs; needs the keys (see docs/model.md); never run by CI
uv run pytest packages/files/tests/test_index.py -m slow -s    # indexes 2.4 GB; about 3 minutes
```

## Documents

[docs/files.md](docs/files.md), [docs/model.md](docs/model.md), [docs/search.md](docs/search.md), [docs/layout.md](docs/layout.md), [docs/DECISIONS.md](docs/DECISIONS.md), [CONTRIBUTING.md](CONTRIBUTING.md) and the generated [wiki](wiki/Home.md).

## License

Apache 2.0
