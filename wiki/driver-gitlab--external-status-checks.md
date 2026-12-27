# Driver `gitlab`: External status checks

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_external_status_checks(id: str | int, body: dict[str, typing.Any]) -> Any`

Create external status check service.

`POST /api/v4/projects/{id}/external_status_checks`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_external_status_checks(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

Retrieve project external status check services.

`GET /api/v4/projects/{id}/external_status_checks`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_external_status_checks_by_check_id(id: str | int, check_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update external status check service.

`PUT /api/v4/projects/{id}/external_status_checks/{check_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_external_status_checks_by_check_id(id: str | int, check_id: int) -> Any`

Delete external status check service.

`DELETE /api/v4/projects/{id}/external_status_checks/{check_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_merge_requests_status_check_responses(id: str, merge_request_iid: int, body: dict[str, typing.Any]) -> Any`

Update status of an external status check.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/status_check_responses`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_status_checks(id: str | int, merge_request_iid: int) -> Any`

List all status checks for a merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/status_checks`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_status_checks_retry(id: str, merge_request_iid: int, external_status_check_id: int) -> Any`

Retry failed status check for a merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/status_checks/{external_status_check_id}/retry`

- Flags: neither
- A step that uses it is safe: no
