# The tests of `skein-drivers-telegram`

## Contents

| File | What it is |
|---|---|
| [test_telegram.py](test_telegram.py) | The contract suite over the fake, the flags, and the driver against a server on this machine: calls, files, errors and the token in the path |
| [test_live.py](test_live.py) | Read-only calls to the service (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark and changes nothing.

## Test

```console
uv run pytest packages/telegram -q
uv run pytest packages/telegram -m live -q      # with SKEIN_TELEGRAM_TEST_TOKEN also getMe of your bot
```
