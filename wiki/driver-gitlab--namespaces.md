# Driver `gitlab`: Namespaces

[All groups](driver-gitlab.md)

## Capabilities

### `put_namespaces_by_id(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update a namespace.

`PUT /api/v4/namespaces/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_namespaces_by_id(id: str | int) -> Any`

Retrieve namespace details.

`GET /api/v4/namespaces/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_gitlab_subscription(id: str | int) -> Any`

Retrieve namespace subscription.

`GET /api/v4/namespaces/{id}/gitlab_subscription`

- Flags: read-only
- A step that uses it is safe: yes

### `post_namespaces_storage_limit_exclusion(id: str | int, body: dict[str, typing.Any]) -> Any`

Creates a storage limit exclusion for a Namespace.

`POST /api/v4/namespaces/{id}/storage/limit_exclusion`

- Flags: neither
- A step that uses it is safe: no

### `delete_namespaces_storage_limit_exclusion(id: str | int) -> Any`

Removes a storage limit exclusion for a Namespace.

`DELETE /api/v4/namespaces/{id}/storage/limit_exclusion`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_namespaces_storage_limit_exclusions(page: int | None = None, per_page: int | None = None) -> Any`

Retrieve all limit exclusions.

`GET /api/v4/namespaces/storage/limit_exclusions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces(search: str | None = None, owned_only: bool | None = None, top_level_only: bool | None = None, full_path_search: bool | None = None, page: int | None = None, per_page: int | None = None, requested_hosted_plan: str | None = None) -> Any`

List all namespaces.

`GET /api/v4/namespaces`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_exists(id: str, parent_id: int | None = None) -> Any`

Verify namespace availability.

`GET /api/v4/namespaces/{id}/exists`

- Flags: read-only
- A step that uses it is safe: yes
