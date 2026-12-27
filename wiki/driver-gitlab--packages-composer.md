# Driver `gitlab`: Packages: Composer

[All groups](driver-gitlab.md)

## Capabilities

### `get_group_packages_composer_packages(id: str | int) -> Any`

Retrieve repository URL templates.

`GET /api/v4/group/{id}/-/packages/composer/packages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_packages_composer_p_by_sha(id: str | int, sha: str) -> Any`

List all packages for a group.

`GET /api/v4/group/{id}/-/packages/composer/p/{sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_packages_composer_p2_by_package_name(id: str | int, package_name: str) -> Any`

Composer v2 packages p2 endpoint for a group's package versions metadata.

`GET /api/v4/group/{id}/-/packages/composer/p2/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_packages_composer_by_package_name(id: str | int, package_name: str) -> Any`

Composer packages endpoint for a group's package versions metadata.

`GET /api/v4/group/{id}/-/packages/composer/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_packages_composer(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create a package.

`POST /api/v4/projects/{id}/packages/composer`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_packages_composer_archives_by_package_name(id: str | int, package_name: str, sha: str) -> Any`

Composer package endpoint to download a package archive.

`GET /api/v4/projects/{id}/packages/composer/archives/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes
