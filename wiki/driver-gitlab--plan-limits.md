# Driver `gitlab`: Plan limits

[All groups](driver-gitlab.md)

## Capabilities

### `get_application_plan_limits(plan_name: str | None = None) -> Any`

Get current plan limits.

`GET /api/v4/application/plan_limits`

- Flags: read-only
- A step that uses it is safe: yes

### `put_application_plan_limits(body: dict[str, typing.Any]) -> Any`

Change plan limits.

`PUT /api/v4/application/plan_limits`

- Flags: idempotent
- A step that uses it is safe: yes
