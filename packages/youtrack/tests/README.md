# The tests of `skein-drivers-youtrack`

## Contents

| File | What it is |
|---|---|
| [test_youtrack.py](test_youtrack.py) | The contract suite over the fake |
| [test_flags.py](test_flags.py) | The table of every capability and its flag |
| [test_driver.py](test_driver.py) | What `driver.py` adds, against a server on this machine |
| [test_live.py](test_live.py) | Read-only calls to the service (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark and only reads.

## Test

```console
uv run pytest packages/youtrack -q
uv run pytest packages/youtrack -m live -q
```
