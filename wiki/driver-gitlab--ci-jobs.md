# Driver `gitlab`: CI jobs

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_jobs(id: str | int, scope: list[str] | None = None, ref: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all jobs for a project.

`GET /api/v4/projects/{id}/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_jobs_by_job_id(id: str | int, job_id: int) -> Any`

Retrieve a job.

`GET /api/v4/projects/{id}/jobs/{job_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_jobs_trace(id: str | int, job_id: int, byte_offset: int | None = None, byte_limit: int | None = None) -> Any`

Get a trace of a specific job of a project.

`GET /api/v4/projects/{id}/jobs/{job_id}/trace`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_jobs_cancel(id: str | int, job_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Cancel a job.

`POST /api/v4/projects/{id}/jobs/{job_id}/cancel`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_jobs_retry(id: str | int, job_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Retry a job.

`POST /api/v4/projects/{id}/jobs/{job_id}/retry`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_jobs_erase(id: str | int, job_id: int) -> Any`

Erase a job.

`POST /api/v4/projects/{id}/jobs/{job_id}/erase`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_jobs_play(id: str | int, job_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Run a job.

`POST /api/v4/projects/{id}/jobs/{job_id}/play`

- Flags: neither
- A step that uses it is safe: no

### `get_job() -> Any`

Retrieve a job by job token.

`GET /api/v4/job`

- Flags: read-only
- A step that uses it is safe: yes
