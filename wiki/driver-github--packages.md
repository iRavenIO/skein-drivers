# Driver `github`: packages

[All groups](driver-github.md)

## Capabilities

### `packages_list_docker_migration_conflicting_packages_for_organization(org: str) -> Any`

Get list of conflicting packages during Docker migration for organization.

`GET /orgs/{org}/docker/conflicts`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_list_packages_for_organization(org: str, package_type: str, visibility: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List packages for an organization.

`GET /orgs/{org}/packages`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_get_package_for_organization(org: str, package_type: str, package_name: str) -> Any`

Get a package for an organization.

`GET /orgs/{org}/packages/{package_type}/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_delete_package_for_org(org: str, package_type: str, package_name: str) -> Any`

Delete a package for an organization.

`DELETE /orgs/{org}/packages/{package_type}/{package_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `packages_restore_package_for_org(org: str, package_type: str, package_name: str, token: str | None = None) -> Any`

Restore a package for an organization.

`POST /orgs/{org}/packages/{package_type}/{package_name}/restore`

- Flags: neither
- A step that uses it is safe: no

### `packages_get_all_package_versions_for_package_owned_by_org(org: str, package_type: str, package_name: str, page: int | None = None, per_page: int | None = None, state: str | None = None) -> Any`

List package versions for a package owned by an organization.

`GET /orgs/{org}/packages/{package_type}/{package_name}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_get_package_version_for_organization(org: str, package_type: str, package_name: str, package_version_id: int) -> Any`

Get a package version for an organization.

`GET /orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_delete_package_version_for_org(org: str, package_type: str, package_name: str, package_version_id: int) -> Any`

Delete package version for an organization.

`DELETE /orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `packages_restore_package_version_for_org(org: str, package_type: str, package_name: str, package_version_id: int) -> Any`

Restore package version for an organization.

`POST /orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}/restore`

- Flags: neither
- A step that uses it is safe: no

### `packages_list_docker_migration_conflicting_packages_for_authenticated_user() -> Any`

Get list of conflicting packages during Docker migration for authenticated-user.

`GET /user/docker/conflicts`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_list_packages_for_authenticated_user(package_type: str, visibility: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List packages for the authenticated user's namespace.

`GET /user/packages`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_get_package_for_authenticated_user(package_type: str, package_name: str) -> Any`

Get a package for the authenticated user.

`GET /user/packages/{package_type}/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_delete_package_for_authenticated_user(package_type: str, package_name: str) -> Any`

Delete a package for the authenticated user.

`DELETE /user/packages/{package_type}/{package_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `packages_restore_package_for_authenticated_user(package_type: str, package_name: str, token: str | None = None) -> Any`

Restore a package for the authenticated user.

`POST /user/packages/{package_type}/{package_name}/restore`

- Flags: neither
- A step that uses it is safe: no

### `packages_get_all_package_versions_for_package_owned_by_authenticated_user(package_type: str, package_name: str, page: int | None = None, per_page: int | None = None, state: str | None = None) -> Any`

List package versions for a package owned by the authenticated user.

`GET /user/packages/{package_type}/{package_name}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_get_package_version_for_authenticated_user(package_type: str, package_name: str, package_version_id: int) -> Any`

Get a package version for the authenticated user.

`GET /user/packages/{package_type}/{package_name}/versions/{package_version_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_delete_package_version_for_authenticated_user(package_type: str, package_name: str, package_version_id: int) -> Any`

Delete a package version for the authenticated user.

`DELETE /user/packages/{package_type}/{package_name}/versions/{package_version_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `packages_restore_package_version_for_authenticated_user(package_type: str, package_name: str, package_version_id: int) -> Any`

Restore a package version for the authenticated user.

`POST /user/packages/{package_type}/{package_name}/versions/{package_version_id}/restore`

- Flags: neither
- A step that uses it is safe: no

### `packages_list_docker_migration_conflicting_packages_for_user(username: str) -> Any`

Get list of conflicting packages during Docker migration for user.

`GET /users/{username}/docker/conflicts`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_list_packages_for_user(username: str, package_type: str, visibility: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List packages for a user.

`GET /users/{username}/packages`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_get_package_for_user(username: str, package_type: str, package_name: str) -> Any`

Get a package for a user.

`GET /users/{username}/packages/{package_type}/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_delete_package_for_user(username: str, package_type: str, package_name: str) -> Any`

Delete a package for a user.

`DELETE /users/{username}/packages/{package_type}/{package_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `packages_restore_package_for_user(username: str, package_type: str, package_name: str, token: str | None = None) -> Any`

Restore a package for a user.

`POST /users/{username}/packages/{package_type}/{package_name}/restore`

- Flags: neither
- A step that uses it is safe: no

### `packages_get_all_package_versions_for_package_owned_by_user(username: str, package_type: str, package_name: str) -> Any`

List package versions for a package owned by a user.

`GET /users/{username}/packages/{package_type}/{package_name}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_get_package_version_for_user(username: str, package_type: str, package_name: str, package_version_id: int) -> Any`

Get a package version for a user.

`GET /users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `packages_delete_package_version_for_user(username: str, package_type: str, package_name: str, package_version_id: int) -> Any`

Delete package version for a user.

`DELETE /users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `packages_restore_package_version_for_user(username: str, package_type: str, package_name: str, package_version_id: int) -> Any`

Restore package version for a user.

`POST /users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}/restore`

- Flags: neither
- A step that uses it is safe: no
