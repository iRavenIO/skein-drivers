# `skein_drivers_teams`

The importable code of [`skein-drivers-teams`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Teams`, the contract: its capabilities and which arguments are taken |
| [driver.py](driver.py) | `TeamsApi`, the driver, the webhook and the pages, and `ScriptedTeams`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract has no I/O.
- The address of the webhook is in no message, record or log.
- A text goes as plain text, so nothing in it is read as HTML or Markdown.
- Posting has no flag.

## Test

Run the tests in [../../tests](../../tests/README.md).
