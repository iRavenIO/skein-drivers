# Driver `youtrack`

Read and open issues of YouTrack, comment on them, and read articles.

Package `skein-drivers-youtrack` · interface 1

## How to use

```toml
# skein.toml
[drivers.youtrack]
use = "skein_drivers_youtrack:YouTrackApi"
```

`config/drivers/youtrack.yaml` has the settings of the driver:

```yaml
base_url: "https://example.youtrack.cloud"
```

The permanent token comes from the environment: `SKEIN_DRIVERS__YOUTRACK__TOKEN`. Ask for `fields`, or an answer holds only `id` and `$type`. More: [docs/youtrack.md](../docs/youtrack.md).

## About

YouTrack gives only `id` and `$type` of a thing unless `fields` names what else you want,
such as `idReadable,summary`.

## Capabilities

### `get_issues(query: str | None = None, fields: str | None = None, skip: int | None = None, top: int | None = None) -> Any`

The issues that match `query`, written as in the search field of YouTrack. All of
them; with `skip` or `top` one page.

- Flags: read-only
- A step that uses it is safe: yes

### `get_issues_by_id(id: str, fields: str | None = None) -> Any`

One issue. `id` is such as `EX-1`.

- Flags: read-only
- A step that uses it is safe: yes

### `get_issues_comments(id: str, fields: str | None = None, skip: int | None = None, top: int | None = None) -> Any`

The comments of an issue.

- Flags: read-only
- A step that uses it is safe: yes

### `post_issues(body: dict[str, typing.Any], fields: str | None = None) -> Any`

Open an issue: `{"project": {"id": "0-1"}, "summary": "..."}`.

- Flags: neither
- A step that uses it is safe: no

### `post_issues_comments(id: str, body: dict[str, typing.Any], fields: str | None = None) -> Any`

Comment on an issue: `{"text": "..."}`.

- Flags: neither
- A step that uses it is safe: no

### `post_commands(body: dict[str, typing.Any], fields: str | None = None) -> Any`

Run a command, such as `{"query": "State Fixed", "issues": [{"idReadable": "EX-1"}]}`.

- Flags: neither
- A step that uses it is safe: no

### `get_articles(fields: str | None = None, skip: int | None = None, top: int | None = None) -> Any`

The articles of the knowledge base.

- Flags: read-only
- A step that uses it is safe: yes

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Read a path below the address, such as `/api/users/me`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_head(path: str, params: dict[str, typing.Any] | None = None) -> Any`

The status and the headers of a path.

- Flags: read-only
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Create or change something. YouTrack changes with `POST` too.

- Flags: neither
- A step that uses it is safe: no

### `api_delete(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Delete something.

- Flags: idempotent
- A step that uses it is safe: yes

## Implementations

### `ScriptedYouTrack`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.youtrack]
use = "skein_drivers_youtrack.driver:ScriptedYouTrack"
```

Install: `uv add "skein-drivers-youtrack @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/youtrack"`

No settings.

### `YouTrackApi`

Calls YouTrack, in the cloud or on one's own server.

```toml
[drivers.youtrack]
use = "skein_drivers_youtrack.driver:YouTrackApi"
```

Install: `uv add "skein-drivers-youtrack @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/youtrack"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the installation, without /api: https://example.youtrack.cloud, or one that ends in /youtrack. | `base_url` | `SKEIN_DRIVERS__YOUTRACK__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__YOUTRACK__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__YOUTRACK__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__YOUTRACK__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__YOUTRACK__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__YOUTRACK__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__YOUTRACK__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__YOUTRACK__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-youtrack/0.1.0" | no | The name YouTrack sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__YOUTRACK__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__YOUTRACK__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__YOUTRACK__MAX_PAGES` |

## Example fake script

```yaml
# A script for a fake of YouTrack: an empty answer for every capability.
# The recorded answers of `ScriptedYouTrack` are in <capability>.json.
answers:
  get_issues: []
  get_issues_by_id: {}
  get_issues_comments: []
  post_issues: {}
  post_issues_comments: {}
  post_commands: {}
  get_articles: []
  api_get: {}
  api_download: {path: out, size: 0, sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}
  api_head: {status: 200, headers: {}}
  api_post: {}
  api_delete: {}
```
