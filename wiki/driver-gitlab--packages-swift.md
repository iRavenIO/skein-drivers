# Driver `gitlab`: Packages: Swift

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_packages_swift_by_package_name(id: str | int, package_scope: str, package_name: str) -> Any`

List all releases for a Swift package.

`GET /api/v4/projects/{id}/packages/swift/{package_scope}/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes
