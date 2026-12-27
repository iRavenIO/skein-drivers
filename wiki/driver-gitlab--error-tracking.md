# Driver `gitlab`: Error tracking

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_error_tracking_settings(id: str | int) -> Any`

Retrieve Error Tracking settings for a project.

`GET /api/v4/projects/{id}/error_tracking/settings`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_projects_error_tracking_settings(id: str | int, body: dict[str, typing.Any]) -> Any`

Update Error Tracking settings for a project.

`PATCH /api/v4/projects/{id}/error_tracking/settings`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_error_tracking_settings(id: str | int, body: dict[str, typing.Any]) -> Any`

Create Error Tracking settings for a project.

`PUT /api/v4/projects/{id}/error_tracking/settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_error_tracking_client_keys(id: str | int) -> Any`

List all project client keys.

`GET /api/v4/projects/{id}/error_tracking/client_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_error_tracking_client_keys(id: str | int) -> Any`

Create a client key.

`POST /api/v4/projects/{id}/error_tracking/client_keys`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_error_tracking_client_keys_by_key_id(id: str | int, key_id: int) -> Any`

Delete a client key.

`DELETE /api/v4/projects/{id}/error_tracking/client_keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes
