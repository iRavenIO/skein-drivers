# Driver `slack`

Send messages and files to Slack, and read channels.

Package `skein-drivers-slack` · interface 1

## How to use

```toml
# skein.toml
[drivers.slack]
use = "skein_drivers_slack:SlackApi"
```

The token of the app comes from the environment: `SKEIN_DRIVERS__SLACK__TOKEN`. The scopes it needs, text from outside, uploads, pages and errors: [docs/slack.md](../docs/slack.md).

## About

An argument has the name it has in Slack's reference, and an answer is the one Slack gives.

## Capabilities

### `chat_post_message(channel: str, text: str | None = None, blocks: list[dict[str, typing.Any]] | None = None, thread_ts: str | None = None, reply_broadcast: bool | None = None, markdown_text: str | None = None, attachments: list[dict[str, typing.Any]] | None = None, metadata: dict[str, typing.Any] | None = None, mrkdwn: bool | None = None, unfurl_links: bool | None = None, unfurl_media: bool | None = None, username: str | None = None, icon_emoji: str | None = None, icon_url: str | None = None) -> Any`

Post a message: `chat.postMessage`. `channel` is an id. With `thread_ts` it is a reply.
The `ts` of the answer names the message. Sending it twice posts it twice.

- Flags: neither
- A step that uses it is safe: no

### `chat_update(channel: str, ts: str, text: str | None = None, blocks: list[dict[str, typing.Any]] | None = None, markdown_text: str | None = None, attachments: list[dict[str, typing.Any]] | None = None, metadata: dict[str, typing.Any] | None = None, reply_broadcast: bool | None = None) -> Any`

Change a message that the same app posted: `chat.update`.

- Flags: neither
- A step that uses it is safe: no

### `files_upload(file: str | None = None, content: str | None = None, filename: str | None = None, title: str | None = None, channel: str | None = None, thread_ts: str | None = None, initial_comment: str | None = None, snippet_type: str | None = None, alt_txt: str | None = None) -> Any`

Upload one file, and show it in a channel when there is one. It is the path `file`, or
the text `content` with a `filename`. It makes the three requests that Slack asks for and
gives the answer of the last one, `files.completeUploadExternal`.

- Flags: neither
- A step that uses it is safe: no

### `conversations_history(channel: str, oldest: str | None = None, latest: str | None = None, inclusive: bool | None = None, include_all_metadata: bool | None = None, limit: int | None = None, cursor: str | None = None) -> Any`

The messages of a channel, the newest first: `conversations.history`. All of them, or
with `limit` at most so many.

- Flags: read-only
- A step that uses it is safe: yes

### `conversations_replies(channel: str, ts: str, oldest: str | None = None, latest: str | None = None, inclusive: bool | None = None, include_all_metadata: bool | None = None, limit: int | None = None, cursor: str | None = None) -> Any`

The messages of a thread, the first one included: `conversations.replies`. All of
them, or with `limit` at most so many.

- Flags: read-only
- A step that uses it is safe: yes

### `conversations_list(types: str | list[str] | None = None, exclude_archived: bool | None = None, team_id: str | None = None, limit: int | None = None, cursor: str | None = None) -> Any`

The channels: `conversations.list`. All of them, or with `limit` at most so many.
`types` are `public_channel` (as usual), `private_channel`, `mpim` and `im`.

- Flags: read-only
- A step that uses it is safe: yes

### `users_lookup_by_email(email: str) -> Any`

The user with an address: `users.lookupByEmail`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Call any method that only reads, such as `/pins.list`. Another one is refused.

- Flags: read-only
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Call any method, such as `/reactions.add`. `params` and `body` are sent as one form.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `ScriptedSlack`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.slack]
use = "skein_drivers_slack.driver:ScriptedSlack"
```

Install: `uv add "skein-drivers-slack @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/slack"`

No settings.

### `SlackApi`

Calls Slack.

```toml
[drivers.slack]
use = "skein_drivers_slack.driver:SlackApi"
```

Install: `uv add "skein-drivers-slack @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/slack"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | "https://slack.com/api" | no | The address of the Web API. | `base_url` | `SKEIN_DRIVERS__SLACK__BASE_URL` |
| `token` | str | required | yes | The token of the app: xoxb-... for a bot. | none: environment only | `SKEIN_DRIVERS__SLACK__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__SLACK__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__SLACK__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__SLACK__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__SLACK__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__SLACK__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__SLACK__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-slack/0.1.1" | no | The name Slack sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__SLACK__USER_AGENT` |
| `page_size` | int | 200 | no | Entries of one page of a list. 0: as Slack likes. | `page_size` | `SKEIN_DRIVERS__SLACK__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__SLACK__MAX_PAGES` |

## Example fake script

```yaml
# A script for a fake of Slack: an answer for every capability, and the parameters that the
# check before a call needs. The recorded answers of `ScriptedSlack` are in <capability>.json.
samples:
  files_upload: {file: null, channel: C123ABC456}
  api_get: {path: /pins.list}
  api_download: {path: /pins.list, to: out}
  api_post: {path: /pins.add}
answers:
  chat_post_message: {ok: true, channel: C123ABC456, ts: "1503435956.000247"}
  chat_update: {ok: true, channel: C123ABC456, ts: "1503435956.000247"}
  files_upload: {ok: true, files: [{id: F123ABC456, title: notes.txt}]}
  conversations_history: {ok: true, messages: [], has_more: false}
  conversations_replies: {ok: true, messages: [], has_more: false}
  conversations_list: {ok: true, channels: []}
  users_lookup_by_email: {ok: true, user: {id: U123ABC456, name: mia}}
  api_get: {ok: true}
  api_download: {path: out, size: 0, sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}
  api_post: {ok: true}
```
