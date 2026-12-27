# Driver `gitlab`: Jobs

[All groups](driver-gitlab.md)

## Capabilities

### `post_jobs_request(body: dict[str, typing.Any]) -> Any`

Request a job.

`POST /api/v4/jobs/request`

- Flags: neither
- A step that uses it is safe: no

### `put_jobs_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a job.

`PUT /api/v4/jobs/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_jobs_runtime_environment_key(id: int, token: str | None = None) -> Any`

Get the runtime environment key for a job.

`GET /api/v4/jobs/{id}/runtime_environment_key`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_jobs_trace(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update the trace of a job.

`PATCH /api/v4/jobs/{id}/trace`

- Flags: neither
- A step that uses it is safe: no

### `post_jobs_artifacts_authorize(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Authorize artifacts upload.

`POST /api/v4/jobs/{id}/artifacts/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_jobs_artifacts(id: int, body: dict[str, typing.Any]) -> Any`

Upload job artifacts.

`POST /api/v4/jobs/{id}/artifacts`

- Flags: neither
- A step that uses it is safe: no

### `get_jobs_artifacts(id: int, token: str | None = None, direct_download: bool | None = None, download_mode: str | None = None) -> Any`

Download job artifacts.

`GET /api/v4/jobs/{id}/artifacts`

- Flags: read-only
- A step that uses it is safe: yes
