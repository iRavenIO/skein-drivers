# Driver `gitlab`: Dependency proxy

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_dependency_proxy_packages_npm_by_file_name(id: str | int, package_name: str, file_name: str) -> Any`

Proxy the download of a NPM package tarball.

`GET /api/v4/projects/{id}/dependency_proxy/packages/npm/{package_name}/-/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_dependency_proxy_packages_maven_by_file_name(id: str | int, path: str, file_name: str) -> Any`

Proxy the download of a maven package file at a project level.

`GET /api/v4/projects/{id}/dependency_proxy/packages/maven/{path}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_dependency_proxy_cache(id: str | int) -> Any`

Purge the dependency proxy for a group.

`DELETE /api/v4/groups/{id}/dependency_proxy/cache`

- Flags: idempotent
- A step that uses it is safe: yes
