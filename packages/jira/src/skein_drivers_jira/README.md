# `skein_drivers_jira`

The importable code of [`skein-drivers-jira`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [generated.py](generated.py) | `Jira`, the contract: one capability for each operation, and the raw calls. Written by the generator |
| [driver.py](driver.py) | `JiraApi`, the driver, its settings, how each list gives its pages, and `ScriptedJira`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- Never change `generated.py` by hand: a test compares it with what the generator writes.
- What Jira does in its own way goes in `driver.py`.
- No message holds the token, also not in base64 together with the email.

## Test

Run the tests in [../../tests](../../tests/README.md).
