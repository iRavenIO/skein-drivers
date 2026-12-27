# Driver `gitlab`: CI runners

[All groups](driver-gitlab.md)

## Capabilities

### `post_runners(body: dict[str, typing.Any]) -> Any`

Create a runner.

`POST /api/v4/runners`

- Flags: neither
- A step that uses it is safe: no

### `delete_runners(token: str) -> Any`

Delete a registered runner.

`DELETE /api/v4/runners`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_runners_managers(token: str, system_id: str) -> Any`

Delete a registered runner manager.

`DELETE /api/v4/runners/managers`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_runners_verify(body: dict[str, typing.Any]) -> Any`

Verify authentication for a registered runner.

`POST /api/v4/runners/verify`

- Flags: neither
- A step that uses it is safe: no

### `post_runners_reset_authentication_token(body: dict[str, typing.Any]) -> Any`

Reset a runner authentication token with the current token.

`POST /api/v4/runners/reset_authentication_token`

- Flags: neither
- A step that uses it is safe: no

### `get_runners_router_discovery() -> Any`

Discover Job Router information.

`GET /api/v4/runners/router/discovery`

- Flags: read-only
- A step that uses it is safe: yes
