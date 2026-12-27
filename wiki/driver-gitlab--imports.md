# Driver `gitlab`: Imports

[All groups](driver-gitlab.md)

## Capabilities

### `post_import_github_gists(body: dict[str, typing.Any]) -> Any`

Import GitHub gists into GitLab snippets.

`POST /api/v4/import/github/gists`

- Flags: neither
- A step that uses it is safe: no

### `post_bulk_imports(body: dict[str, typing.Any]) -> Any`

Start a group or project migration.

`POST /api/v4/bulk_imports`

- Flags: neither
- A step that uses it is safe: no

### `get_bulk_imports(page: int | None = None, per_page: int | None = None, sort: str | None = None, status: str | None = None) -> Any`

List all group or project migrations.

`GET /api/v4/bulk_imports`

- Flags: read-only
- A step that uses it is safe: yes

### `get_bulk_imports_entities(page: int | None = None, per_page: int | None = None, sort: str | None = None, status: str | None = None) -> Any`

List all group or project migration entities.

`GET /api/v4/bulk_imports/entities`

- Flags: read-only
- A step that uses it is safe: yes

### `get_bulk_imports_by_import_id(import_id: int) -> Any`

Retrieve a group or project migration.

`GET /api/v4/bulk_imports/{import_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_bulk_imports_by_import_id_entities(import_id: int, status: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all group or project migration entities.

`GET /api/v4/bulk_imports/{import_id}/entities`

- Flags: read-only
- A step that uses it is safe: yes

### `get_bulk_imports_entities_by_entity_id(import_id: int, entity_id: int) -> Any`

Retrieve a group or project migration entity.

`GET /api/v4/bulk_imports/{import_id}/entities/{entity_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_bulk_imports_entities_failures(import_id: int, entity_id: int) -> Any`

List all failed import records for a migration entity.

`GET /api/v4/bulk_imports/{import_id}/entities/{entity_id}/failures`

- Flags: read-only
- A step that uses it is safe: yes

### `post_bulk_imports_cancel(import_id: int) -> Any`

Cancel a migration.

`POST /api/v4/bulk_imports/{import_id}/cancel`

- Flags: neither
- A step that uses it is safe: no
