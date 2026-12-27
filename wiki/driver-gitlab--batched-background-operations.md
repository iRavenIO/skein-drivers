# Driver `gitlab`: Batched background operations

[All groups](driver-gitlab.md)

## Capabilities

### `get_admin_batched_background_operations(database: str | None = None, job_class_name: str | None = None) -> Any`

Get the list of batched background operations.

`GET /api/v4/admin/batched_background_operations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_admin_batched_background_operations_by_id(id: int, database: str | None = None) -> Any`

Retrieve a batched background operation.

`GET /api/v4/admin/batched_background_operations/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_batched_background_operations_stop(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Stop a batched background operation.

`PUT /api/v4/admin/batched_background_operations/{id}/stop`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_admin_batched_background_operations_restart(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Restart a batched background operation.

`PUT /api/v4/admin/batched_background_operations/{id}/restart`

- Flags: idempotent
- A step that uses it is safe: yes
