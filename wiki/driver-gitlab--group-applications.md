# Driver `gitlab`: Group applications

[All groups](driver-gitlab.md)

## Capabilities

### `post_groups_applications(id: str, body: dict[str, typing.Any]) -> Any`

Create a group application.

`POST /api/v4/groups/{id}/applications`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_applications(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all group applications.

`GET /api/v4/groups/{id}/applications`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_applications_by_application_id(id: str, application_id: int) -> Any`

Retrieve a group application.

`GET /api/v4/groups/{id}/applications/{application_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_applications_by_application_id(id: str, application_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a group application.

`PUT /api/v4/groups/{id}/applications/{application_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_applications_by_application_id(id: str, application_id: int) -> Any`

Delete a group application.

`DELETE /api/v4/groups/{id}/applications/{application_id}`

- Flags: idempotent
- A step that uses it is safe: yes
