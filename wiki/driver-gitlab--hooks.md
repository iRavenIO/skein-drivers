# Driver `gitlab`: Hooks

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_hooks(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all group hooks.

`GET /api/v4/groups/{id}/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_hooks(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a group hook.

`POST /api/v4/groups/{id}/hooks`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_hooks_by_hook_id(id: str | int, hook_id: int) -> Any`

Retrieve a group hook.

`GET /api/v4/groups/{id}/hooks/{hook_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_hooks_by_hook_id(id: str | int, hook_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a group hook.

`PUT /api/v4/groups/{id}/hooks/{hook_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_hooks_by_hook_id(id: str | int, hook_id: int) -> Any`

Delete a group hook.

`DELETE /api/v4/groups/{id}/hooks/{hook_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_hooks_events(id: str | int, hook_id: int, status: list[str] | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List all events.

`GET /api/v4/groups/{id}/hooks/{hook_id}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_hooks_url_variables_by_key(id: str | int, hook_id: int, key: str, body: dict[str, typing.Any]) -> Any`

Update a URL variable.

`PUT /api/v4/groups/{id}/hooks/{hook_id}/url_variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_hooks_url_variables_by_key(id: str | int, hook_id: int, key: str) -> Any`

Delete a URL variable.

`DELETE /api/v4/groups/{id}/hooks/{hook_id}/url_variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_hooks_custom_headers_by_key(id: str | int, hook_id: int, key: str, body: dict[str, typing.Any]) -> Any`

Update a custom header.

`PUT /api/v4/groups/{id}/hooks/{hook_id}/custom_headers/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_hooks_custom_headers_by_key(id: str | int, hook_id: int, key: str) -> Any`

Delete a custom header.

`DELETE /api/v4/groups/{id}/hooks/{hook_id}/custom_headers/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_hooks_test_by_trigger(id: str | int, hook_id: int, trigger: str) -> Any`

Trigger a test webhook.

`POST /api/v4/groups/{id}/hooks/{hook_id}/test/{trigger}`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_hooks_events_resend(id: str | int, hook_id: int, hook_log_id: int) -> Any`

Resend a webhook event.

`POST /api/v4/groups/{id}/hooks/{hook_id}/events/{hook_log_id}/resend`

- Flags: neither
- A step that uses it is safe: no

### `put_hooks_url_variables_by_key(hook_id: int, key: str, body: dict[str, typing.Any]) -> Any`

Update a URL variable.

`PUT /api/v4/hooks/{hook_id}/url_variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_hooks_url_variables_by_key(hook_id: int, key: str) -> Any`

Delete a URL variable.

`DELETE /api/v4/hooks/{hook_id}/url_variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_hooks_custom_headers_by_key(hook_id: int, key: str, body: dict[str, typing.Any]) -> Any`

Update a custom header.

`PUT /api/v4/hooks/{hook_id}/custom_headers/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_hooks_custom_headers_by_key(hook_id: int, key: str) -> Any`

Delete a custom header.

`DELETE /api/v4/hooks/{hook_id}/custom_headers/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_hooks(page: int | None = None, per_page: int | None = None) -> Any`

List all system hooks.

`GET /api/v4/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `post_hooks(body: dict[str, typing.Any]) -> Any`

Create a system hook.

`POST /api/v4/hooks`

- Flags: neither
- A step that uses it is safe: no

### `get_hooks_by_hook_id(hook_id: int) -> Any`

Retrieve a system hook.

`GET /api/v4/hooks/{hook_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_hooks_by_hook_id(hook_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a system hook.

`PUT /api/v4/hooks/{hook_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_hooks_by_hook_id(hook_id: int) -> Any`

Create a test run.

`POST /api/v4/hooks/{hook_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_hooks_by_hook_id(hook_id: int) -> Any`

Delete a system hook.

`DELETE /api/v4/hooks/{hook_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_hooks_url_variables_by_key(id: str | int, hook_id: int, key: str, body: dict[str, typing.Any]) -> Any`

Update a URL variable.

`PUT /api/v4/projects/{id}/hooks/{hook_id}/url_variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_hooks_url_variables_by_key(id: str | int, hook_id: int, key: str) -> Any`

Delete a URL variable.

`DELETE /api/v4/projects/{id}/hooks/{hook_id}/url_variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_hooks_custom_headers_by_key(id: str | int, hook_id: int, key: str, body: dict[str, typing.Any]) -> Any`

Update a custom header.

`PUT /api/v4/projects/{id}/hooks/{hook_id}/custom_headers/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_hooks_custom_headers_by_key(id: str | int, hook_id: int, key: str) -> Any`

Delete a custom header.

`DELETE /api/v4/projects/{id}/hooks/{hook_id}/custom_headers/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_hooks(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all webhooks for a project.

`GET /api/v4/projects/{id}/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_hooks(id: str | int, body: dict[str, typing.Any]) -> Any`

Add a webhook to a project.

`POST /api/v4/projects/{id}/hooks`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_hooks_by_hook_id(id: str | int, hook_id: int) -> Any`

Retrieve a project webhook.

`GET /api/v4/projects/{id}/hooks/{hook_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_hooks_by_hook_id(id: str | int, hook_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a project webhook.

`PUT /api/v4/projects/{id}/hooks/{hook_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_hooks_by_hook_id(id: str | int, hook_id: int) -> Any`

Delete a project webhook.

`DELETE /api/v4/projects/{id}/hooks/{hook_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_hooks_events(id: str | int, hook_id: int, status: list[str] | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List all events.

`GET /api/v4/projects/{id}/hooks/{hook_id}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_hooks_test_by_trigger(id: str | int, hook_id: int, trigger: str) -> Any`

Trigger a test webhook.

`POST /api/v4/projects/{id}/hooks/{hook_id}/test/{trigger}`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_hooks_events_resend(id: str | int, hook_id: int, hook_log_id: int) -> Any`

Resend a webhook event.

`POST /api/v4/projects/{id}/hooks/{hook_id}/events/{hook_log_id}/resend`

- Flags: neither
- A step that uses it is safe: no
