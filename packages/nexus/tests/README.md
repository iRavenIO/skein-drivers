# The tests of `skein-drivers-nexus`

## Contents

| File | What it is |
|---|---|
| [test_nexus.py](test_nexus.py) | The contract suite over the fake, the flags, and the driver against a server on this machine: calls, pages, files and errors |
| [test_live.py](test_live.py) | Read-only calls to a server (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark and changes nothing.

## Test

```console
uv run pytest packages/nexus -q
uv run pytest packages/nexus -m live -q      # with the three SKEIN_NEXUS_TEST_ variables
```
