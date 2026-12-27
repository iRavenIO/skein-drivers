# The tests of `skein-drivers-oci`

## Contents

| File | What it is |
|---|---|
| [test_oci.py](test_oci.py) | The contract suite over the fake, the flags, and the driver against a registry on this machine: calls, logging in and errors |
| [test_live.py](test_live.py) | Reads two public images as nobody (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark and changes nothing.

## Test

```console
uv run pytest packages/oci -q
uv run pytest packages/oci -m live -q      # reads Docker Hub and ghcr.io
```
