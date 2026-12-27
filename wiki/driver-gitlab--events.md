# Driver `gitlab`: Events

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_events(id: str | int, action: str | None = None, target_type: str | None = None, before: str | None = None, after: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all visible events for a project.

`GET /api/v4/projects/{id}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_events(scope: str | None = None, page: int | None = None, per_page: int | None = None, action: str | None = None, target_type: str | None = None, before: str | None = None, after: str | None = None, sort: str | None = None) -> Any`

List all events.

`GET /api/v4/events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_events(id: str, page: int | None = None, per_page: int | None = None, action: str | None = None, target_type: str | None = None, before: str | None = None, after: str | None = None, sort: str | None = None) -> Any`

Retrieve contribution events for a user.

`GET /api/v4/users/{id}/events`

- Flags: read-only
- A step that uses it is safe: yes
