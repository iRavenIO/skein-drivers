# Driver `gitlab`: Runner controller tokens

[All groups](driver-gitlab.md)

## Capabilities

### `get_runner_controllers_tokens(runner_controller_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all runner controller tokens.

`GET /api/v4/runner_controllers/{runner_controller_id}/tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `post_runner_controllers_tokens(runner_controller_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Create a runner controller token.

`POST /api/v4/runner_controllers/{runner_controller_id}/tokens`

- Flags: neither
- A step that uses it is safe: no

### `get_runner_controllers_tokens_by_id(runner_controller_id: int, id: int) -> Any`

Retrieve a single runner controller token.

`GET /api/v4/runner_controllers/{runner_controller_id}/tokens/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_runner_controllers_tokens_by_id(runner_controller_id: int, id: int) -> Any`

Revoke a runner controller token.

`DELETE /api/v4/runner_controllers/{runner_controller_id}/tokens/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_runner_controllers_tokens_rotate(runner_controller_id: int, id: int) -> Any`

Rotate a runner controller token.

`POST /api/v4/runner_controllers/{runner_controller_id}/tokens/{id}/rotate`

- Flags: neither
- A step that uses it is safe: no
