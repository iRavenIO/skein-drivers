# Driver `gitlab`: Notification settings

[All groups](driver-gitlab.md)

## Capabilities

### `get_notification_settings() -> Any`

Retrieve global notification settings.

`GET /api/v4/notification_settings`

- Flags: read-only
- A step that uses it is safe: yes

### `put_notification_settings(body: dict[str, typing.Any] | None = None) -> Any`

Update global notification settings.

`PUT /api/v4/notification_settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_notification_settings(id: str) -> Any`

Retrieve notification settings for a group.

`GET /api/v4/groups/{id}/notification_settings`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_notification_settings(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update notification settings for a group.

`PUT /api/v4/groups/{id}/notification_settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_notification_settings(id: str) -> Any`

Retrieve notification settings for a project.

`GET /api/v4/projects/{id}/notification_settings`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_notification_settings(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update notification settings for a project.

`PUT /api/v4/projects/{id}/notification_settings`

- Flags: idempotent
- A step that uses it is safe: yes
