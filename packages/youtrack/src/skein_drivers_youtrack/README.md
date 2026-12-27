# `skein_drivers_youtrack`

The importable code of [`skein-drivers-youtrack`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `YouTrack`, the contract: seven capabilities and the raw calls. Written by hand |
| [driver.py](driver.py) | `YouTrackApi`, the driver, and `ScriptedYouTrack`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract has no I/O. An argument has the name it has in YouTrack's reference.
- What this service does in its own way goes in `driver.py`: `paging`, `headers`, `idempotency_header`, or a capability written by hand.

## Test

Run the tests in [../../tests](../../tests/README.md).
