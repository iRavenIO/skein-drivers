# The tests of `skein-drivers-linear`

## Contents

| File | What it is |
|---|---|
| [test_linear.py](test_linear.py) | The contract suite over the fake, the flags, every document against Linear's schema, and the driver against a server on this machine: calls, pages and errors |
| [test_live.py](test_live.py) | Read-only calls to the service (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |
| [data/](data/README.md) | Linear's schema, with its address and SHA-256 |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark and changes nothing.

## Test

```console
uv run pytest packages/linear -q
uv run pytest packages/linear -m live -q      # with SKEIN_LINEAR_TEST_TOKEN also a workspace of yours
```
