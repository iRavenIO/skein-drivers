# Driver `gitlab`: Access requests

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_access_requests(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all access requests for a group.

`GET /api/v4/groups/{id}/access_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_access_requests(id: str) -> Any`

Request access to a group.

`POST /api/v4/groups/{id}/access_requests`

- Flags: neither
- A step that uses it is safe: no

### `put_groups_access_requests_approve(id: str, user_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Approve an access request.

`PUT /api/v4/groups/{id}/access_requests/{user_id}/approve`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_access_requests_by_user_id(id: str, user_id: int) -> Any`

Deny an access request.

`DELETE /api/v4/groups/{id}/access_requests/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_access_requests(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all access requests for a project.

`GET /api/v4/projects/{id}/access_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_access_requests(id: str) -> Any`

Request access to a project.

`POST /api/v4/projects/{id}/access_requests`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_access_requests_approve(id: str, user_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Approve an access request.

`PUT /api/v4/projects/{id}/access_requests/{user_id}/approve`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_access_requests_by_user_id(id: str, user_id: int) -> Any`

Deny an access request.

`DELETE /api/v4/projects/{id}/access_requests/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes
