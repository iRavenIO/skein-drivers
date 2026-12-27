# The tests of `skein-drivers-argo-workflows`

## Contents

| File | What it is |
|---|---|
| [conftest.py](conftest.py) | Takes the test server of `skein-drivers-openapi` |
| [test_argo_workflows.py](test_argo_workflows.py) | The contract suite over the fake, and that `generated.py` is what the generator writes |
| [test_driver.py](test_driver.py) | What the driver adds, against a server on this machine |
| [test_flags.py](test_flags.py) | The table of every capability and its flag |
| [test_live.py](test_live.py) | Read-only calls to the real service |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark.
