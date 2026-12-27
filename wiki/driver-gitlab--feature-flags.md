# Driver `gitlab`: Feature flags

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_feature_flags_user_lists(id: str | int, search: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all feature flag user lists for a project.

`GET /api/v4/projects/{id}/feature_flags_user_lists`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_feature_flags_user_lists(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a feature flag user list.

`POST /api/v4/projects/{id}/feature_flags_user_lists`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_feature_flags_user_lists_by_iid(id: str | int, iid: str | int) -> Any`

Retrieve a feature flag user list.

`GET /api/v4/projects/{id}/feature_flags_user_lists/{iid}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_feature_flags_user_lists_by_iid(id: str | int, iid: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update a feature flag user list.

`PUT /api/v4/projects/{id}/feature_flags_user_lists/{iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_feature_flags_user_lists_by_iid(id: str | int, iid: str | int) -> Any`

Delete feature flag user list.

`DELETE /api/v4/projects/{id}/feature_flags_user_lists/{iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_feature_flags(id: str | int, scope: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all feature flags for a project.

`GET /api/v4/projects/{id}/feature_flags`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_feature_flags(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a feature flag.

`POST /api/v4/projects/{id}/feature_flags`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_feature_flags_settings(id: str | int) -> Any`

Retrieve feature flag settings.

`GET /api/v4/projects/{id}/feature_flags_settings`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_feature_flags_settings(id: str | int, body: dict[str, typing.Any]) -> Any`

Update feature flag settings.

`PUT /api/v4/projects/{id}/feature_flags_settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_feature_flags_by_feature_flag_name(id: str | int, feature_flag_name: str) -> Any`

Retrieve a feature flag.

`GET /api/v4/projects/{id}/feature_flags/{feature_flag_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_feature_flags_by_feature_flag_name(id: str | int, feature_flag_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a feature flag.

`PUT /api/v4/projects/{id}/feature_flags/{feature_flag_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_feature_flags_by_feature_flag_name(id: str | int, feature_flag_name: str) -> Any`

Delete a feature flag.

`DELETE /api/v4/projects/{id}/feature_flags/{feature_flag_name}`

- Flags: idempotent
- A step that uses it is safe: yes
