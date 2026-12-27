# `skein_drivers_artifactory`

The importable code of [`skein-drivers-artifactory`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Artifactory`, the contract: its capabilities, and which paths, queries and properties are taken |
| [driver.py](driver.py) | `ArtifactoryApi`, the driver, its files and requests, and `ScriptedArtifactory`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract has no I/O.
- A path holds no `;`, `?` or `..`.
- A file goes through a file, not through memory.
- No message holds the token.

## Test

Run the tests in [../../tests](../../tests/README.md).
