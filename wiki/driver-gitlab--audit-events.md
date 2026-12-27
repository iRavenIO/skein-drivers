# Driver `gitlab`: Audit events

[All groups](driver-gitlab.md)

## Capabilities

### `get_audit_events(entity_type: str | None = None, entity_id: int | None = None, created_after: str | None = None, created_before: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all instance audit events.

`GET /api/v4/audit_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_audit_events_by_id(id: int) -> Any`

Retrieve an instance audit event.

`GET /api/v4/audit_events/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_audit_events(id: str | int, created_after: str | None = None, created_before: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all group audit events.

`GET /api/v4/groups/{id}/audit_events`

- Flags: read-only
- A step that uses it is safe: yes
