# `skein_drivers_telegram`

The importable code of [`skein-drivers-telegram`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Telegram`, the contract: its capabilities and the checks before a call |
| [driver.py](driver.py) | `TelegramApi`, the driver, its settings, errors and the token in the path, and `ScriptedTelegram`, its fake |
| `py.typed` | Says that the package ships type hints |

## Rules here

- The contract has no I/O.
- Only `get_chat` and `api_get` are `read_only`. `api_get` calls only a `get` method, never `getUpdates`.
- No message, call record or log holds the token, which is part of every path.

## Test

Run the tests in [../../tests](../../tests/README.md).
