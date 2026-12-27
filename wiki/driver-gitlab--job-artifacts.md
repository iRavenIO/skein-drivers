# Driver `gitlab`: Job artifacts

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_jobs_artifacts_download(id: str | int, ref_name: str, job: str, job_token: str | None = None, search_recent_successful_pipelines: bool | None = None, download_mode: str | None = None) -> Any`

Retrieve job artifacts.

`GET /api/v4/projects/{id}/jobs/artifacts/{ref_name}/download`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_jobs_artifacts_raw_by_artifact_path(id: str | int, ref_name: str, artifact_path: str, job: str, job_token: str | None = None, search_recent_successful_pipelines: bool | None = None) -> Any`

Download a specific file from artifacts archive from a ref.

`GET /api/v4/projects/{id}/jobs/artifacts/{ref_name}/raw/{artifact_path}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_jobs_artifacts(id: str | int, job_id: int, file_type: str | None = None, job_token: str | None = None, download_mode: str | None = None) -> Any`

Download an artifact from a job.

`GET /api/v4/projects/{id}/jobs/{job_id}/artifacts`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_jobs_artifacts(id: str | int, job_id: int) -> Any`

Delete job artifacts.

`DELETE /api/v4/projects/{id}/jobs/{job_id}/artifacts`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_jobs_artifacts_tree(id: str | int, job_id: int, path: str | None = None, recursive: bool | None = None, job_token: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all files in an artifacts archive.

`GET /api/v4/projects/{id}/jobs/{job_id}/artifacts/tree`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_jobs_artifacts_by_artifact_path(id: str | int, job_id: int, artifact_path: str, job_token: str | None = None) -> Any`

Download a specific file from artifacts archive.

`GET /api/v4/projects/{id}/jobs/{job_id}/artifacts/{artifact_path}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_jobs_artifacts_keep(id: str | int, job_id: int) -> Any`

Retain job artifacts.

`POST /api/v4/projects/{id}/jobs/{job_id}/artifacts/keep`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_artifacts(id: str | int) -> Any`

Delete all job artifacts in a project.

`DELETE /api/v4/projects/{id}/artifacts`

- Flags: idempotent
- A step that uses it is safe: yes
