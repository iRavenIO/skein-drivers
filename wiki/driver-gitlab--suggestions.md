# Driver `gitlab`: Suggestions

[All groups](driver-gitlab.md)

## Capabilities

### `put_suggestions_apply(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Apply a suggestion to a merge request.

`PUT /api/v4/suggestions/{id}/apply`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_suggestions_batch_apply(body: dict[str, typing.Any]) -> Any`

Apply multiple suggestions to a merge request.

`PUT /api/v4/suggestions/batch_apply`

- Flags: idempotent
- A step that uses it is safe: yes
