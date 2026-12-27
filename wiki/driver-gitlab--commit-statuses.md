# Driver `gitlab`: Commit statuses

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_repository_commits_statuses(id: str | int, sha: str, ref: str | None = None, stage: str | None = None, name: str | None = None, pipeline_id: int | None = None, all: bool | None = None, order_by: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all commit statuses.

`GET /api/v4/projects/{id}/repository/commits/{sha}/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_statuses_by_sha(id: str | int, sha: str, body: dict[str, typing.Any]) -> Any`

Create or update a commit pipeline status.

`POST /api/v4/projects/{id}/statuses/{sha}`

- Flags: neither
- A step that uses it is safe: no
