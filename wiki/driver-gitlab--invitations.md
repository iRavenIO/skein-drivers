# Driver `gitlab`: Invitations

[All groups](driver-gitlab.md)

## Capabilities

### `post_groups_invitations(id: str, body: dict[str, typing.Any]) -> Any`

Add a member to a group.

`POST /api/v4/groups/{id}/invitations`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_invitations(id: str, page: int | None = None, per_page: int | None = None, query: str | None = None) -> Any`

List all pending invitations for a group.

`GET /api/v4/groups/{id}/invitations`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_invitations_by_email(id: str, email: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an invitation to a group.

`PUT /api/v4/groups/{id}/invitations/{email}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_invitations_by_email(id: str, email: str) -> Any`

Delete an invitation to a group.

`DELETE /api/v4/groups/{id}/invitations/{email}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_invitations(id: str, body: dict[str, typing.Any]) -> Any`

Add a member to a project.

`POST /api/v4/projects/{id}/invitations`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_invitations(id: str, page: int | None = None, per_page: int | None = None, query: str | None = None) -> Any`

List all pending invitations for a project.

`GET /api/v4/projects/{id}/invitations`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_invitations_by_email(id: str, email: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an invitation to a project.

`PUT /api/v4/projects/{id}/invitations/{email}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_invitations_by_email(id: str, email: str) -> Any`

Delete an invitation to a project.

`DELETE /api/v4/projects/{id}/invitations/{email}`

- Flags: idempotent
- A step that uses it is safe: yes
