# `packages/graphql/fixtures`

The answers of a fake of the `graphql` driver, so a test or a project runs without a service.

## Contents

| File | What it is |
|---|---|
| [graphql.yaml](graphql.yaml) | An answer for each capability of `GraphQL` |

## How to use it

In the root of the repository, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
from skein.testing import fake

from skein_drivers_graphql import GraphQL

driver = fake(GraphQL, from_yaml="packages/graphql/fixtures/graphql.yaml")
print(driver.query("{ book(id: 7) { title } }"))
EOF
```

It prints `{'book': {'title': 'Moby-Dick'}}`. In the test of a step, `fake(GraphQL, answers={...})` takes the answers from the test itself.

## Rules here

- `answers:` maps a capability to its answer. `$sequence` gives one answer after another; `$raise` raises a `DriverError`.
- `samples:` gives the contract suite documents that the contract accepts.
- `skein lint` needs an answer for each capability (`L023`, `L024`).
- No real data and no secrets.
