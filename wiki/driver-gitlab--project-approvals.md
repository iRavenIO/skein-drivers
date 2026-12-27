# Driver `gitlab`: Project approvals

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_approvals(id: str | int) -> Any`

Retrieve approval configuration for a project.

`GET /api/v4/projects/{id}/approvals`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_approvals(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create or update approval configuration for a project.

`POST /api/v4/projects/{id}/approvals`

- Flags: neither
- A step that uses it is safe: no
