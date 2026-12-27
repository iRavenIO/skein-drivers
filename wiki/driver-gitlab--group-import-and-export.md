# Driver `gitlab`: Group import and export

[All groups](driver-gitlab.md)

## Capabilities

### `post_groups_import_authorize() -> Any`

Workhorse authorize the group import upload.

`POST /api/v4/groups/import/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_import(body: dict[str, typing.Any]) -> Any`

Create a group import.

`POST /api/v4/groups/import`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_export_download(id: str) -> Any`

Retrieve a group export download.

`GET /api/v4/groups/{id}/export/download`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_export(id: str) -> Any`

Create a group export.

`POST /api/v4/groups/{id}/export`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_export_relations(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Schedule a relations export for a group.

`POST /api/v4/groups/{id}/export_relations`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_export_relations_download(id: str, relation: str, batched: bool | None = None, batch_number: int | None = None) -> Any`

Download a relations export for a group.

`GET /api/v4/groups/{id}/export_relations/download`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_export_relations_status(id: str, relation: str | None = None) -> Any`

Retrieve the status of an relations export for a group.

`GET /api/v4/groups/{id}/export_relations/status`

- Flags: read-only
- A step that uses it is safe: yes
