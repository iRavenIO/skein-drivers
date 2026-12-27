# `skein_drivers_sonarqube`

The importable code of [`skein-drivers-sonarqube`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `SonarQube`, the contract: seven addresses of the Web API and the raw calls |
| [driver.py](driver.py) | `SonarQubeApi`, the driver, its pages, and `ScriptedSonarQube`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract is written by hand and has no I/O. An argument has the name it has in the Web API.
- A method that changes something carries no flag.

## Test

Run the tests in [../../tests](../../tests/README.md).
