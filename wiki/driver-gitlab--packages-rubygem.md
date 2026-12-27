# Driver `gitlab`: Packages: RubyGem

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_packages_rubygems_by_file_name(id: int | str, file_name: str) -> Any`

Download the spec index file.

`GET /api/v4/projects/{id}/packages/rubygems/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_rubygems_quick_marshal_4_8_by_file_name(id: int | str, file_name: str) -> Any`

Download a gemspec file.

`GET /api/v4/projects/{id}/packages/rubygems/quick/Marshal.4.8/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_rubygems_gems_by_file_name(id: int | str, file_name: str) -> Any`

Download a gem file.

`GET /api/v4/projects/{id}/packages/rubygems/gems/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_packages_rubygems_api_v1_gems_authorize(id: int | str) -> Any`

Authorize a gem upload from workhorse.

`POST /api/v4/projects/{id}/packages/rubygems/api/v1/gems/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_packages_rubygems_api_v1_gems(id: int | str, body: dict[str, typing.Any]) -> Any`

Upload a gem.

`POST /api/v4/projects/{id}/packages/rubygems/api/v1/gems`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_packages_rubygems_api_v1_dependencies(id: int | str, gems: list[str] | None = None) -> Any`

Retrieve dependencies.

`GET /api/v4/projects/{id}/packages/rubygems/api/v1/dependencies`

- Flags: read-only
- A step that uses it is safe: yes
