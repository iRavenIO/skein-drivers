# Driver `gitlab`: Custom attributes

[All groups](driver-gitlab.md)

## Capabilities

### `get_users_custom_attributes(id: str | int) -> Any`

List all custom attributes for a user.

`GET /api/v4/users/{id}/custom_attributes`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_custom_attributes_by_key(id: str | int, key: str) -> Any`

Retrieve a custom attribute for a user.

`GET /api/v4/users/{id}/custom_attributes/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_users_custom_attributes_by_key(id: str | int, key: str, body: dict[str, typing.Any]) -> Any`

Creates or updates a custom attribute for a user.

`PUT /api/v4/users/{id}/custom_attributes/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_users_custom_attributes_by_key(id: str | int, key: str) -> Any`

Delete a custom attribute for a user.

`DELETE /api/v4/users/{id}/custom_attributes/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_custom_attributes(id: str | int) -> Any`

List all custom attributes for a project.

`GET /api/v4/projects/{id}/custom_attributes`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_custom_attributes_by_key(id: str | int, key: str) -> Any`

Retrieve a custom attribute for a project.

`GET /api/v4/projects/{id}/custom_attributes/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_custom_attributes_by_key(id: str | int, key: str, body: dict[str, typing.Any]) -> Any`

Creates or updates a custom attribute for a project.

`PUT /api/v4/projects/{id}/custom_attributes/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_custom_attributes_by_key(id: str | int, key: str) -> Any`

Delete a custom attribute for a project.

`DELETE /api/v4/projects/{id}/custom_attributes/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_custom_attributes(id: str | int) -> Any`

List all custom attributes for a group.

`GET /api/v4/groups/{id}/custom_attributes`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_custom_attributes_by_key(id: str | int, key: str) -> Any`

Retrieve a custom attribute for a group.

`GET /api/v4/groups/{id}/custom_attributes/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_custom_attributes_by_key(id: str | int, key: str, body: dict[str, typing.Any]) -> Any`

Creates or updates a custom attribute for a group.

`PUT /api/v4/groups/{id}/custom_attributes/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_custom_attributes_by_key(id: str | int, key: str) -> Any`

Delete a custom attribute for a group.

`DELETE /api/v4/groups/{id}/custom_attributes/{key}`

- Flags: idempotent
- A step that uses it is safe: yes
