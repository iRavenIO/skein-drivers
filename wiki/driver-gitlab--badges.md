# Driver `gitlab`: Badges

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_badges(id: str, page: int | None = None, per_page: int | None = None, name: str | None = None) -> Any`

List all badges for a group.

`GET /api/v4/groups/{id}/badges`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_badges(id: str, body: dict[str, typing.Any]) -> Any`

Create a badge for a group.

`POST /api/v4/groups/{id}/badges`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_badges_render(id: str, link_url: str, image_url: str) -> Any`

Retrieve a badge preview for a group.

`GET /api/v4/groups/{id}/badges/render`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_badges_by_badge_id(id: str, badge_id: int) -> Any`

Retrieve a badge for a group.

`GET /api/v4/groups/{id}/badges/{badge_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_badges_by_badge_id(id: str, badge_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a badge for a group.

`PUT /api/v4/groups/{id}/badges/{badge_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_badges_by_badge_id(id: str, badge_id: int) -> Any`

Delete a badge from a group.

`DELETE /api/v4/groups/{id}/badges/{badge_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_badges(id: str, page: int | None = None, per_page: int | None = None, name: str | None = None) -> Any`

List all badges for a project.

`GET /api/v4/projects/{id}/badges`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_badges(id: str, body: dict[str, typing.Any]) -> Any`

Create a badge for a project.

`POST /api/v4/projects/{id}/badges`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_badges_render(id: str, link_url: str, image_url: str) -> Any`

Retrieve a badge preview for a project.

`GET /api/v4/projects/{id}/badges/render`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_badges_by_badge_id(id: str, badge_id: int) -> Any`

Retrieve a badge for a project.

`GET /api/v4/projects/{id}/badges/{badge_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_badges_by_badge_id(id: str, badge_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a badge for a project.

`PUT /api/v4/projects/{id}/badges/{badge_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_badges_by_badge_id(id: str, badge_id: int) -> Any`

Delete a badge from a project.

`DELETE /api/v4/projects/{id}/badges/{badge_id}`

- Flags: idempotent
- A step that uses it is safe: yes
