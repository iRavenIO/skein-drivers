# `skein_drivers_mattermost`

The importable code of [`skein-drivers-mattermost`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Mattermost`, the contract: six addresses of the API and the raw calls |
| [driver.py](driver.py) | `MattermostApi`, the driver, the pages of posts, the upload of a file, and `ScriptedMattermost`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract is written by hand and has no I/O. An argument has the name it has in the API.
- A method that changes something carries no flag.

## Test

Run the tests in [../../tests](../../tests/README.md).
