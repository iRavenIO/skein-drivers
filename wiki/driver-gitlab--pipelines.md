# Driver `gitlab`: Pipelines

[All groups](driver-gitlab.md)

## Capabilities

### `get_pipelines(source: str | None = None, created_before: str | None = None, created_after: str | None = None, order_by: str | None = None, sort: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List pipelines triggered by the authenticated user.

`GET /api/v4/pipelines`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_pipelines(id: str, page: int | None = None, per_page: int | None = None, scope: str | None = None, status: str | None = None, ref: str | None = None, sha: str | None = None, yaml_errors: bool | None = None, username: str | None = None, updated_before: str | None = None, updated_after: str | None = None, created_before: str | None = None, created_after: str | None = None, order_by: str | None = None, sort: str | None = None, source: str | None = None, name: str | None = None, iids: list[int] | None = None, ids: list[int] | None = None) -> Any`

List all project pipelines.

`GET /api/v4/projects/{id}/pipelines`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_pipeline(id: str, body: dict[str, typing.Any]) -> Any`

Create a pipeline.

`POST /api/v4/projects/{id}/pipeline`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_pipelines_latest(id: str, ref: str | None = None) -> Any`

Retrieve the latest pipeline.

`GET /api/v4/projects/{id}/pipelines/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_pipelines_by_pipeline_id(id: str, pipeline_id: int) -> Any`

Retrieve a pipeline.

`GET /api/v4/projects/{id}/pipelines/{pipeline_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_pipelines_by_pipeline_id(id: str, pipeline_id: int) -> Any`

Delete a pipeline.

`DELETE /api/v4/projects/{id}/pipelines/{pipeline_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_pipelines_jobs(id: str, pipeline_id: int, include_retried: bool | None = None, scope: str | list[str] | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all jobs by pipeline.

`GET /api/v4/projects/{id}/pipelines/{pipeline_id}/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_pipelines_bridges(id: str, pipeline_id: int, scope: str | list[str] | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all bridge jobs by pipeline. Deprecated.

`GET /api/v4/projects/{id}/pipelines/{pipeline_id}/bridges`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_pipelines_trigger_jobs(id: str, pipeline_id: int, scope: str | list[str] | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all trigger jobs by pipeline.

`GET /api/v4/projects/{id}/pipelines/{pipeline_id}/trigger_jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_pipelines_variables(id: str, pipeline_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all pipeline variables.

`GET /api/v4/projects/{id}/pipelines/{pipeline_id}/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_pipelines_test_report(id: str, pipeline_id: int) -> Any`

Retrieve a test report for a pipeline.

`GET /api/v4/projects/{id}/pipelines/{pipeline_id}/test_report`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_pipelines_test_report_summary(id: str, pipeline_id: int) -> Any`

Retrieve a test report summary for a pipeline.

`GET /api/v4/projects/{id}/pipelines/{pipeline_id}/test_report_summary`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_pipelines_metadata(id: str, pipeline_id: int, body: dict[str, typing.Any]) -> Any`

Update pipeline metadata.

`PUT /api/v4/projects/{id}/pipelines/{pipeline_id}/metadata`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_pipelines_retry(id: str, pipeline_id: int) -> Any`

Retry jobs in a pipeline.

`POST /api/v4/projects/{id}/pipelines/{pipeline_id}/retry`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_pipelines_cancel(id: str, pipeline_id: int) -> Any`

Cancel all jobs for a pipeline.

`POST /api/v4/projects/{id}/pipelines/{pipeline_id}/cancel`

- Flags: neither
- A step that uses it is safe: no
