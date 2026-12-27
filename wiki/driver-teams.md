# Driver `teams`

Post to Microsoft Teams and read its channels.

Package `skein-drivers-teams` · interface 1

## Capabilities

### `post_webhook(card: str | dict[str, typing.Any]) -> Any`

Post to the channel of the webhook: a plain text, or an Adaptive Card. `accepted`
means that Teams took the request, not that the message is there.

- Flags: neither
- A step that uses it is safe: no

### `post_message(team: str, channel: str, text: str) -> Any`

Post a plain text to a channel, with the token of a person.

- Flags: neither
- A step that uses it is safe: no

### `reply(team: str, channel: str, message: str, text: str) -> Any`

Answer a message in its thread, with the token of a person.

- Flags: neither
- A step that uses it is safe: no

### `messages(team: str, channel: str, limit: int = 50) -> Any`

The messages that start a thread, `limit` at most: `messages` and `truncated`. It gives
no replies. The order is that of the last change of the thread, a reply included, not of
the day of the message.

- Flags: read-only
- A step that uses it is safe: yes

### `channels(team: str) -> Any`

The channels of a team: `channels` and `truncated`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Read anything of Microsoft Graph, one page, such as `/me/joinedTeams`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Any `POST` of Microsoft Graph.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `ScriptedTeams`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.teams]
use = "skein_drivers_teams.driver:ScriptedTeams"
```

Install: `uv add "skein-drivers-teams @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/teams"`

No settings.

### `TeamsApi`

Calls Microsoft Teams.

```toml
[drivers.teams]
use = "skein_drivers_teams.driver:TeamsApi"
```

Install: `uv add "skein-drivers-teams @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/teams"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | "https://graph.microsoft.com/v1.0" | no | The address of Microsoft Graph. | `base_url` | `SKEIN_DRIVERS__TEAMS__BASE_URL` |
| `token` | str \| None | null | yes | A token of a person for Graph. | none: environment only | `SKEIN_DRIVERS__TEAMS__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__TEAMS__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__TEAMS__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__TEAMS__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__TEAMS__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__TEAMS__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__TEAMS__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-teams/0.1.0" | no | The name Teams sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__TEAMS__USER_AGENT` |
| `webhook_url` | str \| None | null | yes | The whole address of a webhook of the Workflows app. | none: environment only | `SKEIN_DRIVERS__TEAMS__WEBHOOK_URL` |
| `tenant` | str \| None | null | no | The tenant of the app, with client_secret. | `tenant` | `SKEIN_DRIVERS__TEAMS__TENANT` |
| `client_id` | str \| None | null | no | The id of the app, with client_secret. | `client_id` | `SKEIN_DRIVERS__TEAMS__CLIENT_ID` |
| `client_secret` | str \| None | null | yes | The secret of the app. | none: environment only | `SKEIN_DRIVERS__TEAMS__CLIENT_SECRET` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__TEAMS__MAX_PAGES` |

## Example fake script

```yaml
# A script for a fake of Teams: an answer for every capability, and the parameters that the
# check before a call needs. The recorded answers of `ScriptedTeams` are in <capability>.json.
samples:
  post_webhook: {"card": "hello"}
  post_message: {"team": "t", "channel": "c", "text": "hello"}
  reply: {"team": "t", "channel": "c", "message": "1", "text": "hello"}
  messages: {"team": "t", "channel": "c"}
  channels: {"team": "t"}
  api_get: {"path": "/me"}
  api_download: {"path": "/me", to: out}
  api_post: {"path": "/me/sendMail"}
answers:
  post_webhook: {"accepted": true, "status": 202}
  post_message: {"id": "1735000000000"}
  reply: {"id": "1735000000001"}
  messages: {"messages": [{"id": "1735000000000", "body": {"contentType": "text", "content": "hello"}}], "truncated": false}
  channels: {"channels": [{"id": "19:abc@thread.tacv2", "displayName": "General"}], "truncated": false}
  api_get: {}
  api_download: {path: out, size: 0, sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}
  api_post: null
```
