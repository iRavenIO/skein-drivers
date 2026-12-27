# `skein_drivers_slack`

The importable code of [`skein-drivers-slack`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Slack`, the contract: seven methods of Slack, the raw calls, and the checks before a call |
| [driver.py](driver.py) | `SlackApi`, the driver, its settings, the pages and the upload of a file, and `ScriptedSlack`, its fake |
| [errors.py](errors.py) | The kind of an error, from the code that Slack gives |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract is written by hand and has no I/O. An argument has the name it has in Slack's reference.
- A method that changes something carries no flag, because Slack takes no idempotency key.
- `api_get` calls only a method whose name says that it reads. Slack takes `GET` for every method, and the core may repeat this call.
- No message holds the token or the address for an upload.

## Test

Run the tests in [../../tests](../../tests/README.md).
