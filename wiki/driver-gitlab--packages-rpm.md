# Driver `gitlab`: Packages: RPM

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_packages_rpm_repodata_by_file_name(id: str | int, file_name: str) -> Any`

Download repository metadata files.

`GET /api/v4/projects/{id}/packages/rpm/repodata/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_rpm_by_file_name(id: str | int, package_file_id: int, file_name: str) -> Any`

Download RPM package files.

`GET /api/v4/projects/{id}/packages/rpm/{package_file_id}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_packages_rpm(id: str | int) -> Any`

Upload a RPM package.

`POST /api/v4/projects/{id}/packages/rpm`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_packages_rpm_authorize(id: str | int) -> Any`

Authorize package upload from workhorse.

`POST /api/v4/projects/{id}/packages/rpm/authorize`

- Flags: neither
- A step that uses it is safe: no
