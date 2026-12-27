# Driver `github`: licenses

[All groups](driver-github.md)

## Capabilities

### `licenses_get_all_commonly_used(featured: bool | None = None, per_page: int | None = None, page: int | None = None) -> Any`

Get all commonly used licenses.

`GET /licenses`

- Flags: read-only
- A step that uses it is safe: yes

### `licenses_get(license: str) -> Any`

Get a license.

`GET /licenses/{license}`

- Flags: read-only
- A step that uses it is safe: yes

### `licenses_get_for_repo(owner: str, repo: str, ref: str | None = None) -> Any`

Get the license for a repository.

`GET /repos/{owner}/{repo}/license`

- Flags: read-only
- A step that uses it is safe: yes
