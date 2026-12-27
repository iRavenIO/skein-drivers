# Driver `gitlab`: Dependency management

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_dependency_list_exports(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create a dependency list export.

`POST /api/v4/projects/{id}/dependency_list_exports`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_dependency_list_exports(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create a dependency list export.

`POST /api/v4/groups/{id}/dependency_list_exports`

- Flags: neither
- A step that uses it is safe: no

### `post_pipelines_dependency_list_exports(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create a dependency list export.

`POST /api/v4/pipelines/{id}/dependency_list_exports`

- Flags: neither
- A step that uses it is safe: no

### `get_dependency_list_exports_by_export_id(export_id: int | str) -> Any`

Retrieve a single dependency list export.

`GET /api/v4/dependency_list_exports/{export_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_dependency_list_exports_download(export_id: int | str) -> Any`

Download dependency list export.

`GET /api/v4/dependency_list_exports/{export_id}/download`

- Flags: read-only
- A step that uses it is safe: yes

### `get_occurrences_vulnerabilities(id: str) -> Any`

Get vulnerabilities.

`GET /api/v4/occurrences/vulnerabilities`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_dependencies(id: str | int, package_manager: list[str] | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all project dependencies.

`GET /api/v4/projects/{id}/dependencies`

- Flags: read-only
- A step that uses it is safe: yes
