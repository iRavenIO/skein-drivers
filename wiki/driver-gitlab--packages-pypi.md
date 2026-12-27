# Driver `gitlab`: Packages: PyPi

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_packages_pypi_files_by_file_identifier(id: int | str, sha256: str, file_identifier: str) -> Any`

Download a package file from a group.

`GET /api/v4/groups/{id}/-/packages/pypi/files/{sha256}/{file_identifier}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_pypi_simple(id: int | str) -> Any`

List all packages for a group.

`GET /api/v4/groups/{id}/-/packages/pypi/simple`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_pypi_simple_by_package_name(id: int | str, package_name: str) -> Any`

The PyPi Simple Group Package Endpoint.

`GET /api/v4/groups/{id}/-/packages/pypi/simple/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_pypi_files_by_file_identifier(id: str | int, sha256: str, file_identifier: str) -> Any`

The PyPi package download endpoint.

`GET /api/v4/projects/{id}/packages/pypi/files/{sha256}/{file_identifier}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_pypi_simple(id: str | int) -> Any`

List all packages for a project.

`GET /api/v4/projects/{id}/packages/pypi/simple`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_pypi_simple_by_package_name(id: str | int, package_name: str) -> Any`

The PyPi Simple Project Package Endpoint.

`GET /api/v4/projects/{id}/packages/pypi/simple/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_packages_pypi(id: str | int, body: dict[str, typing.Any]) -> Any`

Upload a package.

`POST /api/v4/projects/{id}/packages/pypi`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_packages_pypi_authorize(id: str | int) -> Any`

Authorize the PyPi package upload from workhorse.

`POST /api/v4/projects/{id}/packages/pypi/authorize`

- Flags: neither
- A step that uses it is safe: no
