# Driver `gitlab`: Active context

[All groups](driver-gitlab.md)

## Capabilities

### `get_admin_active_context_connections() -> Any`

Get all ActiveContext connections.

`GET /api/v4/admin/active_context/connections`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_active_context_connections_activate(body: dict[str, typing.Any]) -> Any`

Activate an ActiveContext connection.

`PUT /api/v4/admin/active_context/connections/activate`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_admin_active_context_connections_deactivate(body: dict[str, typing.Any] | None = None) -> Any`

Deactivate an ActiveContext connection.

`PUT /api/v4/admin/active_context/connections/deactivate`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_admin_active_context_collections_by_id(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update collection options.

`PUT /api/v4/admin/active_context/collections/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_admin_active_context_dead_queue() -> Any`

Clear the ActiveContext dead queue.

`DELETE /api/v4/admin/active_context/dead_queue`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_admin_active_context_dead_queue_replay(body: dict[str, typing.Any]) -> Any`

Replay items from a queue into another queue.

`POST /api/v4/admin/active_context/dead_queue/replay`

- Flags: neither
- A step that uses it is safe: no

### `put_admin_active_context_code_enabled_namespaces(body: dict[str, typing.Any]) -> Any`

Update enabled namespace state.

`PUT /api/v4/admin/active_context/code/enabled_namespaces`

- Flags: idempotent
- A step that uses it is safe: yes
