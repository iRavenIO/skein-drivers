# Driver `gitlab`: CI catalog

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_catalog_publish(id: str | int, body: dict[str, typing.Any]) -> Any`

Publish a new component project release as version to the CI/CD catalog.

`POST /api/v4/projects/{id}/catalog/publish`

- Flags: neither
- A step that uses it is safe: no

### `get_ci_catalog_bundled_components(pagination: str | None = None, cursor: str | None = None, order_by: str | None = None, sort: str | None = None, per_page: int | None = None) -> Any`

List bundled CI/CD catalog components.

`GET /api/v4/ci/catalog/bundled_components`

- Flags: read-only
- A step that uses it is safe: yes

### `get_ci_catalog_bundled_components_version(server_fqdn: str, full_path: str, semver: str) -> Any`

Get a bundled CI/CD catalog version.

`GET /api/v4/ci/catalog/bundled_components/version`

- Flags: read-only
- A step that uses it is safe: yes

### `get_ci_catalog_bundled_components_component(server_fqdn: str, full_path: str, semver: str, name: str) -> Any`

Get a bundled CI/CD catalog component.

`GET /api/v4/ci/catalog/bundled_components/component`

- Flags: read-only
- A step that uses it is safe: yes
