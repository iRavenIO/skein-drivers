<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add skein-drivers-telegram
```

or `pip install skein-drivers-telegram`.

## Settings

The token comes from the environment: `SKEIN_DRIVERS__TELEGRAM__TOKEN`.

A setting goes in `config/drivers/telegram.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the Bot API | `https://api.telegram.org` |
| `token` | Secret. The token of the bot | none, needed |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-telegram/<version>` |

## What each call does

| Call | What it does |
|---|---|
| `send_message(chat, text, message_thread_id=, reply_parameters=, reply_markup=, link_preview_options=, disable_notification=, protect_content=)` | Send a message of plain text, at most 4096 signs: `sendMessage`. Sending it twice shows it twice. |
| `send_document(chat, file, caption=, message_thread_id=, disable_notification=)` | Send the file at the path `file`: `sendDocument`. The caption is plain text. |
| `edit_message_text(chat, message, text)` | Change the text of a message that the bot sent: `editMessageText`. |
| `get_chat(chat)` | The name, the kind and more of a chat: `getChat`. |
| `get_updates(offset=, limit=)` | The new messages to the bot: `getUpdates`. With an `offset` Telegram forgets the earlier ones, so store what you got before you ask with a new one. |

The raw calls `api_download`, `api_get`, `api_post` reach any other path below `base_url`.

## When it fails

| What you see | What to do |
|---|---|
| `invalid_request` with `migrate_to_chat_id` in `data` | The group has a new id. Use that one |
| `auth` (401 or 403) | The token is wrong or has no right to do this |
| `not_found` (404) | The thing is not there, or the token may not see it |
| `rate_limit` (429) | Wait. The error carries the wait that the service asks for |
| `unavailable` (5xx, or no connection) | Check `base_url` and the service. For a certificate of your own authority, set `ca_file` |
| `timeout` | Raise `timeout` |
| An answer is refused as too large | Raise `max_answer_mb` |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_telegram/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/telegram/src/skein_drivers_telegram/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/telegram/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/telegram/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/telegram -q
```

## Not finished

- It was not tried with a real service.
- It takes no webhooks. It does not download a file.

## Documents

[docs/telegram.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/telegram.md) explains the driver in full. [driver-telegram](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-telegram.md) is the generated page of its capabilities and settings.
