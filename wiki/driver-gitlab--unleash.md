# Driver `gitlab`: Unleash

[All groups](driver-gitlab.md)

## Capabilities

### `get_feature_flags_unleash_by_project_id(project_id: str, instance_id: str | None = None, app_name: str | None = None) -> Any`

Get Unleash features.

`GET /api/v4/feature_flags/unleash/{project_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_feature_flags_unleash_features(project_id: str, instance_id: str | None = None, app_name: str | None = None) -> Any`

Get a list of features (v2 client support). Deprecated.

`GET /api/v4/feature_flags/unleash/{project_id}/features`

- Flags: read-only
- A step that uses it is safe: yes

### `get_feature_flags_unleash_client_features(project_id: str, instance_id: str | None = None, app_name: str | None = None) -> Any`

Get a list of features.

`GET /api/v4/feature_flags/unleash/{project_id}/client/features`

- Flags: read-only
- A step that uses it is safe: yes

### `post_feature_flags_unleash_client_register(project_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Register Unleash client.

`POST /api/v4/feature_flags/unleash/{project_id}/client/register`

- Flags: neither
- A step that uses it is safe: no

### `post_feature_flags_unleash_client_metrics(project_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Report Unleash client metrics.

`POST /api/v4/feature_flags/unleash/{project_id}/client/metrics`

- Flags: neither
- A step that uses it is safe: no
