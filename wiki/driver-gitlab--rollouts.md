# Driver `gitlab`: Rollouts

[All groups](driver-gitlab.md)

## Capabilities

### `post_rollouts_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Ingest a rollout workflow event.

`POST /api/v4/rollouts/{id}`

- Flags: neither
- A step that uses it is safe: no
