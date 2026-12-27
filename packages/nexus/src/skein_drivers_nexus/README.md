# `skein_drivers_nexus`

The importable code of [`skein-drivers-nexus`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Nexus`, the contract: its capabilities and which arguments are taken |
| [driver.py](driver.py) | `NexusApi`, the driver, its pages and files, and `ScriptedNexus`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract has no I/O.
- The names of the capabilities are those of the official description.
- A file goes through a file, not through memory.
- No message holds the password or the pair in base64.

## Test

Run the tests in [../../tests](../../tests/README.md).
