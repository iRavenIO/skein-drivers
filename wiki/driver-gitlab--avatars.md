# Driver `gitlab`: Avatars

[All groups](driver-gitlab.md)

## Capabilities

### `put_user_avatar(body: dict[str, typing.Any]) -> Any`

Upload an avatar.

`PUT /api/v4/user/avatar`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_avatar(id: str | int) -> Any`

Download a project avatar.

`GET /api/v4/projects/{id}/avatar`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_avatar(id: str) -> Any`

Download a group avatar.

`GET /api/v4/groups/{id}/avatar`

- Flags: read-only
- A step that uses it is safe: yes

### `get_avatar(email: str, size: int | None = None) -> Any`

Return avatar url for a user.

`GET /api/v4/avatar`

- Flags: read-only
- A step that uses it is safe: yes
