# Driver `mattermost`

Post and read messages on a Mattermost server.

Package `skein-drivers-mattermost` · interface 1

## Capabilities

### `create_post(channel_id: str, message: str, root_id: str | None = None, file_ids: list[str] | None = None, props: dict[str, typing.Any] | None = None) -> Any`

Post a message to a channel. With `root_id` it is a reply. `file_ids` come from
`upload_file`. Sending it twice posts it twice.

- Flags: neither
- A step that uses it is safe: no

### `get_posts_for_channel(channel_id: str, page: int | None = None, per_page: int | None = None, since: int | None = None, before: str | None = None, after: str | None = None) -> Any`

The posts of a channel: `order` has their ids, the newest first, and `posts` the posts
by id. All pages, or one with `page` (from 0). `since` is a time in milliseconds.

- Flags: read-only
- A step that uses it is safe: yes

### `get_post_thread(post_id: str) -> Any`

A post and its replies, as `order` and `posts`.

- Flags: read-only
- A step that uses it is safe: yes

### `get_channel_by_name(team_id: str, channel_name: str) -> Any`

A channel of a team, for its id. `channel_name` is the name in the address.

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_by_email(email: str) -> Any`

The user with an address.

- Flags: read-only
- A step that uses it is safe: yes

### `upload_file(channel_id: str, file: str | None = None, content: str | None = None, filename: str | None = None) -> Any`

Upload the file at the path `file`, or the text `content` with a `filename`, for a
post in a channel. The answer has `file_infos`; give an id of it to `create_post`.

- Flags: neither
- A step that uses it is safe: no

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Call any address that reads, such as `/api/v4/users/me`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_head(path: str, params: dict[str, typing.Any] | None = None) -> Any`

The status and headers of an address.

- Flags: read-only
- A step that uses it is safe: yes

### `api_put(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send a `PUT`.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_delete(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send a `DELETE`.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send a `POST`.

- Flags: neither
- A step that uses it is safe: no

### `api_patch(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send a `PATCH`.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `MattermostApi`

Calls a Mattermost server.

```toml
[drivers.mattermost]
use = "skein_drivers_mattermost.driver:MattermostApi"
```

Install: `uv add "skein-drivers-mattermost @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/mattermost"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the server, such as https://chat.example.com, without /api/v4. | `base_url` | `SKEIN_DRIVERS__MATTERMOST__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__MATTERMOST__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__MATTERMOST__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__MATTERMOST__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__MATTERMOST__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__MATTERMOST__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__MATTERMOST__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__MATTERMOST__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-mattermost/0.1.0" | no | The name the server sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__MATTERMOST__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__MATTERMOST__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__MATTERMOST__MAX_PAGES` |
| `mentions` | bool | false | no | Whether @all, @channel and @here in a text call people. | `mentions` | `SKEIN_DRIVERS__MATTERMOST__MENTIONS` |

### `ScriptedMattermost`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.mattermost]
use = "skein_drivers_mattermost.driver:ScriptedMattermost"
```

Install: `uv add "skein-drivers-mattermost @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/mattermost"`

No settings.

## Example fake script

```yaml
# Written by hand from the API reference.
answers:
  create_post: {"id": "p1", "channel_id": "c1", "message": "The build passed."}
  get_posts_for_channel: {"order": ["p1"], "posts": {"p1": {"id": "p1", "message": "The build passed.", "user_id": "u1"}}, "next_post_id": "", "prev_post_id": ""}
  get_post_thread: {"order": ["p1", "p2"], "posts": {"p1": {"id": "p1", "message": "The build failed."}, "p2": {"id": "p2", "message": "I look.", "root_id": "p1"}}}
  get_channel_by_name: {"id": "c1", "team_id": "t1", "name": "builds"}
  get_user_by_email: {"id": "u1", "username": "mia", "email": "mia@example.com"}
  upload_file: {"file_infos": [{"id": "f1", "name": "report.txt"}]}
  api_get: {}
  api_download: {path: out, size: 0, sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}
  api_head: {"status": 200, "headers": {}}
  api_put: null
  api_delete: null
  api_post: {}
  api_patch: {}
samples:
  api_download: {path: /x, to: out}
  upload_file: {channel_id: c1, file: null, content: "all good", filename: report.txt}
```
