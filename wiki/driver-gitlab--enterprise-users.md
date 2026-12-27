# Driver `gitlab`: Enterprise users

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_enterprise_users(id: str | int, username: str | None = None, search: str | None = None, active: bool | None = None, blocked: bool | None = None, created_after: str | None = None, created_before: str | None = None, two_factor: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all enterprise users.

`GET /api/v4/groups/{id}/enterprise_users`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_enterprise_users_by_user_id(id: str | int, user_id: int) -> Any`

Retrieve an enterprise user.

`GET /api/v4/groups/{id}/enterprise_users/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_groups_enterprise_users_by_user_id(id: str | int, user_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an enterprise user.

`PATCH /api/v4/groups/{id}/enterprise_users/{user_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_enterprise_users_by_user_id(id: str | int, user_id: int, hard_delete: bool | None = None) -> Any`

Delete an enterprise user.

`DELETE /api/v4/groups/{id}/enterprise_users/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `patch_groups_enterprise_users_disable_two_factor(id: str | int, user_id: int) -> Any`

Disable two-factor authentication for an enterprise user.

`PATCH /api/v4/groups/{id}/enterprise_users/{user_id}/disable_two_factor`

- Flags: neither
- A step that uses it is safe: no
