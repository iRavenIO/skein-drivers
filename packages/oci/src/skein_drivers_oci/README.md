# `skein_drivers_oci`

The importable code of [`skein-drivers-oci`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Oci`, the contract: its capabilities, and which names and paths are taken |
| [driver.py](driver.py) | `OciApi`, the driver, its settings and the way in, and `ScriptedOci`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract has no I/O.
- The password goes only to the registry, or to a token address that the settings or the known list allow.
- A manifest is written back byte for byte.
- A tag is never removed.

## Test

Run the tests in [../../tests](../../tests/README.md).
