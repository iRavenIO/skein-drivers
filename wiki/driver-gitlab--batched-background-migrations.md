# Driver `gitlab`: Batched background migrations

[All groups](driver-gitlab.md)

## Capabilities

### `get_admin_batched_background_migrations_by_id(id: int, database: str | None = None) -> Any`

Retrieve a batched background migration.

`GET /api/v4/admin/batched_background_migrations/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_admin_batched_background_migrations(database: str | None = None, job_class_name: str | None = None) -> Any`

Get the list of batched background migrations.

`GET /api/v4/admin/batched_background_migrations`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_batched_background_migrations_resume(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Resume a batched background migration.

`PUT /api/v4/admin/batched_background_migrations/{id}/resume`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_admin_batched_background_migrations_pause(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Pause a batched background migration.

`PUT /api/v4/admin/batched_background_migrations/{id}/pause`

- Flags: idempotent
- A step that uses it is safe: yes
