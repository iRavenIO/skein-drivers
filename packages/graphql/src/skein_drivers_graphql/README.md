# `skein_drivers_graphql`

The importable code of [`skein-drivers-graphql`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `GraphQL`: `query` and `mutate`, and the check of the document |
| [document.py](document.py) | Which operations a document holds; the code is in `skein-drivers-openapi` |
| [driver.py](driver.py) | `GraphQLApi` and its settings |
| `py.typed` | Says that the package ships type hints |

## Rules here

- `query` is `read_only`, so the core may repeat it. No document with a mutation may pass through it: the check runs before the call, in a fake too.
- When a document cannot be read, it is refused, never sent on trust.
- An answer with `errors` is an error, whatever its status is.

## Test

```console
uv run pytest packages/graphql -q
```

See [docs/graphql.md](../../../../docs/graphql.md).
