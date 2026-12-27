# `packages/http/tests`

The tests of [`skein-drivers-http`](../README.md).

## Contents

| File | What it is |
|---|---|
| [test_http.py](test_http.py) | The contract suite on the fake, the flags, requests, the token, hosts and redirects |
| [conftest.py](conftest.py) | Lets the tests import the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network: the server listens on 127.0.0.1. `localhost` is its second name, so another host for the driver.
- No real token.

## Test

```console
uv run pytest packages/http -q
```
