# Driver `gitlab`: Organizations

[All groups](driver-gitlab.md)

## Capabilities

### `post_organizations(body: dict[str, typing.Any]) -> Any`

Create an organization.

`POST /api/v4/organizations`

- Flags: neither
- A step that uses it is safe: no

### `delete_organizations_by_id(id: int) -> Any`

Soft-delete an organization.

`DELETE /api/v4/organizations/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_organizations_restore(id: int) -> Any`

Restore a soft-deleted organization.

`POST /api/v4/organizations/{id}/restore`

- Flags: neither
- A step that uses it is safe: no

### `post_organizations_transfer_users(id: int, body: dict[str, typing.Any]) -> Any`

Transfer users to an organization.

`POST /api/v4/organizations/{id}/transfer_users`

- Flags: neither
- A step that uses it is safe: no

### `get_organizations_users(id: int, pagination: str | None = None, cursor: str | None = None, order_by: str | None = None, sort: str | None = None, per_page: int | None = None) -> Any`

List organization users.

`GET /api/v4/organizations/{id}/users`

- Flags: read-only
- A step that uses it is safe: yes

### `post_organizations_users(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Add a user to an organization.

`POST /api/v4/organizations/{id}/users`

- Flags: neither
- A step that uses it is safe: no

### `get_organizations_users_by_user_id(id: int, user_id: str) -> Any`

Get an organization user.

`GET /api/v4/organizations/{id}/users/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_organizations_users_by_user_id(id: int, user_id: str, body: dict[str, typing.Any]) -> Any`

Update an organization user.

`PUT /api/v4/organizations/{id}/users/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organizations_users_by_user_id(id: int, user_id: str) -> Any`

Remove a user from an organization.

`DELETE /api/v4/organizations/{id}/users/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes
