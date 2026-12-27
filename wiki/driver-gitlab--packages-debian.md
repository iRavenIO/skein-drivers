# Driver `gitlab`: Packages: Debian

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_debian_distributions(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a Debian project distribution.

`POST /api/v4/projects/{id}/debian_distributions`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_debian_distributions(id: str | int, page: int | None = None, per_page: int | None = None, codename: str | None = None, suite: str | None = None, origin: str | None = None, label: str | None = None, version: str | None = None, description: str | None = None, valid_time_duration_seconds: int | None = None, components: list[str] | None = None, architectures: list[str] | None = None) -> Any`

List all Debian project distributions.

`GET /api/v4/projects/{id}/debian_distributions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_debian_distributions_by_codename(id: str | int, codename: str) -> Any`

Retrieve a Debian project distribution.

`GET /api/v4/projects/{id}/debian_distributions/{codename}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_debian_distributions_by_codename(id: str | int, codename: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a Debian project distribution.

`PUT /api/v4/projects/{id}/debian_distributions/{codename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_debian_distributions_by_codename(id: str | int, codename: str, suite: str | None = None, origin: str | None = None, label: str | None = None, version: str | None = None, description: str | None = None, valid_time_duration_seconds: int | None = None, components: list[str] | None = None, architectures: list[str] | None = None) -> Any`

Delete a Debian project distribution.

`DELETE /api/v4/projects/{id}/debian_distributions/{codename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_debian_distributions_key_asc(id: str | int, codename: str) -> Any`

Retrieve a Debian project distribution key.

`GET /api/v4/projects/{id}/debian_distributions/{codename}/key.asc`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_debian_distributions(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a Debian group distribution.

`POST /api/v4/groups/{id}/-/debian_distributions`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_debian_distributions(id: str | int, page: int | None = None, per_page: int | None = None, codename: str | None = None, suite: str | None = None, origin: str | None = None, label: str | None = None, version: str | None = None, description: str | None = None, valid_time_duration_seconds: int | None = None, components: list[str] | None = None, architectures: list[str] | None = None) -> Any`

List all Debian group distributions.

`GET /api/v4/groups/{id}/-/debian_distributions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_debian_distributions_by_codename(id: str | int, codename: str) -> Any`

Retrieve a Debian group distribution.

`GET /api/v4/groups/{id}/-/debian_distributions/{codename}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_debian_distributions_by_codename(id: str | int, codename: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a Debian group distribution.

`PUT /api/v4/groups/{id}/-/debian_distributions/{codename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_debian_distributions_by_codename(id: str | int, codename: str, suite: str | None = None, origin: str | None = None, label: str | None = None, version: str | None = None, description: str | None = None, valid_time_duration_seconds: int | None = None, components: list[str] | None = None, architectures: list[str] | None = None) -> Any`

Delete a Debian group distribution.

`DELETE /api/v4/groups/{id}/-/debian_distributions/{codename}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_debian_distributions_key_asc(id: str | int, codename: str) -> Any`

Retrieve a Debian group distribution key.

`GET /api/v4/groups/{id}/-/debian_distributions/{codename}/key.asc`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_debian_dists_release_gpg(id: str | int, distribution: str) -> Any`

The Release file signature.

`GET /api/v4/groups/{id}/-/packages/debian/dists/{distribution}/Release.gpg`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_debian_dists_release(id: str | int, distribution: str) -> Any`

The unsigned Release file.

`GET /api/v4/groups/{id}/-/packages/debian/dists/{distribution}/Release`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_debian_dists_in_release(id: str | int, distribution: str) -> Any`

The signed Release file.

`GET /api/v4/groups/{id}/-/packages/debian/dists/{distribution}/InRelease`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_debian_dists_debian_installer_binary_packages(id: str | int, distribution: str, component: str, architecture: str) -> Any`

The installer (udeb) binary files index.

`GET /api/v4/groups/{id}/-/packages/debian/dists/{distribution}/{component}/debian-installer/binary-{architecture}/Packages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_debian_dists_debian_installer_binary_by_hash_sha256_by_file_sha256(id: str | int, distribution: str, component: str, architecture: str, file_sha256: str) -> Any`

The installer (udeb) binary files index by hash.

`GET /api/v4/groups/{id}/-/packages/debian/dists/{distribution}/{component}/debian-installer/binary-{architecture}/by-hash/SHA256/{file_sha256}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_debian_dists_source_sources(id: str | int, distribution: str, component: str) -> Any`

The source files index.

`GET /api/v4/groups/{id}/-/packages/debian/dists/{distribution}/{component}/source/Sources`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_debian_dists_source_by_hash_sha256_by_file_sha256(id: str | int, distribution: str, component: str, file_sha256: str) -> Any`

The source files index by hash.

`GET /api/v4/groups/{id}/-/packages/debian/dists/{distribution}/{component}/source/by-hash/SHA256/{file_sha256}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_debian_dists_binary_packages(id: str | int, distribution: str, component: str, architecture: str) -> Any`

The binary files index.

`GET /api/v4/groups/{id}/-/packages/debian/dists/{distribution}/{component}/binary-{architecture}/Packages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_debian_dists_binary_by_hash_sha256_by_file_sha256(id: str | int, distribution: str, component: str, architecture: str, file_sha256: str) -> Any`

The binary files index by hash.

`GET /api/v4/groups/{id}/-/packages/debian/dists/{distribution}/{component}/binary-{architecture}/by-hash/SHA256/{file_sha256}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_debian_pool_by_file_name(id: str | int, distribution: str, project_id: int, letter: str, package_name: str, package_version: str, file_name: str) -> Any`

Download Debian package.

`GET /api/v4/groups/{id}/-/packages/debian/pool/{distribution}/{project_id}/{letter}/{package_name}/{package_version}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_debian_dists_release_gpg(id: str | int, distribution: str) -> Any`

The Release file signature.

`GET /api/v4/projects/{id}/packages/debian/dists/{distribution}/Release.gpg`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_debian_dists_release(id: str | int, distribution: str) -> Any`

The unsigned Release file.

`GET /api/v4/projects/{id}/packages/debian/dists/{distribution}/Release`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_debian_dists_in_release(id: str | int, distribution: str) -> Any`

The signed Release file.

`GET /api/v4/projects/{id}/packages/debian/dists/{distribution}/InRelease`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_debian_dists_debian_installer_binary_packages(id: str | int, distribution: str, component: str, architecture: str) -> Any`

The installer (udeb) binary files index.

`GET /api/v4/projects/{id}/packages/debian/dists/{distribution}/{component}/debian-installer/binary-{architecture}/Packages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_debian_dists_debian_installer_binary_by_hash_sha256_by_file_sha256(id: str | int, distribution: str, component: str, architecture: str, file_sha256: str) -> Any`

The installer (udeb) binary files index by hash.

`GET /api/v4/projects/{id}/packages/debian/dists/{distribution}/{component}/debian-installer/binary-{architecture}/by-hash/SHA256/{file_sha256}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_debian_dists_source_sources(id: str | int, distribution: str, component: str) -> Any`

The source files index.

`GET /api/v4/projects/{id}/packages/debian/dists/{distribution}/{component}/source/Sources`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_debian_dists_source_by_hash_sha256_by_file_sha256(id: str | int, distribution: str, component: str, file_sha256: str) -> Any`

The source files index by hash.

`GET /api/v4/projects/{id}/packages/debian/dists/{distribution}/{component}/source/by-hash/SHA256/{file_sha256}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_debian_dists_binary_packages(id: str | int, distribution: str, component: str, architecture: str) -> Any`

The binary files index.

`GET /api/v4/projects/{id}/packages/debian/dists/{distribution}/{component}/binary-{architecture}/Packages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_debian_dists_binary_by_hash_sha256_by_file_sha256(id: str | int, distribution: str, component: str, architecture: str, file_sha256: str) -> Any`

The binary files index by hash.

`GET /api/v4/projects/{id}/packages/debian/dists/{distribution}/{component}/binary-{architecture}/by-hash/SHA256/{file_sha256}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_debian_pool_by_file_name(id: str | int, distribution: str, letter: str, package_name: str, package_version: str, file_name: str) -> Any`

Download a Debian package file.

`GET /api/v4/projects/{id}/packages/debian/pool/{distribution}/{letter}/{package_name}/{package_version}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_debian_by_file_name(id: str | int, file_name: str, body: dict[str, typing.Any]) -> Any`

Upload a Debian package file.

`PUT /api/v4/projects/{id}/packages/debian/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_debian_authorize(id: str | int, file_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Authorize Debian package upload.

`PUT /api/v4/projects/{id}/packages/debian/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes
