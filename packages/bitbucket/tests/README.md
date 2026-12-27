# The tests of `skein-drivers-bitbucket`

## Contents

| File | What it is |
|---|---|
| [test_bitbucket.py](test_bitbucket.py) | The contract suite over the fake, and that `generated.py` is what the generator writes |
| [test_flags.py](test_flags.py) | The flag of every operation, against Atlassian's description |
| [test_driver.py](test_driver.py) | What `driver.py` adds, against a server on this machine |
| [test_live.py](test_live.py) | Read-only calls to the service (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark and only reads.

## Test

```console
uv run pytest packages/bitbucket -q
uv run pytest packages/bitbucket -m live -q
```
