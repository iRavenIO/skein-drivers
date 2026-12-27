# Driver `gitlab`: Instance

[All groups](driver-gitlab.md)

## Capabilities

### `get_application_settings() -> Any`

Retrieve application settings.

`GET /api/v4/application/settings`

- Flags: read-only
- A step that uses it is safe: yes

### `put_application_settings(body: dict[str, typing.Any] | None = None) -> Any`

Update application settings.

`PUT /api/v4/application/settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_application_statistics() -> Any`

Retrieve application statistics.

`GET /api/v4/application/statistics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_application_appearance() -> Any`

Get the current appearance.

`GET /api/v4/application/appearance`

- Flags: read-only
- A step that uses it is safe: yes

### `put_application_appearance(body: dict[str, typing.Any] | None = None) -> Any`

Modify appearance.

`PUT /api/v4/application/appearance`

- Flags: idempotent
- A step that uses it is safe: yes
