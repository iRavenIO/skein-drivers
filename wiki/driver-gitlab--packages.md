# Driver `gitlab`: Packages

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_packages(id: str | int, page: int | None = None, per_page: int | None = None, order_by: str | None = None, sort: str | None = None, package_type: str | None = None, package_name: str | None = None, package_version: str | None = None, include_versionless: bool | None = None, status: str | None = None) -> Any`

List all packages for a project.

`GET /api/v4/projects/{id}/packages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_by_package_id(id: str | int, package_id: int) -> Any`

Retrieve a project package.

`GET /api/v4/projects/{id}/packages/{package_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_packages_by_package_id(id: str | int, package_id: int) -> Any`

Delete a project package.

`DELETE /api/v4/projects/{id}/packages/{package_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_pipelines(id: str | int, package_id: int, page: int | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

List all package pipelines.

`GET /api/v4/projects/{id}/packages/{package_id}/pipelines`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_package_files(id: str | int, package_id: int, page: int | None = None, per_page: int | None = None, order_by: str | None = None, sort: str | None = None) -> Any`

List all package files.

`GET /api/v4/projects/{id}/packages/{package_id}/package_files`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_packages_package_files_by_package_file_id(id: str | int, package_id: int, package_file_id: int) -> Any`

Delete a package file.

`DELETE /api/v4/projects/{id}/packages/{package_id}/package_files/{package_file_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_package_files_download(id: str | int, package_id: int, package_file_id: int, download_mode: str | None = None) -> Any`

Download a package file.

`GET /api/v4/projects/{id}/packages/{package_id}/package_files/{package_file_id}/download`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_maven_by_file_name(path: str, file_name: str) -> Any`

Download the maven package file for the instance.

`GET /api/v4/packages/maven/{path}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_maven_by_file_name(id: str | int, path: str, file_name: str) -> Any`

Download the maven package file for a group.

`GET /api/v4/groups/{id}/-/packages/maven/{path}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_maven_by_file_name(id: str | int, path: str, file_name: str) -> Any`

Download the maven package file for a project.

`GET /api/v4/projects/{id}/packages/maven/{path}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_maven_by_file_name(id: str | int, path: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Upload the maven package file.

`PUT /api/v4/projects/{id}/packages/maven/{path}/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_maven_authorize(id: str | int, path: str, file_name: str) -> Any`

Workhorse authorize the maven package file upload.

`PUT /api/v4/projects/{id}/packages/maven/{path}/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_packages(id: str | int, exclude_subgroups: bool | None = None, page: int | None = None, per_page: int | None = None, order_by: str | None = None, sort: str | None = None, package_type: str | None = None, package_name: str | None = None, package_version: str | None = None, include_versionless: bool | None = None, status: str | None = None) -> Any`

List all packages for a group.

`GET /api/v4/groups/{id}/packages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_go_v_list(id: str | int, module_name: str) -> Any`

List.

`GET /api/v4/projects/{id}/packages/go/{module_name}/@v/list`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_go_v_by_module_version_info(id: str | int, module_name: str, module_version: str) -> Any`

Version metadata.

`GET /api/v4/projects/{id}/packages/go/{module_name}/@v/{module_version}.info`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_go_v_by_module_version_mod(id: str | int, module_name: str, module_version: str) -> Any`

Download module file.

`GET /api/v4/projects/{id}/packages/go/{module_name}/@v/{module_version}.mod`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_go_v_by_module_version_zip(id: str | int, module_name: str, module_version: str) -> Any`

Download module source.

`GET /api/v4/projects/{id}/packages/go/{module_name}/@v/{module_version}.zip`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_by_id_packages_generic_by_package_name_by_package_version_by_file_name_authorize(id: str | int, package_name: str, package_version: str, file_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Workhorse authorize generic package file.

`PUT /api/v4/projects/{id}/packages/generic/{package_name}/{package_version}/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_by_id_packages_generic_by_package_name_by_package_version_by_path_by_file_name_authorize(id: str | int, package_name: str, package_version: str, path: str, file_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Workhorse authorize generic package file.

`PUT /api/v4/projects/{id}/packages/generic/{package_name}/{package_version}/{path}/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_by_id_packages_generic_by_package_name_by_package_version_by_file_name(id: str | int, package_name: str, package_version: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Upload package file.

`PUT /api/v4/projects/{id}/packages/generic/{package_name}/{package_version}/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_by_id_packages_generic_by_package_name_by_package_version_by_file_name(id: str | int, package_name: str, package_version: str, file_name: str, download_mode: str | None = None) -> Any`

Download package file.

`GET /api/v4/projects/{id}/packages/generic/{package_name}/{package_version}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_by_id_packages_generic_by_package_name_by_package_version_by_path_by_file_name(id: str | int, package_name: str, package_version: str, path: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Upload package file.

`PUT /api/v4/projects/{id}/packages/generic/{package_name}/{package_version}/{path}/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_by_id_packages_generic_by_package_name_by_package_version_by_path_by_file_name(id: str | int, package_name: str, package_version: str, path: str, file_name: str, download_mode: str | None = None) -> Any`

Download package file.

`GET /api/v4/projects/{id}/packages/generic/{package_name}/{package_version}/{path}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes
