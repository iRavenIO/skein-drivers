# Driver `gitlab`: Push rules

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_push_rule(id: str) -> Any`

Retrieve the push rules of a group.

`GET /api/v4/groups/{id}/push_rule`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_push_rule(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Add push rules to a group.

`POST /api/v4/groups/{id}/push_rule`

- Flags: neither
- A step that uses it is safe: no

### `put_groups_push_rule(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update push rules of a group.

`PUT /api/v4/groups/{id}/push_rule`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_push_rule(id: str) -> Any`

Delete the push rules of a group.

`DELETE /api/v4/groups/{id}/push_rule`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_push_rule(id: str | int) -> Any`

Retrieve the push rules of a project.

`GET /api/v4/projects/{id}/push_rule`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_push_rule(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Add push rules to a project.

`POST /api/v4/projects/{id}/push_rule`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_push_rule(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update push rules of a project.

`PUT /api/v4/projects/{id}/push_rule`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_push_rule(id: str | int) -> Any`

Delete the push rules of a project.

`DELETE /api/v4/projects/{id}/push_rule`

- Flags: idempotent
- A step that uses it is safe: yes
