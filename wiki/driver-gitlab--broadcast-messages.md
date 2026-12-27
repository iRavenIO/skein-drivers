# Driver `gitlab`: Broadcast messages

[All groups](driver-gitlab.md)

## Capabilities

### `get_broadcast_messages(page: int | None = None, per_page: int | None = None) -> Any`

List all broadcast messages.

`GET /api/v4/broadcast_messages`

- Flags: read-only
- A step that uses it is safe: yes

### `post_broadcast_messages(body: dict[str, typing.Any]) -> Any`

Create a broadcast message.

`POST /api/v4/broadcast_messages`

- Flags: neither
- A step that uses it is safe: no

### `get_broadcast_messages_by_id(id: int) -> Any`

Retrieve a broadcast message.

`GET /api/v4/broadcast_messages/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_broadcast_messages_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a broadcast message.

`PUT /api/v4/broadcast_messages/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_broadcast_messages_by_id(id: int) -> Any`

Delete a broadcast message.

`DELETE /api/v4/broadcast_messages/{id}`

- Flags: idempotent
- A step that uses it is safe: yes
