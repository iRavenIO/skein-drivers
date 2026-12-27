# Driver `gitlab`: Packages: Conan

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_packages_conan_v2_users_authenticate(id: str | int) -> Any`

Retrieve an authentication token.

`GET /api/v4/projects/{id}/packages/conan/v2/users/authenticate`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v2_users_check_credentials(id: str | int) -> Any`

Verify authentication credentials.

`GET /api/v4/projects/{id}/packages/conan/v2/users/check_credentials`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_by_id_packages_conan_v2_conans_search(id: str | int, q: str, ignorecase: bool | None = None) -> Any`

Search for a Conan package.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_by_id_packages_conan_v2_conans_by_package_name_by_package_version_by_package_username_by_package_channel_search(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

Retrieve package references metadata.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v2_conans_latest(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

Retrieve latest recipe revision.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v2_conans_revisions(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

List all recipe revisions.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_packages_conan_v2_conans_revisions_by_recipe_revision(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str) -> Any`

Delete recipe revision.

`DELETE /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_conan_v2_conans_revisions_files(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str) -> Any`

List all recipe files.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/files`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v2_conans_revisions_files_by_file_name(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, file_name: str) -> Any`

Retrieve a recipe file.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/files/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_conan_v2_conans_revisions_files_by_file_name(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Upload a recipe file.

`PUT /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/files/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_conan_v2_conans_revisions_files_authorize(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, file_name: str) -> Any`

Workhorse authorize the Conan recipe file.

`PUT /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/files/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_conan_v2_conans_revisions_search(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str) -> Any`

Retrieve package references metadata by recipe revision.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v2_conans_revisions_packages_latest(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str) -> Any`

Retrieve latest package revision.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/packages/{conan_package_reference}/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v2_conans_revisions_packages_revisions(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str) -> Any`

List all package revisions.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/packages/{conan_package_reference}/revisions`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_packages_conan_v2_conans_revisions_packages_revisions_by_package_revision(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str) -> Any`

Delete a package revision.

`DELETE /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/packages/{conan_package_reference}/revisions/{package_revision}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_conan_v2_conans_revisions_packages_revisions_files(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str) -> Any`

List all package files.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/packages/{conan_package_reference}/revisions/{package_revision}/files`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v2_conans_revisions_packages_revisions_files_by_file_name(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str, file_name: str) -> Any`

Retrieve a package file.

`GET /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/packages/{conan_package_reference}/revisions/{package_revision}/files/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_conan_v2_conans_revisions_packages_revisions_files_by_file_name(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Upload a package file.

`PUT /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/packages/{conan_package_reference}/revisions/{package_revision}/files/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_conan_v2_conans_revisions_packages_revisions_files_authorize(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str, file_name: str) -> Any`

Workhorse authorize the Conan package file.

`PUT /api/v4/projects/{id}/packages/conan/v2/conans/{package_name}/{package_version}/{package_username}/{package_channel}/revisions/{recipe_revision}/packages/{conan_package_reference}/revisions/{package_revision}/files/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_conan_v1_users_authenticate(id: str | int) -> Any`

Retrieve an authentication token.

`GET /api/v4/projects/{id}/packages/conan/v1/users/authenticate`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v1_users_check_credentials(id: str | int) -> Any`

Verify authentication credentials.

`GET /api/v4/projects/{id}/packages/conan/v1/users/check_credentials`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_by_id_packages_conan_v1_conans_search(id: str | int, q: str, ignorecase: bool | None = None) -> Any`

Search for a Conan package.

`GET /api/v4/projects/{id}/packages/conan/v1/conans/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_by_id_packages_conan_v1_conans_by_package_name_by_package_version_by_package_username_by_package_channel_search(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

Retrieve package references metadata.

`GET /api/v4/projects/{id}/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v1_ping(id: str | int) -> Any`

Verify availability of a Conan repository.

`GET /api/v4/projects/{id}/packages/conan/v1/ping`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v1_conans_packages_by_conan_package_reference(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, conan_package_reference: str) -> Any`

Retrieve a package snapshot.

`GET /api/v4/projects/{id}/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/packages/{conan_package_reference}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v1_conans_by_package_channel(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

Retrieve a recipe snapshot.

`GET /api/v4/projects/{id}/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_packages_conan_v1_conans_by_package_channel(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

Delete a recipe and package.

`DELETE /api/v4/projects/{id}/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_conan_v1_conans_packages_digest(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, conan_package_reference: str) -> Any`

Retrieve a package manifest.

`GET /api/v4/projects/{id}/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/packages/{conan_package_reference}/digest`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v1_conans_digest(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

Retrieve a recipe manifest.

`GET /api/v4/projects/{id}/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/digest`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v1_conans_packages_download_urls(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, conan_package_reference: str) -> Any`

List all package download URLs.

`GET /api/v4/projects/{id}/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/packages/{conan_package_reference}/download_urls`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_conan_v1_conans_download_urls(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

List all recipe download URLs.

`GET /api/v4/projects/{id}/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/download_urls`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_packages_conan_v1_conans_packages_upload_urls(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, conan_package_reference: str) -> Any`

List all package upload URLs.

`POST /api/v4/projects/{id}/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/packages/{conan_package_reference}/upload_urls`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_packages_conan_v1_conans_upload_urls(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

List all recipe upload URLs.

`POST /api/v4/projects/{id}/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/upload_urls`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_packages_conan_v1_files_export_by_file_name(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, file_name: str) -> Any`

Retrieve a recipe file.

`GET /api/v4/projects/{id}/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/export/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_conan_v1_files_export_by_file_name(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Upload a recipe file.

`PUT /api/v4/projects/{id}/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/export/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_conan_v1_files_export_authorize(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, file_name: str) -> Any`

Workhorse authorize the Conan recipe file.

`PUT /api/v4/projects/{id}/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/export/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_conan_v1_files_package_by_file_name(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str, file_name: str) -> Any`

Retrieve a package file.

`GET /api/v4/projects/{id}/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/package/{conan_package_reference}/{package_revision}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_conan_v1_files_package_by_file_name(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Upload a package file.

`PUT /api/v4/projects/{id}/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/package/{conan_package_reference}/{package_revision}/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_conan_v1_files_package_authorize(id: str | int, package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str, file_name: str) -> Any`

Workhorse authorize the Conan package file.

`PUT /api/v4/projects/{id}/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/package/{conan_package_reference}/{package_revision}/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_packages_conan_v1_users_authenticate() -> Any`

Retrieve an authentication token.

`GET /api/v4/packages/conan/v1/users/authenticate`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_conan_v1_users_check_credentials() -> Any`

Verify authentication credentials.

`GET /api/v4/packages/conan/v1/users/check_credentials`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_conan_v1_conans_search(q: str, ignorecase: bool | None = None) -> Any`

Search for a Conan package.

`GET /api/v4/packages/conan/v1/conans/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_conan_v1_conans_by_package_name_by_package_version_by_package_username_by_package_channel_search(package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

Retrieve package references metadata.

`GET /api/v4/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_conan_v1_ping() -> Any`

Verify availability of a Conan repository.

`GET /api/v4/packages/conan/v1/ping`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_conan_v1_conans_packages_by_conan_package_reference(package_name: str, package_version: str, package_username: str, package_channel: str, conan_package_reference: str) -> Any`

Retrieve a package snapshot.

`GET /api/v4/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/packages/{conan_package_reference}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_conan_v1_conans_by_package_channel(package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

Retrieve a recipe snapshot.

`GET /api/v4/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_packages_conan_v1_conans_by_package_channel(package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

Delete a recipe and package.

`DELETE /api/v4/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_packages_conan_v1_conans_packages_digest(package_name: str, package_version: str, package_username: str, package_channel: str, conan_package_reference: str) -> Any`

Retrieve a package manifest.

`GET /api/v4/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/packages/{conan_package_reference}/digest`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_conan_v1_conans_digest(package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

Retrieve a recipe manifest.

`GET /api/v4/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/digest`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_conan_v1_conans_packages_download_urls(package_name: str, package_version: str, package_username: str, package_channel: str, conan_package_reference: str) -> Any`

List all package download URLs.

`GET /api/v4/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/packages/{conan_package_reference}/download_urls`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_conan_v1_conans_download_urls(package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

List all recipe download URLs.

`GET /api/v4/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/download_urls`

- Flags: read-only
- A step that uses it is safe: yes

### `post_packages_conan_v1_conans_packages_upload_urls(package_name: str, package_version: str, package_username: str, package_channel: str, conan_package_reference: str) -> Any`

List all package upload URLs.

`POST /api/v4/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/packages/{conan_package_reference}/upload_urls`

- Flags: neither
- A step that uses it is safe: no

### `post_packages_conan_v1_conans_upload_urls(package_name: str, package_version: str, package_username: str, package_channel: str) -> Any`

List all recipe upload URLs.

`POST /api/v4/packages/conan/v1/conans/{package_name}/{package_version}/{package_username}/{package_channel}/upload_urls`

- Flags: neither
- A step that uses it is safe: no

### `get_packages_conan_v1_files_export_by_file_name(package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, file_name: str) -> Any`

Retrieve a recipe file.

`GET /api/v4/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/export/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_packages_conan_v1_files_export_by_file_name(package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Upload a recipe file.

`PUT /api/v4/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/export/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_packages_conan_v1_files_export_authorize(package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, file_name: str) -> Any`

Workhorse authorize the Conan recipe file.

`PUT /api/v4/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/export/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_packages_conan_v1_files_package_by_file_name(package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str, file_name: str) -> Any`

Retrieve a package file.

`GET /api/v4/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/package/{conan_package_reference}/{package_revision}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_packages_conan_v1_files_package_by_file_name(package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Upload a package file.

`PUT /api/v4/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/package/{conan_package_reference}/{package_revision}/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_packages_conan_v1_files_package_authorize(package_name: str, package_version: str, package_username: str, package_channel: str, recipe_revision: str, conan_package_reference: str, package_revision: str, file_name: str) -> Any`

Workhorse authorize the Conan package file.

`PUT /api/v4/packages/conan/v1/files/{package_name}/{package_version}/{package_username}/{package_channel}/{recipe_revision}/package/{conan_package_reference}/{package_revision}/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes
