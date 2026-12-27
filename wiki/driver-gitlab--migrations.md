# Driver `gitlab`: Migrations

[All groups](driver-gitlab.md)

## Capabilities

### `get_admin_migrations_pending(database: str | None = None) -> Any`

List all pending migrations.

`GET /api/v4/admin/migrations/pending`

- Flags: read-only
- A step that uses it is safe: yes

### `post_admin_migrations_mark(timestamp: int, body: dict[str, typing.Any] | None = None) -> Any`

Update status of a migration.

`POST /api/v4/admin/migrations/{timestamp}/mark`

- Flags: neither
- A step that uses it is safe: no
