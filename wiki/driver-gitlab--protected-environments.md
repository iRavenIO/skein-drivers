# Driver `gitlab`: Protected environments

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_protected_environments(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all protected environments for a project.

`GET /api/v4/projects/{id}/protected_environments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_protected_environments(id: str | int, body: dict[str, typing.Any]) -> Any`

Protect an environment for a project.

`POST /api/v4/projects/{id}/protected_environments`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_protected_environments_by_name(id: str | int, name: str) -> Any`

Retrieve a protected environment for a project.

`GET /api/v4/projects/{id}/protected_environments/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_protected_environments_by_name(id: str | int, name: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a protected environment for a project.

`PUT /api/v4/projects/{id}/protected_environments/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_protected_environments_by_name(id: str | int, name: str) -> Any`

Unprotect a protected environment for a project.

`DELETE /api/v4/projects/{id}/protected_environments/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_protected_environments(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all protected environments for a group.

`GET /api/v4/groups/{id}/protected_environments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_protected_environments(id: str | int, body: dict[str, typing.Any]) -> Any`

Protect an environment for a group.

`POST /api/v4/groups/{id}/protected_environments`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_protected_environments_by_name(id: str | int, name: str) -> Any`

Retrieve a protected environment for a group.

`GET /api/v4/groups/{id}/protected_environments/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_protected_environments_by_name(id: str | int, name: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a protected environment for a group.

`PUT /api/v4/groups/{id}/protected_environments/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_protected_environments_by_name(id: str | int, name: str) -> Any`

Unprotect a group environment.

`DELETE /api/v4/groups/{id}/protected_environments/{name}`

- Flags: idempotent
- A step that uses it is safe: yes
