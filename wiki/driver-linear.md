# Driver `linear`

Read, open and change the issues of Linear, and comment on them.

Package `skein-drivers-linear` · interface 1

## How to use

```toml
# skein.toml
[drivers.linear]
use = "skein_drivers_linear:LinearApi"
```

The key comes from the environment: `SKEIN_DRIVERS__LINEAR__TOKEN`. Auth, pages and errors: [docs/linear.md](../docs/linear.md).

## About

An issue has the fields it has in Linear's schema.

## Capabilities

### `issue(id: str) -> Any`

One issue, by its id or its identifier such as ENG-123.

- Flags: read-only
- A step that uses it is safe: yes

### `issues(filter: dict[str, typing.Any] | None = None, limit: int | None = None) -> Any`

The issues that match Linear's `IssueFilter`, such as
`{"team": {"key": {"eq": "ENG"}}}`. All of them, or with `limit` at most so many.

- Flags: read-only
- A step that uses it is safe: yes

### `create_issue(team: str, title: str, description: str | None = None, state: str | None = None, assignee: str | None = None, priority: int | None = None, labels: list[str] | None = None, project: str | None = None) -> Any`

Open an issue. `team` is the key of the team, such as ENG, or its id. `state`,
`assignee`, `labels` and `project` are ids. Doing it twice opens two.

- Flags: neither
- A step that uses it is safe: no

### `update_issue(id: str, changes: dict[str, typing.Any]) -> Any`

Change an issue. `changes` are the fields of Linear's `IssueUpdateInput`, such as
`{"stateId": "..."}`.

- Flags: neither
- A step that uses it is safe: no

### `create_comment(issue: str, body: str) -> Any`

Post a comment, in Markdown, on an issue. Doing it twice posts two.

- Flags: neither
- A step that uses it is safe: no

### `graphql_read(query: str, variables: dict[str, typing.Any] | None = None) -> Any`

A GraphQL document that only reads. One with a mutation is refused.

- Flags: read-only
- A step that uses it is safe: yes

### `graphql(query: str, variables: dict[str, typing.Any] | None = None) -> Any`

Any GraphQL document.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `LinearApi`

Calls Linear.

```toml
[drivers.linear]
use = "skein_drivers_linear.driver:LinearApi"
```

Install: `uv add "skein-drivers-linear @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/linear"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | "https://api.linear.app" | no | The address of the API. | `base_url` | `SKEIN_DRIVERS__LINEAR__BASE_URL` |
| `token` | str | required | yes | A personal API key, or an OAuth token with auth bearer. | none: environment only | `SKEIN_DRIVERS__LINEAR__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__LINEAR__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__LINEAR__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__LINEAR__CLIENT_KEY` |
| `auth` | str | "header:Authorization" | no | header:Authorization for a key, or bearer. | `auth` | `SKEIN_DRIVERS__LINEAR__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__LINEAR__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__LINEAR__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-linear/0.1.0" | no | The name Linear sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__LINEAR__USER_AGENT` |
| `page_size` | int | 50 | no | Issues of one page. 0: as Linear likes. | `page_size` | `SKEIN_DRIVERS__LINEAR__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__LINEAR__MAX_PAGES` |

### `ScriptedLinear`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.linear]
use = "skein_drivers_linear.driver:ScriptedLinear"
```

Install: `uv add "skein-drivers-linear @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/linear"`

No settings.

## Example fake script

```yaml
# A script for a fake of Linear: an answer for every capability, and the parameters that the
# check before a call needs. The recorded answers of `ScriptedLinear` are in <capability>.json.
samples:
  graphql_read: {query: "{ viewer { id } }"}
  graphql: {query: "{ viewer { id } }"}
answers:
  issue: {id: i1, identifier: ENG-123, title: Login fails}
  issues: []
  create_issue: {id: i2, identifier: ENG-124, title: New}
  update_issue: {id: i1, identifier: ENG-123, title: Login fails}
  create_comment: {id: c1, body: Hello}
  graphql_read: {viewer: {id: u1}}
  graphql: {viewer: {id: u1}}
```
