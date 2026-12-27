# Driver `gitlab`: Features

[All groups](driver-gitlab.md)

## Capabilities

### `get_features() -> Any`

List all feature flags.

`GET /api/v4/features`

- Flags: read-only
- A step that uses it is safe: yes

### `get_features_definitions() -> Any`

List all feature flag definitions.

`GET /api/v4/features/definitions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_features_by_name(name: str, body: dict[str, typing.Any]) -> Any`

Create or update a feature flag.

`POST /api/v4/features/{name}`

- Flags: neither
- A step that uses it is safe: no

### `delete_features_by_name(name: str) -> Any`

Delete a feature.

`DELETE /api/v4/features/{name}`

- Flags: idempotent
- A step that uses it is safe: yes
