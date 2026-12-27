# Driver `gitlab`: Protected branches

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_protected_branches(id: str, page: int | None = None, per_page: int | None = None, search: str | None = None) -> Any`

List all protected branches.

`GET /api/v4/groups/{id}/protected_branches`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_protected_branches(id: str, body: dict[str, typing.Any]) -> Any`

Protect a repository branch.

`POST /api/v4/groups/{id}/protected_branches`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_protected_branches_by_name(id: str, name: str) -> Any`

Retrieve a protected branch.

`GET /api/v4/groups/{id}/protected_branches/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_groups_protected_branches_by_name(id: str, name: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a protected branch.

`PATCH /api/v4/groups/{id}/protected_branches/{name}`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_protected_branches_by_name(id: str, name: str) -> Any`

Unprotect repository branches.

`DELETE /api/v4/groups/{id}/protected_branches/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_protected_branches(id: str | int, page: int | None = None, per_page: int | None = None, search: str | None = None) -> Any`

List all protected branches.

`GET /api/v4/projects/{id}/protected_branches`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_protected_branches(id: str | int, body: dict[str, typing.Any]) -> Any`

Protect repository branches.

`POST /api/v4/projects/{id}/protected_branches`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_protected_branches_by_name(id: str | int, name: str) -> Any`

Retrieve a protected branch or wildcard protected branch.

`GET /api/v4/projects/{id}/protected_branches/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_projects_protected_branches_by_name(id: str | int, name: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a protected branch.

`PATCH /api/v4/projects/{id}/protected_branches/{name}`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_protected_branches_by_name(id: str | int, name: str) -> Any`

Unprotect repository branches.

`DELETE /api/v4/projects/{id}/protected_branches/{name}`

- Flags: idempotent
- A step that uses it is safe: yes
