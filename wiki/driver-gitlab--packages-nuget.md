# Driver `gitlab`: Packages: NuGet

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_packages_nuget_index(id: str | int) -> Any`

The NuGet V3 Feed Service Index.

`GET /api/v4/projects/{id}/packages/nuget/index`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_nuget_symbolfiles_by_same_file_name(id: str | int, file_name: str, signature: str, same_file_name: str, symbolchecksum: str) -> Any`

The NuGet Symbol File Download Endpoint.

`GET /api/v4/projects/{id}/packages/nuget/symbolfiles/{file_name}/{signature}/{same_file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_nuget_v2(id: str | int) -> Any`

The NuGet V2 Feed Service Index.

`GET /api/v4/projects/{id}/packages/nuget/v2`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_nuget_v2(id: str | int, body: dict[str, typing.Any]) -> Any`

Upload a NuGet v2 package file for a project.

`PUT /api/v4/projects/{id}/packages/nuget/v2`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_nuget_v2_metadata(id: str | int) -> Any`

The NuGet V2 Feed Package $metadata endpoint.

`GET /api/v4/projects/{id}/packages/nuget/v2/$metadata`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_nuget_metadata_index(id: str | int, package_name: str) -> Any`

The NuGet Metadata Service - Package name level.

`GET /api/v4/projects/{id}/packages/nuget/metadata/{package_name}/index`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_nuget_metadata_by_package_version(id: str | int, package_name: str, package_version: str) -> Any`

The NuGet Metadata Service - Package name and version level.

`GET /api/v4/projects/{id}/packages/nuget/metadata/{package_name}/{package_version}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_nuget_query(id: str | int, q: str | None = None, skip: int | None = None, take: int | None = None, prerelease: bool | None = None) -> Any`

The NuGet Search Service.

`GET /api/v4/projects/{id}/packages/nuget/query`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_nuget_download_index(id: str | int, package_name: str) -> Any`

The NuGet Content Service - index request.

`GET /api/v4/projects/{id}/packages/nuget/download/{package_name}/index`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_nuget_download_by_package_filename(id: str | int, package_name: str, package_version: str, package_filename: str) -> Any`

The NuGet Content Service - content request.

`GET /api/v4/projects/{id}/packages/nuget/download/{package_name}/{package_version}/{package_filename}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_nuget(id: str | int, body: dict[str, typing.Any]) -> Any`

Upload a NuGet v3 package file for a project.

`PUT /api/v4/projects/{id}/packages/nuget`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_nuget_authorize(id: str | int) -> Any`

The NuGet Package Authorize endpoint.

`PUT /api/v4/projects/{id}/packages/nuget/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_nuget_symbolpackage(id: str | int, body: dict[str, typing.Any]) -> Any`

Upload a NuGet symbol package file.

`PUT /api/v4/projects/{id}/packages/nuget/symbolpackage`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_nuget_symbolpackage_authorize(id: str | int) -> Any`

The NuGet Symbol Package Authorize endpoint.

`PUT /api/v4/projects/{id}/packages/nuget/symbolpackage/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_packages_nuget_by_package_version(id: str | int, package_name: str, package_version: str) -> Any`

The NuGet Package Delete endpoint.

`DELETE /api/v4/projects/{id}/packages/nuget/{package_name}/{package_version}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_nuget_v2_authorize(id: str | int) -> Any`

The NuGet V2 Feed Package Authorize endpoint.

`PUT /api/v4/projects/{id}/packages/nuget/v2/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_nuget_v2_find_packages_by_id(project_id: str | int, id: str) -> Any`

The NuGet V2 Feed Find Packages by ID endpoint.

`GET /api/v4/projects/{project_id}/packages/nuget/v2/FindPackagesById()`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_nuget_v2_packages(project_id: str | int, filter: str) -> Any`

The NuGet V2 Feed Enumerate Packages endpoint.

`GET /api/v4/projects/{project_id}/packages/nuget/v2/Packages()`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_nuget_v2_packages_id_by_package_name_version_by_package_version(project_id: str | int, package_name: str, package_version: str) -> Any`

The NuGet V2 Feed Single Package Metadata endpoint.

`GET /api/v4/projects/{project_id}/packages/nuget/v2/Packages(Id='{package_name}',Version='{package_version}')`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_nuget_index(id: int | str) -> Any`

The NuGet V3 Feed Service Index.

`GET /api/v4/groups/{id}/-/packages/nuget/index`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_nuget_symbolfiles_by_same_file_name(id: int | str, file_name: str, signature: str, same_file_name: str, symbolchecksum: str) -> Any`

The NuGet Symbol File Download Endpoint.

`GET /api/v4/groups/{id}/-/packages/nuget/symbolfiles/{file_name}/{signature}/{same_file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_nuget_v2(id: int | str) -> Any`

The NuGet V2 Feed Service Index.

`GET /api/v4/groups/{id}/-/packages/nuget/v2`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_nuget_v2_metadata(id: int | str) -> Any`

The NuGet V2 Feed Package $metadata endpoint.

`GET /api/v4/groups/{id}/-/packages/nuget/v2/$metadata`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_nuget_metadata_index(id: int | str, package_name: str) -> Any`

The NuGet Metadata Service - Package name level.

`GET /api/v4/groups/{id}/-/packages/nuget/metadata/{package_name}/index`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_nuget_metadata_by_package_version(id: int | str, package_name: str, package_version: str) -> Any`

The NuGet Metadata Service - Package name and version level.

`GET /api/v4/groups/{id}/-/packages/nuget/metadata/{package_name}/{package_version}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_nuget_query(id: int | str, q: str | None = None, skip: int | None = None, take: int | None = None, prerelease: bool | None = None) -> Any`

The NuGet Search Service.

`GET /api/v4/groups/{id}/-/packages/nuget/query`

- Flags: read-only
- A step that uses it is safe: yes
