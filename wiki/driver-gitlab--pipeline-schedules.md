# Driver `gitlab`: Pipeline schedules

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_pipeline_schedules(id: str | int, page: int | None = None, per_page: int | None = None, scope: str | None = None) -> Any`

List all pipeline schedules.

`GET /api/v4/projects/{id}/pipeline_schedules`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_pipeline_schedules(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a pipeline schedule.

`POST /api/v4/projects/{id}/pipeline_schedules`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_pipeline_schedules_by_pipeline_schedule_id(id: str | int, pipeline_schedule_id: int) -> Any`

Retrieve a pipeline schedule.

`GET /api/v4/projects/{id}/pipeline_schedules/{pipeline_schedule_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_pipeline_schedules_by_pipeline_schedule_id(id: str | int, pipeline_schedule_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a pipeline schedule.

`PUT /api/v4/projects/{id}/pipeline_schedules/{pipeline_schedule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_pipeline_schedules_by_pipeline_schedule_id(id: str | int, pipeline_schedule_id: int) -> Any`

Delete a pipeline schedule.

`DELETE /api/v4/projects/{id}/pipeline_schedules/{pipeline_schedule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_pipeline_schedules_pipelines(id: str | int, pipeline_schedule_id: int, page: int | None = None, per_page: int | None = None, scope: str | None = None, status: str | None = None, updated_before: str | None = None, updated_after: str | None = None, created_before: str | None = None, created_after: str | None = None, sort: str | None = None) -> Any`

List all pipelines triggered by a pipeline schedule.

`GET /api/v4/projects/{id}/pipeline_schedules/{pipeline_schedule_id}/pipelines`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_pipeline_schedules_take_ownership(id: str | int, pipeline_schedule_id: int) -> Any`

Create or update ownership of a pipeline schedule.

`POST /api/v4/projects/{id}/pipeline_schedules/{pipeline_schedule_id}/take_ownership`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_pipeline_schedules_play(id: str | int, pipeline_schedule_id: int) -> Any`

Run a pipeline schedule.

`POST /api/v4/projects/{id}/pipeline_schedules/{pipeline_schedule_id}/play`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_pipeline_schedules_variables(id: str | int, pipeline_schedule_id: int, body: dict[str, typing.Any]) -> Any`

Create a variable for a pipeline schedule.

`POST /api/v4/projects/{id}/pipeline_schedules/{pipeline_schedule_id}/variables`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_pipeline_schedules_variables_by_key(id: str | int, pipeline_schedule_id: int, key: str) -> Any`

Retrieve a variable for a pipeline schedule.

`GET /api/v4/projects/{id}/pipeline_schedules/{pipeline_schedule_id}/variables/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_pipeline_schedules_variables_by_key(id: str | int, pipeline_schedule_id: int, key: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a variable for a pipeline schedule.

`PUT /api/v4/projects/{id}/pipeline_schedules/{pipeline_schedule_id}/variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_pipeline_schedules_variables_by_key(id: str | int, pipeline_schedule_id: int, key: str) -> Any`

Delete a variable for a pipeline schedule.

`DELETE /api/v4/projects/{id}/pipeline_schedules/{pipeline_schedule_id}/variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes
