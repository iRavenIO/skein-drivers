# Driver `gitlab`: Project snapshots

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_snapshot(id: str | int, wiki: bool | None = None) -> Any`

Download snapshot of a Git repository.

`GET /api/v4/projects/{id}/snapshot`

- Flags: read-only
- A step that uses it is safe: yes
