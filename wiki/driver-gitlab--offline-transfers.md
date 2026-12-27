# Driver `gitlab`: Offline transfers

[All groups](driver-gitlab.md)

## Capabilities

### `post_offline_exports(body: dict[str, typing.Any]) -> Any`

Start a new offline transfer export.

`POST /api/v4/offline_exports`

- Flags: neither
- A step that uses it is safe: no

### `get_offline_exports(page: int | None = None, per_page: int | None = None, sort: str | None = None, status: str | None = None) -> Any`

List all offline transfer exports.

`GET /api/v4/offline_exports`

- Flags: read-only
- A step that uses it is safe: yes

### `post_offline_exports_cancel(id: int) -> Any`

Cancel an offline transfer export.

`POST /api/v4/offline_exports/{id}/cancel`

- Flags: neither
- A step that uses it is safe: no

### `get_offline_exports_by_id(id: int) -> Any`

Get offline transfer export details.

`GET /api/v4/offline_exports/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_offline_imports(body: dict[str, typing.Any]) -> Any`

Start a new offline transfer import.

`POST /api/v4/offline_imports`

- Flags: neither
- A step that uses it is safe: no

### `get_offline_imports(page: int | None = None, per_page: int | None = None, sort: str | None = None, status: str | None = None) -> Any`

List all offline transfer imports.

`GET /api/v4/offline_imports`

- Flags: read-only
- A step that uses it is safe: yes
