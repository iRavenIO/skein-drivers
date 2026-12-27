# Driver `gitlab`: Runner controllers

[All groups](driver-gitlab.md)

## Capabilities

### `get_runner_controllers_scopes(id: int) -> Any`

List all scopes for a runner controller.

`GET /api/v4/runner_controllers/{id}/scopes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_runner_controllers_scopes_instance(id: int) -> Any`

Add instance scope.

`POST /api/v4/runner_controllers/{id}/scopes/instance`

- Flags: neither
- A step that uses it is safe: no

### `delete_runner_controllers_scopes_instance(id: int) -> Any`

Remove instance scope.

`DELETE /api/v4/runner_controllers/{id}/scopes/instance`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_runner_controllers_scopes_runners_by_runner_id(id: int, runner_id: int) -> Any`

Add runner scope.

`POST /api/v4/runner_controllers/{id}/scopes/runners/{runner_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_runner_controllers_scopes_runners_by_runner_id(id: int, runner_id: int) -> Any`

Remove runner scope.

`DELETE /api/v4/runner_controllers/{id}/scopes/runners/{runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_runner_controllers(page: int | None = None, per_page: int | None = None) -> Any`

List all runner controllers.

`GET /api/v4/runner_controllers`

- Flags: read-only
- A step that uses it is safe: yes

### `post_runner_controllers(body: dict[str, typing.Any] | None = None) -> Any`

Register a runner controller.

`POST /api/v4/runner_controllers`

- Flags: neither
- A step that uses it is safe: no

### `get_runner_controllers_by_id(id: int) -> Any`

Retrieve a single runner controller.

`GET /api/v4/runner_controllers/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_runner_controllers_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a runner controller.

`PUT /api/v4/runner_controllers/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_runner_controllers_by_id(id: int) -> Any`

Delete a runner controller.

`DELETE /api/v4/runner_controllers/{id}`

- Flags: idempotent
- A step that uses it is safe: yes
