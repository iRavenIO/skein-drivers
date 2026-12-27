# Driver `gitlab`: Freeze periods

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_freeze_periods(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all freeze periods.

`GET /api/v4/projects/{id}/freeze_periods`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_freeze_periods(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a freeze period.

`POST /api/v4/projects/{id}/freeze_periods`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_freeze_periods_by_freeze_period_id(id: str | int, freeze_period_id: int) -> Any`

Retrieve a freeze period.

`GET /api/v4/projects/{id}/freeze_periods/{freeze_period_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_freeze_periods_by_freeze_period_id(id: str | int, freeze_period_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a freeze period.

`PUT /api/v4/projects/{id}/freeze_periods/{freeze_period_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_freeze_periods_by_freeze_period_id(id: str | int, freeze_period_id: int) -> Any`

Delete a freeze period.

`DELETE /api/v4/projects/{id}/freeze_periods/{freeze_period_id}`

- Flags: idempotent
- A step that uses it is safe: yes
