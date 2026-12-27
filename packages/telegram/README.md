<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-telegram

The `telegram` driver for Skein sends messages and files with a bot of Telegram, and reads what the bot got.

```skein
FLOW: Tell a chat that the report is ready

  THEN the message The report is ready. is sent to the chat {input.chat}
    AS [message]
```

```text
$ skein run flows/report.skein --input chat=-1001234567890 --driver telegram=skein_drivers_telegram:ScriptedTelegram
flows/report.skein  1 line

ok       line 3  the message The report is ready. is sent to the           0.5 s
                 chat {input.chat}
         the message has the number 42

passed   1 line in 0.5 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055406-2236
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.telegram]
use = "skein_drivers_telegram:TelegramApi"
```

`steps/messages.py` has the step. The core never repeats this call, because sending twice shows the message twice:

```python
from skein import Result, then


@then(
    "the message {text} is sent to the chat {chat}",
    drivers={"telegram": ["send_message"]},
    outputs={"message": int},
)
def send(ctx, text, chat):
    """Send one message of plain text."""
    sent = ctx.drivers.telegram.send_message(chat, text)
    ctx.log.info("the message has the number %s", sent["message_id"])
    return Result(0, outputs={"message": sent["message_id"]})
```

The command names `ScriptedTelegram`, a fake that comes with the package. It has recorded answers and sends nothing. To send for real, leave out `--driver` and set the token of your bot ([Settings](#settings)). The driver also sends a file, changes a message, reads a chat and the new messages, and calls any other method.

## Install

```console
uv add "skein-drivers-telegram @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/telegram"
```

## Settings

The token comes from the environment: `SKEIN_DRIVERS__TELEGRAM__TOKEN`. The other settings have a default: [the table](../../docs/telegram.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_telegram/](src/skein_drivers_telegram/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/telegram -q
```

## Not finished

- It was not tried with a real bot, so nothing was sent to a real chat.
- It takes no webhooks. It does not download a file.

## Documents

[docs/telegram.md](../../docs/telegram.md) explains the driver in full. [driver-telegram](../../wiki/driver-telegram.md) is the generated page of its capabilities and settings.
