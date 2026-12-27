# Driver `gitlab`: Remote mirrors

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_remote_mirrors(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all remote mirrors for a project.

`GET /api/v4/projects/{id}/remote_mirrors`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_remote_mirrors(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a push mirror.

`POST /api/v4/projects/{id}/remote_mirrors`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_remote_mirrors_by_mirror_id(id: str | int, mirror_id: str) -> Any`

Retrieve a remote mirror for a project.

`GET /api/v4/projects/{id}/remote_mirrors/{mirror_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_remote_mirrors_by_mirror_id(id: str | int, mirror_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a remote mirror in a project.

`PUT /api/v4/projects/{id}/remote_mirrors/{mirror_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_remote_mirrors_by_mirror_id(id: str | int, mirror_id: str) -> Any`

Delete a remote mirror from a project.

`DELETE /api/v4/projects/{id}/remote_mirrors/{mirror_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_remote_mirrors_sync(id: str | int, mirror_id: str) -> Any`

Force push mirror update.

`POST /api/v4/projects/{id}/remote_mirrors/{mirror_id}/sync`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_remote_mirrors_public_key(id: str | int, mirror_id: str) -> Any`

Retrieve a public key for a remote mirror.

`GET /api/v4/projects/{id}/remote_mirrors/{mirror_id}/public_key`

- Flags: read-only
- A step that uses it is safe: yes
