# Driver `gitlab`: Packages: NPM

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_packages_npm_package_dist_tags(id: str | int, package_name: str) -> Any`

Get all tags for a given NPM package.

`GET /api/v4/projects/{id}/packages/npm/-/package/{package_name}/dist-tags`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_npm_package_dist_tags_by_tag(id: str | int, package_name: str, tag: str) -> Any`

Create or Update the given tag for the given NPM package and version.

`PUT /api/v4/projects/{id}/packages/npm/-/package/{package_name}/dist-tags/{tag}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_packages_npm_package_dist_tags_by_tag(id: str | int, package_name: str, tag: str) -> Any`

Deletes the given tag.

`DELETE /api/v4/projects/{id}/packages/npm/-/package/{package_name}/dist-tags/{tag}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_packages_npm_npm_v1_security_advisories_bulk(id: str | int) -> Any`

NPM registry bulk advisory endpoint.

`POST /api/v4/projects/{id}/packages/npm/-/npm/v1/security/advisories/bulk`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_packages_npm_npm_v1_security_audits_quick(id: str | int) -> Any`

NPM registry quick audit endpoint.

`POST /api/v4/projects/{id}/packages/npm/-/npm/v1/security/audits/quick`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_packages_npm_by_file_name(id: str | int, package_name: str, file_name: str) -> Any`

Download the NPM tarball.

`GET /api/v4/projects/{id}/packages/npm/{package_name}/-/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_npm_by_package_name(id: str | int, package_name: str, body: dict[str, typing.Any]) -> Any`

Create or deprecate an NPM package.

`PUT /api/v4/projects/{id}/packages/npm/{package_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_npm_by_package_name(id: str | int, package_name: str) -> Any`

NPM registry metadata endpoint.

`GET /api/v4/projects/{id}/packages/npm/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_npm_package_dist_tags(package_name: str) -> Any`

Get all tags for a given NPM package.

`GET /api/v4/packages/npm/-/package/{package_name}/dist-tags`

- Flags: read-only
- A step that uses it is safe: yes

### `put_packages_npm_package_dist_tags_by_tag(package_name: str, tag: str) -> Any`

Create or Update the given tag for the given NPM package and version.

`PUT /api/v4/packages/npm/-/package/{package_name}/dist-tags/{tag}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_packages_npm_package_dist_tags_by_tag(package_name: str, tag: str) -> Any`

Deletes the given tag.

`DELETE /api/v4/packages/npm/-/package/{package_name}/dist-tags/{tag}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_packages_npm_npm_v1_security_advisories_bulk() -> Any`

NPM registry bulk advisory endpoint.

`POST /api/v4/packages/npm/-/npm/v1/security/advisories/bulk`

- Flags: neither
- A step that uses it is safe: no

### `post_packages_npm_npm_v1_security_audits_quick() -> Any`

NPM registry quick audit endpoint.

`POST /api/v4/packages/npm/-/npm/v1/security/audits/quick`

- Flags: neither
- A step that uses it is safe: no

### `get_packages_npm_by_package_name(package_name: str) -> Any`

NPM registry metadata endpoint.

`GET /api/v4/packages/npm/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_packages_npm_package_dist_tags(id: str | int, package_name: str) -> Any`

Get all tags for a given NPM package.

`GET /api/v4/groups/{id}/-/packages/npm/-/package/{package_name}/dist-tags`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_packages_npm_package_dist_tags_by_tag(id: str | int, package_name: str, tag: str) -> Any`

Create or Update the given tag for the given NPM package and version.

`PUT /api/v4/groups/{id}/-/packages/npm/-/package/{package_name}/dist-tags/{tag}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_packages_npm_package_dist_tags_by_tag(id: str | int, package_name: str, tag: str) -> Any`

Deletes the given tag.

`DELETE /api/v4/groups/{id}/-/packages/npm/-/package/{package_name}/dist-tags/{tag}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_packages_npm_npm_v1_security_advisories_bulk(id: str | int) -> Any`

NPM registry bulk advisory endpoint.

`POST /api/v4/groups/{id}/-/packages/npm/-/npm/v1/security/advisories/bulk`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_packages_npm_npm_v1_security_audits_quick(id: str | int) -> Any`

NPM registry quick audit endpoint.

`POST /api/v4/groups/{id}/-/packages/npm/-/npm/v1/security/audits/quick`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_packages_npm_by_package_name(id: str | int, package_name: str) -> Any`

NPM registry metadata endpoint.

`GET /api/v4/groups/{id}/-/packages/npm/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes
