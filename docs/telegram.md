# The `telegram` driver

Package `skein-drivers-telegram`, import `skein_drivers_telegram`. A bot of [Telegram](https://core.telegram.org/bots/api) sends messages and files, changes a message, reads a chat and reads what was sent to it. Two raw calls reach every other method. Settings and errors that are not named here are those of [openapi.md](openapi.md).

The contract is written by hand, because Telegram has no official OpenAPI description.

## Use it

```toml
# skein.toml
[drivers.telegram]
use = "skein_drivers_telegram:TelegramApi"
```

The token of the bot comes from the environment: `SKEIN_DRIVERS__TELEGRAM__TOKEN`. @BotFather gives it.

For a test, `use = "skein_drivers_telegram:ScriptedTelegram"` answers from `packages/telegram/fixtures/` without a request.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the Bot API, such as that of your own Bot API server | `https://api.telegram.org` |
| `token` | The token of the bot, a secret | none, needed |
| `timeout` | Seconds without an answer | 30 |

## The capabilities

| Capability | Method of Telegram | Flag |
|---|---|---|
| `send_message(chat, text, ...)` | `sendMessage` | none |
| `send_document(chat, file, caption)` | `sendDocument` | none |
| `edit_message_text(chat, message, text)` | `editMessageText` | none |
| `get_chat(chat)` | `getChat` | `read_only` |
| `get_updates(offset, limit)` | `getUpdates` | none |
| `api_get(method, params)` | a method that begins with `get`, but not `getUpdates` | `read_only` |
| `api_post(method, body)` | any method | none |

The raw calls refuse `getManagedBotToken` and `replaceManagedBotToken`: their answer is the token of another bot.

- `chat` is an id, or `@name` of a public chat. On the command line, a value that begins with `@` names a file.
- An answer is the `result` of Telegram.
- A text has 1 to 4096 signs and a caption at most 1024. A file has at most 50 MB. More is refused before it is sent.
- `send_message` sets no `parse_mode`, so a text from outside is plain text.
- `get_updates` has no flag. With an `offset` Telegram forgets the earlier messages, so a second call can lose some. A step stores what it got before it asks with a new `offset`.

## The token is in the path

Every request is `/bot<token>/<method>`. The driver writes `/bot***` in the call record and in each message, and takes the token out of the log lines of the HTTP library too. No request goes to another host than that of `base_url`, also after a redirect.

## Errors

| What Telegram says | Kind |
|---|---|
| 401, 403 | `auth` |
| 404, or 400 with `not found` | `not_found` |
| 429 | `rate_limit`, with the wait from `retry_after` |
| other 4xx | `invalid_request` |
| 5xx | `unavailable` |

`data` has the status, `error_code`, and `migrate_to_chat_id` when a group got a new id.

## Tried live

Nothing was tried with a real bot. The [live test](../packages/telegram/tests/test_live.py) was not run.
