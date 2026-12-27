# `skein_drivers_gitlab`

The importable code of [`skein-drivers-gitlab`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [generated.py](generated.py) | `GitLab`, the contract: one capability for each operation, and the raw calls. Written by the generator |
| [driver.py](driver.py) | `GitLabApi`, the driver, its settings, the lists with keyset pages, and `ScriptedGitLab`, its fake |
| [triggers.py](triggers.py) | `GitLabCI`, the trigger writer `gitlab-ci`: jobs of GitLab CI from the `START` lines of a project |
| `py.typed` | Says that the package ships type hints |

## Rules here

- Never change `generated.py` by hand: a test compares it with what the generator writes.
- What this service does in its own way goes in `driver.py`: `paging`, `headers`, `idempotency_header`, or a capability written by hand.

## Test

Run the tests in [../../tests](../../tests/README.md).
