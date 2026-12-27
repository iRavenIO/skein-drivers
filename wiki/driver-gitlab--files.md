# Driver `gitlab`: Files

[All groups](driver-gitlab.md)

## Capabilities

### `head_projects_repository_files_blame(id: str, file_path: str, body: dict[str, typing.Any]) -> Any`

Retrieve file blame metadata.

`HEAD /api/v4/projects/{id}/repository/files/{file_path}/blame`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_files_blame(id: str, file_path: str, ref: str, range_start: int, range_end: int, range: dict[str, typing.Any] | None = None) -> Any`

Retrieve file blame history from a repository.

`GET /api/v4/projects/{id}/repository/files/{file_path}/blame`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_files_raw(id: str, file_path: str, ref: str | None = None, lfs: bool | None = None) -> Any`

Retrieve a raw file from a repository.

`GET /api/v4/projects/{id}/repository/files/{file_path}/raw`

- Flags: read-only
- A step that uses it is safe: yes

### `head_projects_repository_files_by_file_path(id: str, file_path: str, body: dict[str, typing.Any]) -> Any`

Retrieve file metadata.

`HEAD /api/v4/projects/{id}/repository/files/{file_path}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_files_by_file_path(id: str, file_path: str, ref: str) -> Any`

Retrieve a file from a repository.

`GET /api/v4/projects/{id}/repository/files/{file_path}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_files_by_file_path(id: str, file_path: str, body: dict[str, typing.Any]) -> Any`

Create a file in a repository.

`POST /api/v4/projects/{id}/repository/files/{file_path}`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_repository_files_by_file_path(id: str, file_path: str, body: dict[str, typing.Any]) -> Any`

Update a file in a repository.

`PUT /api/v4/projects/{id}/repository/files/{file_path}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_repository_files_by_file_path(id: str, file_path: str, branch: str, commit_message: str, start_branch: str | None = None, author_email: str | None = None, author_name: str | None = None, last_commit_id: str | None = None) -> Any`

Delete a file in a repository.

`DELETE /api/v4/projects/{id}/repository/files/{file_path}`

- Flags: idempotent
- A step that uses it is safe: yes
