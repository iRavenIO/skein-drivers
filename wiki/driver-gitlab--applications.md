# Driver `gitlab`: Applications

[All groups](driver-gitlab.md)

## Capabilities

### `post_user_applications(body: dict[str, typing.Any]) -> Any`

Create an application.

`POST /api/v4/user/applications`

- Flags: neither
- A step that uses it is safe: no

### `get_user_applications() -> Any`

List all applications.

`GET /api/v4/user/applications`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_applications_by_id(id: int) -> Any`

Retrieve an application.

`GET /api/v4/user/applications/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_user_applications_by_id(id: int) -> Any`

Delete an application.

`DELETE /api/v4/user/applications/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_user_applications_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an application.

`PUT /api/v4/user/applications/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_applications(body: dict[str, typing.Any]) -> Any`

Create a new application.

`POST /api/v4/applications`

- Flags: neither
- A step that uses it is safe: no

### `get_applications() -> Any`

Get applications.

`GET /api/v4/applications`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_applications_by_id(id: int) -> Any`

Delete an application.

`DELETE /api/v4/applications/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_applications_renew_secret(id: int) -> Any`

Renew an application secret.

`POST /api/v4/applications/{id}/renew-secret`

- Flags: neither
- A step that uses it is safe: no
