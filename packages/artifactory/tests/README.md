# The tests of `skein-drivers-artifactory`

## Contents

| File | What it is |
|---|---|
| [test_artifactory.py](test_artifactory.py) | The contract suite over the fake, the flags, and the driver against a server on this machine: calls, files and errors |
| [test_live.py](test_live.py) | Read-only calls to a server (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark and changes nothing.

## Test

```console
uv run pytest packages/artifactory -q
uv run pytest packages/artifactory -m live -q      # with SKEIN_ARTIFACTORY_TEST_URL and SKEIN_ARTIFACTORY_TEST_TOKEN
```
