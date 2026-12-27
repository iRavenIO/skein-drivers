# Driver `gitlab`: Tags

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_repository_tags(id: str | int, sort: str | None = None, order_by: str | None = None, search: str | None = None, page_token: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all project repository tags.

`GET /api/v4/projects/{id}/repository/tags`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_tags(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a tag.

`POST /api/v4/projects/{id}/repository/tags`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_repository_tags_by_tag_name(id: str | int, tag_name: str) -> Any`

Retrieve a single repository tag.

`GET /api/v4/projects/{id}/repository/tags/{tag_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_repository_tags_by_tag_name(id: str | int, tag_name: str) -> Any`

Delete a tag.

`DELETE /api/v4/projects/{id}/repository/tags/{tag_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_repository_tags_signature(id: str | int, tag_name: str) -> Any`

Retrieve X.509 signature of a tag.

`GET /api/v4/projects/{id}/repository/tags/{tag_name}/signature`

- Flags: read-only
- A step that uses it is safe: yes
