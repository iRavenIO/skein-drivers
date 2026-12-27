# Driver `gitlab`: Protected tags

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_protected_tags(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all protected tags.

`GET /api/v4/projects/{id}/protected_tags`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_protected_tags(id: str | int, body: dict[str, typing.Any]) -> Any`

Protect a repository tag.

`POST /api/v4/projects/{id}/protected_tags`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_protected_tags_by_name(id: str | int, name: str) -> Any`

Retrieve a protected tag or wildcard protected tag.

`GET /api/v4/projects/{id}/protected_tags/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_protected_tags_by_name(id: str | int, name: str) -> Any`

Unprotect repository tags.

`DELETE /api/v4/projects/{id}/protected_tags/{name}`

- Flags: idempotent
- A step that uses it is safe: yes
