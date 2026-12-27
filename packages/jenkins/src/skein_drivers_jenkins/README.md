# `skein_drivers_jenkins`

The importable code of [`skein-drivers-jenkins`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Jenkins`, the contract: its capabilities, the path of a job, and which paths only read |
| [driver.py](driver.py) | `JenkinsApi`, the driver and its settings, and `ScriptedJenkins`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract has no I/O.
- `api_get` and `api_head` take only paths that are sure to read. A doubt is a refusal.
- `start`, `stop` and `api_post` carry no flag.
- No message holds the token or the pair in base64.

## Test

Run the tests in [../../tests](../../tests/README.md).
