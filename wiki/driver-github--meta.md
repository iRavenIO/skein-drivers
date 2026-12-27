# Driver `github`: meta

[All groups](driver-github.md)

## Capabilities

### `meta_root() -> Any`

GitHub API Root.

`GET /`

- Flags: read-only
- A step that uses it is safe: yes

### `meta_get() -> Any`

Get GitHub meta information.

`GET /meta`

- Flags: read-only
- A step that uses it is safe: yes

### `meta_get_octocat(s: str | None = None) -> Any`

Get Octocat.

`GET /octocat`

- Flags: read-only
- A step that uses it is safe: yes

### `meta_get_all_versions() -> Any`

Get all API versions.

`GET /versions`

- Flags: read-only
- A step that uses it is safe: yes

### `meta_get_zen() -> Any`

Get the Zen of GitHub.

`GET /zen`

- Flags: read-only
- A step that uses it is safe: yes
