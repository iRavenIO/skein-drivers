# `packages/graphql/tests`

The tests of [`skein-drivers-graphql`](../README.md).

## Contents

| File | What it is |
|---|---|
| [test_graphql.py](test_graphql.py) | The contract suite on the fake, the flags, what a document holds, requests and errors |
| [conftest.py](conftest.py) | Lets the tests import the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network: the server listens on 127.0.0.1.
- No real token.
- A new way to hide a mutation from the check gets a row in the first table of `test_graphql.py`.

## Test

```console
uv run pytest packages/graphql -q
```
