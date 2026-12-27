# `skein_drivers_github`

The importable code of [`skein-drivers-github`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [generated.py](generated.py) | `GitHub`, the contract: one capability for each operation, and the raw calls. Written by the generator |
| [driver.py](driver.py) | `GitHubApi`, the driver, its settings, and `ScriptedGitHub`, its fake |
| [app.py](app.py) | How a GitHub App shows who it is: the signed token, and the token of the installation |
| [triggers.py](triggers.py) | `GitHubActions`, the trigger writer `github-actions`: workflows from the `START` lines of a project |
| `py.typed` | Says that the package ships type hints |

## Rules here

- Never change `generated.py` by hand: a test compares it with what the generator writes.
- What this service does in its own way goes in `driver.py`: `paging`, `headers`, `idempotency_header`, or a capability written by hand.

## Test

Run the tests in [../../tests](../../tests/README.md).
