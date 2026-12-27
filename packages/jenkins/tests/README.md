# The tests of `skein-drivers-jenkins`

## Contents

| File | What it is |
|---|---|
| [test_jenkins.py](test_jenkins.py) | The contract suite over the fake, the flags, and the driver against a server on this machine: calls, paths and errors |
| [test_live.py](test_live.py) | Read-only calls to the service (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark and changes nothing.

## Test

```console
uv run pytest packages/jenkins -q
uv run pytest packages/jenkins -m live -q      # with the three SKEIN_JENKINS_TEST_ variables also a server of yours
```
