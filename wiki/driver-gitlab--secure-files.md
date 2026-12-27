# Driver `gitlab`: Secure files

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_secure_files(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all secure files for a project.

`GET /api/v4/projects/{id}/secure_files`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_secure_files(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a secure file.

`POST /api/v4/projects/{id}/secure_files`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_secure_files_by_secure_file_id(id: str | int, secure_file_id: int) -> Any`

Retrieve details of a secure file.

`GET /api/v4/projects/{id}/secure_files/{secure_file_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_secure_files_by_secure_file_id(id: str | int, secure_file_id: int) -> Any`

Delete a secure file.

`DELETE /api/v4/projects/{id}/secure_files/{secure_file_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_secure_files_download(id: str | int, secure_file_id: int) -> Any`

Download a secure file.

`GET /api/v4/projects/{id}/secure_files/{secure_file_id}/download`

- Flags: read-only
- A step that uses it is safe: yes
