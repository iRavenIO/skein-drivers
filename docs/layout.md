# Repository layout, packaging and checks

One repository, one package per driver. Each package is installed and versioned on its own; they share tooling.

```text
skein-drivers/
├── pyproject.toml              # uv workspace root, not a package: members, dev tools, ruff, mypy, pytest
├── uv.lock
├── Makefile                    # make check
├── .github/workflows/ci.yml
├── docs/                       # one file per driver, and this one
├── tasks/
└── packages/
    ├── files/
    │   ├── pyproject.toml      # skein-drivers-files: skein>=0.2,<0.3, PyYAML, ijson>=3.3
    │   ├── README.md
    │   ├── src/skein_drivers_files/
    │   │   ├── __init__.py     # Files, LocalFiles, RowWriter, batched, __version__
    │   │   ├── contract.py
    │   │   ├── formats.py      # format detection, readers and writers per format
    │   │   └── local.py        # LocalFiles(Files)
    │   ├── fixtures/files.yaml
    │   └── tests/
    └── model/
        ├── pyproject.toml      # skein-drivers-model: skein>=0.2,<0.3; extras openai = ["openai>=1.40"], anthropic = ["anthropic>=0.40"]
        ├── README.md
        ├── src/skein_drivers_model/
        │   ├── __init__.py     # Model, Completion, __version__ (never imports a provider SDK)
        │   ├── contract.py
        │   ├── schema.py       # check_schema, strict, validate
        │   ├── errors.py       # status code -> DriverError, shared by providers
        │   ├── openai.py       # OpenAIModel(Model)
        │   └── anthropic.py    # AnthropicModel(Model)
        ├── fixtures/model.yaml
        └── tests/
```

## The core as a dependency

During development the core is the sibling folder:

```toml
# pyproject.toml (workspace root)
[tool.uv.sources]
skein = { path = "../Skein", editable = true }
```

Each package states `skein>=0.2,<0.3`. When the core is published, the path source is removed and nothing else changes.

CI checks out both repositories side by side (`actions/checkout` with `repository: iRavenIO/Skein`, `path: Skein`, and this repository at `path: skein-drivers`, then runs in `skein-drivers`). While the core repository is private this needs a repository secret `SKEIN_REPO_TOKEN` with read access; the workflow passes it as `token`. If the secret is missing, CI fails with a message saying so.

## Rules

- Python 3.11 or newer, typed, `mypy --strict` on `packages/*/src`, not strict on tests.
- A package imports `skein` and its own dependencies only. **A driver package never imports another driver package**, and a driver never calls another driver.
- A provider SDK is imported only inside its module (`openai.py`, `anthropic.py`), so the contract works without it.
- Tests never use the network. HTTP is mocked with `httpx.MockTransport` passed to the SDK client. Tests that talk to a real provider are marked `live`, are deselected by default (`-m "not live"` in `pytest` options) and run only when the key's variable is set.
- Every implementation passes the core's `contract_suite` for its contract, and so does a fake of it.
- Lock against public PyPI only: `UV_INDEX_URL=https://pypi.org/simple uv lock`.

## `make check`

```console
uv run ruff check .
uv run ruff format --check .
uv run mypy packages/files/src packages/model/src
uv run mypy packages/*/tests
uv run pytest -q
```
