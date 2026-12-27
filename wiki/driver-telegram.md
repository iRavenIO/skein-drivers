# Driver `telegram`

Send messages and files with a bot of Telegram, and read what was sent to it.

Package `skein-drivers-telegram` · interface 1

## How to use

```toml
# skein.toml
[drivers.telegram]
use = "skein_drivers_telegram:TelegramApi"
```

The token comes from the environment: `SKEIN_DRIVERS__TELEGRAM__TOKEN`. The token in the path, pages and errors: [docs/telegram.md](../docs/telegram.md).

## About

`chat` is an id, or `@name` of a public chat. An answer is the `result` of Telegram.

## Capabilities

### `send_message(chat: int | str, text: str, message_thread_id: int | None = None, reply_parameters: dict[str, typing.Any] | None = None, reply_markup: dict[str, typing.Any] | None = None, link_preview_options: dict[str, typing.Any] | None = None, disable_notification: bool | None = None, protect_content: bool | None = None) -> Any`

Send a message of plain text, at most 4096 signs: `sendMessage`. Sending it twice
shows it twice.

- Flags: neither
- A step that uses it is safe: no

### `send_document(chat: int | str, file: str, caption: str | None = None, message_thread_id: int | None = None, disable_notification: bool | None = None) -> Any`

Send the file at the path `file`: `sendDocument`. The caption is plain text.

- Flags: neither
- A step that uses it is safe: no

### `edit_message_text(chat: int | str, message: int, text: str) -> Any`

Change the text of a message that the bot sent: `editMessageText`.

- Flags: neither
- A step that uses it is safe: no

### `get_chat(chat: int | str) -> Any`

The name, the kind and more of a chat: `getChat`.

- Flags: read-only
- A step that uses it is safe: yes

### `get_updates(offset: int | None = None, limit: int | None = None) -> Any`

The new messages to the bot: `getUpdates`. With an `offset` Telegram forgets the
earlier ones, so store what you got before you ask with a new one.

- Flags: neither
- A step that uses it is safe: no

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_get(method: str, params: dict[str, typing.Any] | None = None) -> Any`

Call a method whose name begins with `get`, but not `getUpdates`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_post(method: str, body: dict[str, typing.Any] | None = None) -> Any`

Call any method, such as `sendPoll`.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `ScriptedTelegram`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.telegram]
use = "skein_drivers_telegram.driver:ScriptedTelegram"
```

Install: `uv add "skein-drivers-telegram @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/telegram"`

No settings.

### `TelegramApi`

Calls Telegram.

```toml
[drivers.telegram]
use = "skein_drivers_telegram.driver:TelegramApi"
```

Install: `uv add "skein-drivers-telegram @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/telegram"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | "https://api.telegram.org" | no | The address of the Bot API. | `base_url` | `SKEIN_DRIVERS__TELEGRAM__BASE_URL` |
| `token` | str | required | yes | The token of the bot, from @BotFather. | none: environment only | `SKEIN_DRIVERS__TELEGRAM__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__TELEGRAM__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__TELEGRAM__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__TELEGRAM__CLIENT_KEY` |
| `auth` | str | "path" | no | path: Telegram takes the token as a part of the path. | `auth` | `SKEIN_DRIVERS__TELEGRAM__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__TELEGRAM__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__TELEGRAM__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-telegram/0.1.0" | no | The name Telegram sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__TELEGRAM__USER_AGENT` |

## Example fake script

```yaml
# A script for a fake of Telegram: an answer for every capability, and the parameters that the
# check before a call needs. The recorded answers of `ScriptedTelegram` are in <capability>.json.
samples:
  send_message: {chat: "@news", text: Hello}
  edit_message_text: {chat: "@news", message: 42, text: Hello}
  api_get: {method: getMe}
  api_download: {path: getMe, to: out}
  api_post: {method: setMyName}
answers:
  send_message: {message_id: 42, chat: {id: 1, type: private}}
  send_document: {message_id: 43, chat: {id: 1, type: private}}
  edit_message_text: {message_id: 42, chat: {id: 1, type: private}}
  get_chat: {id: 1, type: private, first_name: Mia}
  get_updates: []
  api_get: {}
  api_download: {path: out, size: 0, sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}
  api_post: true
```
