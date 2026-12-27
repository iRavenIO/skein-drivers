# Driver `gitlab`: Runners

[All groups](driver-gitlab.md)

## Capabilities

### `get_runners(scope: str | None = None, type: str | None = None, paused: bool | None = None, status: str | None = None, tag_list: list[str] | None = None, version_prefix: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all available runners.

`GET /api/v4/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `get_runners_all(scope: str | None = None, type: str | None = None, paused: bool | None = None, status: str | None = None, tag_list: list[str] | None = None, version_prefix: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all runners.

`GET /api/v4/runners/all`

- Flags: read-only
- A step that uses it is safe: yes

### `get_runners_by_id(id: int, include_projects: bool | None = None) -> Any`

Retrieve details on a runner.

`GET /api/v4/runners/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_runners_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a runner.

`PUT /api/v4/runners/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_runners_by_id(id: int) -> Any`

Delete a runner.

`DELETE /api/v4/runners/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_runners_managers(id: int) -> Any`

List all managers for a runner.

`GET /api/v4/runners/{id}/managers`

- Flags: read-only
- A step that uses it is safe: yes

### `get_runners_projects(id: int, page: int | None = None, per_page: int | None = None) -> Any`

Get projects associated with a runner.

`GET /api/v4/runners/{id}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `get_runners_jobs(id: int, system_id: str | None = None, status: str | None = None, order_by: str | None = None, sort: str | None = None, cursor: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all jobs processed by a runner.

`GET /api/v4/runners/{id}/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `post_runners_by_id_reset_authentication_token(id: int) -> Any`

Reset an authentication token for a runner.

`POST /api/v4/runners/{id}/reset_authentication_token`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_runners(id: str | int, scope: str | None = None, type: str | None = None, paused: bool | None = None, status: str | None = None, tag_list: list[str] | None = None, version_prefix: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all runners for a project.

`GET /api/v4/projects/{id}/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_runners(id: str | int, body: dict[str, typing.Any]) -> Any`

Assign a runner to a project.

`POST /api/v4/projects/{id}/runners`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_runners_by_runner_id(id: str | int, runner_id: int) -> Any`

Unassign a runner from a project.

`DELETE /api/v4/projects/{id}/runners/{runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_runners(id: str, type: str | None = None, paused: bool | None = None, status: str | None = None, tag_list: list[str] | None = None, version_prefix: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all runners in a group.

`GET /api/v4/groups/{id}/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `post_runners_reset_registration_token() -> Any`

Reset the runner registration token for the instance.

`POST /api/v4/runners/reset_registration_token`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_runners_reset_registration_token(id: str) -> Any`

Reset the runner registration token for a project.

`POST /api/v4/projects/{id}/runners/reset_registration_token`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_runners_reset_registration_token(id: str) -> Any`

Reset the runner registration token for a group.

`POST /api/v4/groups/{id}/runners/reset_registration_token`

- Flags: neither
- A step that uses it is safe: no
