# `skein_drivers_linear`

The importable code of [`skein-drivers-linear`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Linear`, the contract: its capabilities, the GraphQL documents and the checks before a call |
| [driver.py](driver.py) | `LinearApi`, the driver, its settings, pages and errors, and `ScriptedLinear`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract has no I/O. Every document in it is checked against the schema in `tests/data`.
- A method that changes something carries no flag, because Linear takes no idempotency key.
- No message holds the key.

## Test

Run the tests in [../../tests](../../tests/README.md).
