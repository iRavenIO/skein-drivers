# Driver `gitlab`: Snippets

[All groups](driver-gitlab.md)

## Capabilities

### `get_snippets(created_after: str | None = None, created_before: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all snippets for current user.

`GET /api/v4/snippets`

- Flags: read-only
- A step that uses it is safe: yes

### `post_snippets(body: dict[str, typing.Any]) -> Any`

Create a snippet.

`POST /api/v4/snippets`

- Flags: neither
- A step that uses it is safe: no

### `get_snippets_public(created_after: str | None = None, created_before: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all public snippets.

`GET /api/v4/snippets/public`

- Flags: read-only
- A step that uses it is safe: yes

### `get_snippets_all(created_after: str | None = None, created_before: str | None = None, page: int | None = None, per_page: int | None = None, repository_storage: str | None = None) -> Any`

List all snippets.

`GET /api/v4/snippets/all`

- Flags: read-only
- A step that uses it is safe: yes

### `get_snippets_by_id(id: int) -> Any`

Retrieve a snippet.

`GET /api/v4/snippets/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_snippets_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update snippet.

`PUT /api/v4/snippets/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_snippets_by_id(id: int) -> Any`

Delete snippet.

`DELETE /api/v4/snippets/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_snippets_raw(id: int) -> Any`

Retrieve a raw snippet.

`GET /api/v4/snippets/{id}/raw`

- Flags: read-only
- A step that uses it is safe: yes

### `get_snippets_files_raw(id: str, ref: str, file_path: str) -> Any`

Retrieve snippet file content.

`GET /api/v4/snippets/{id}/files/{ref}/{file_path}/raw`

- Flags: read-only
- A step that uses it is safe: yes

### `get_snippets_user_agent_detail(id: int) -> Any`

Retrieve user agent details for a snippet.

`GET /api/v4/snippets/{id}/user_agent_detail`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_snippets(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all snippets for a project.

`GET /api/v4/projects/{id}/snippets`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_snippets(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a project snippet.

`POST /api/v4/projects/{id}/snippets`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_snippets_by_snippet_id(id: str | int, snippet_id: int) -> Any`

Retrieve a project snippet.

`GET /api/v4/projects/{id}/snippets/{snippet_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_snippets_by_snippet_id(id: str | int, snippet_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a project snippet.

`PUT /api/v4/projects/{id}/snippets/{snippet_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_snippets_by_snippet_id(id: str | int, snippet_id: int) -> Any`

Delete a project snippet.

`DELETE /api/v4/projects/{id}/snippets/{snippet_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_snippets_raw(id: str | int, snippet_id: int) -> Any`

Retrieve a raw project snippet.

`GET /api/v4/projects/{id}/snippets/{snippet_id}/raw`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_snippets_files_raw(id: str | int, snippet_id: int, ref: str, file_path: str) -> Any`

Retrieve snippet repository file content.

`GET /api/v4/projects/{id}/snippets/{snippet_id}/files/{ref}/{file_path}/raw`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_snippets_user_agent_detail(id: str | int, snippet_id: int) -> Any`

Retrieve user agent details for a project snippet.

`GET /api/v4/projects/{id}/snippets/{snippet_id}/user_agent_detail`

- Flags: read-only
- A step that uses it is safe: yes
