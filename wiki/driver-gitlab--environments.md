# Driver `gitlab`: Environments

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_environments(id: str | int, page: int | None = None, per_page: int | None = None, name: str | None = None, search: str | None = None, states: str | None = None) -> Any`

List all environments.

`GET /api/v4/projects/{id}/environments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_environments(id: str | int, body: dict[str, typing.Any]) -> Any`

Create an environment.

`POST /api/v4/projects/{id}/environments`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_environments_by_environment_id(id: str | int, environment_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an existing environment.

`PUT /api/v4/projects/{id}/environments/{environment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_environments_by_environment_id(id: str | int, environment_id: int) -> Any`

Delete an environment.

`DELETE /api/v4/projects/{id}/environments/{environment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_environments_by_environment_id(id: str | int, environment_id: int) -> Any`

Retrieve an environment.

`GET /api/v4/projects/{id}/environments/{environment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_environments_review_apps(id: str | int, before: str | None = None, limit: int | None = None, dry_run: bool | None = None) -> Any`

Schedule multiple stopped review apps for deletion.

`DELETE /api/v4/projects/{id}/environments/review_apps`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_environments_stop(id: str | int, environment_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Stop an environment.

`POST /api/v4/projects/{id}/environments/{environment_id}/stop`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_environments_stop_stale(id: str | int, body: dict[str, typing.Any]) -> Any`

Stop stale environments.

`POST /api/v4/projects/{id}/environments/stop_stale`

- Flags: neither
- A step that uses it is safe: no
