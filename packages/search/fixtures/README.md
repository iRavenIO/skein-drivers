# `packages/search/fixtures`

Fake scripts of [`skein-drivers-search`](../README.md). A fake answers from such a YAML file, so a test or a project can run without the real service.

## Contents

| File | What it is |
|---|---|
| [search.yaml](search.yaml) | Answers of `build` and `query` |

## How to use it

From the repository root, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
from skein.testing import fake

from skein_drivers_search import Search

search = fake(Search, from_yaml="packages/search/fixtures/search.yaml")
print(search.query("out/search", "refunds")[0].source)
EOF
```

In a project: `use = "fake:<path to the file>"` with a `contract` in `skein.toml` ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#fakes)).

## Dependencies

- The core's `skein.testing.fake` and `contract_suite` read these files.
- The tests in [../tests](../tests/README.md) and `skein lint` use them.

## Rules here

- `answers:` maps a capability to its answer. `$sequence` gives one answer after another; `$raise` raises a retryable `DriverError`.
- `samples:` gives the contract suite parameters that the contract's checks accept.
- A file is named after its contract class in lower case (`skein lint` rule `L023`).
- No real data and no secrets.

## Test

```console
uv run pytest packages/search -q
uv run skein lint packages/search
```
