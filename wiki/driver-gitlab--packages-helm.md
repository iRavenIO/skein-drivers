# Driver `gitlab`: Packages: Helm

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_packages_helm_index_yaml(id: int | str, channel: str) -> Any`

Download a chart index.

`GET /api/v4/projects/{id}/packages/helm/{channel}/index.yaml`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_helm_charts_by_file_name_tgz(id: int | str, channel: str, file_name: str) -> Any`

Download a chart.

`GET /api/v4/projects/{id}/packages/helm/{channel}/charts/{file_name}.tgz`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_packages_helm_api_charts_authorize(id: int | str, channel: str) -> Any`

Authorize a chart upload from workhorse.

`POST /api/v4/projects/{id}/packages/helm/api/{channel}/charts/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_packages_helm_api_charts(id: int | str, channel: str, body: dict[str, typing.Any]) -> Any`

Upload a chart.

`POST /api/v4/projects/{id}/packages/helm/api/{channel}/charts`

- Flags: neither
- A step that uses it is safe: no
