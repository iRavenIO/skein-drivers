# Driver `gitlab`: Project alias

[All groups](driver-gitlab.md)

## Capabilities

### `get_project_aliases(page: int | None = None, per_page: int | None = None) -> Any`

List all project aliases.

`GET /api/v4/project_aliases`

- Flags: read-only
- A step that uses it is safe: yes

### `post_project_aliases(body: dict[str, typing.Any]) -> Any`

Create a project alias.

`POST /api/v4/project_aliases`

- Flags: neither
- A step that uses it is safe: no

### `get_project_aliases_by_name(name: str) -> Any`

Retrieve a project alias.

`GET /api/v4/project_aliases/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_project_aliases_by_name(name: str) -> Any`

Delete a project alias.

`DELETE /api/v4/project_aliases/{name}`

- Flags: idempotent
- A step that uses it is safe: yes
