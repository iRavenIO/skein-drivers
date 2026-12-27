# Driver `gitlab`: Merge trains

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_merge_trains(id: str | int, scope: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all merge trains for a project.

`GET /api/v4/projects/{id}/merge_trains`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_trains_by_target_branch(id: str | int, target_branch: str, scope: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all merge requests in a merge train.

`GET /api/v4/projects/{id}/merge_trains/{target_branch}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_trains_merge_requests_by_merge_request_iid(id: str | int, merge_request_iid: int) -> Any`

Retrieve merge train status.

`GET /api/v4/projects/{id}/merge_trains/merge_requests/{merge_request_iid}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_trains_merge_requests_by_merge_request_iid(id: str | int, merge_request_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Add a merge request to a merge train.

`POST /api/v4/projects/{id}/merge_trains/merge_requests/{merge_request_iid}`

- Flags: neither
- A step that uses it is safe: no
