# Driver `gitlab`: CI triggers

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_trigger_pipeline(id: str | int, body: dict[str, typing.Any]) -> Any`

Trigger a pipeline with a token.

`POST /api/v4/projects/{id}/trigger/pipeline`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ref_trigger_pipeline(id: str | int, ref: str, body: dict[str, typing.Any]) -> Any`

Trigger a pipeline with a token.

`POST /api/v4/projects/{id}/ref/{ref}/trigger/pipeline`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_triggers(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all project trigger tokens.

`GET /api/v4/projects/{id}/triggers`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_triggers(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a trigger token.

`POST /api/v4/projects/{id}/triggers`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_triggers_by_trigger_id(id: str | int, trigger_id: int) -> Any`

Retrieve trigger token details.

`GET /api/v4/projects/{id}/triggers/{trigger_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_triggers_by_trigger_id(id: str | int, trigger_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a pipeline trigger token.

`PUT /api/v4/projects/{id}/triggers/{trigger_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_triggers_by_trigger_id(id: str | int, trigger_id: int) -> Any`

Delete a pipeline trigger token.

`DELETE /api/v4/projects/{id}/triggers/{trigger_id}`

- Flags: idempotent
- A step that uses it is safe: yes
