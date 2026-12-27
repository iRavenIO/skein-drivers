# Driver `gitlab`: Project mirrors

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_mirror_pull(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Start the pull mirroring process for a project.

`POST /api/v4/projects/{id}/mirror/pull`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_mirror_pull(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update project pull mirroring settings.

`PUT /api/v4/projects/{id}/mirror/pull`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_mirror_pull(id: str | int) -> Any`

Retrieve project pull mirror details.

`GET /api/v4/projects/{id}/mirror/pull`

- Flags: read-only
- A step that uses it is safe: yes
