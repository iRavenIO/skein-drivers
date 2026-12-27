# Driver `gitlab`: Geo

[All groups](driver-gitlab.md)

## Capabilities

### `post_geo_sites(body: dict[str, typing.Any]) -> Any`

Create a Geo site.

`POST /api/v4/geo_sites`

- Flags: neither
- A step that uses it is safe: no

### `get_geo_sites(page: int | None = None, per_page: int | None = None) -> Any`

List all Geo sites.

`GET /api/v4/geo_sites`

- Flags: read-only
- A step that uses it is safe: yes

### `get_geo_sites_status(page: int | None = None, per_page: int | None = None) -> Any`

List all Geo site statuses.

`GET /api/v4/geo_sites/status`

- Flags: read-only
- A step that uses it is safe: yes

### `get_geo_sites_by_id(id: int) -> Any`

Retrieve a Geo site.

`GET /api/v4/geo_sites/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_geo_sites_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a Geo site.

`PUT /api/v4/geo_sites/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_geo_sites_by_id(id: int) -> Any`

Delete a Geo site.

`DELETE /api/v4/geo_sites/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_geo_sites_by_id_status(id: int, refresh: bool | None = None) -> Any`

Retrieve a Geo site status.

`GET /api/v4/geo_sites/{id}/status`

- Flags: read-only
- A step that uses it is safe: yes

### `post_geo_sites_repair(id: int) -> Any`

Repair a Geo site.

`POST /api/v4/geo_sites/{id}/repair`

- Flags: neither
- A step that uses it is safe: no

### `post_geo_nodes(body: dict[str, typing.Any]) -> Any`

Create a Geo node.

`POST /api/v4/geo_nodes`

- Flags: neither
- A step that uses it is safe: no

### `get_geo_nodes(page: int | None = None, per_page: int | None = None) -> Any`

List all Geo nodes.

`GET /api/v4/geo_nodes`

- Flags: read-only
- A step that uses it is safe: yes

### `get_geo_nodes_status(page: int | None = None, per_page: int | None = None) -> Any`

List all Geo node statuses.

`GET /api/v4/geo_nodes/status`

- Flags: read-only
- A step that uses it is safe: yes

### `get_geo_nodes_by_id(id: int) -> Any`

Retrieve a single Geo node.

`GET /api/v4/geo_nodes/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_geo_nodes_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a Geo node.

`PUT /api/v4/geo_nodes/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_geo_nodes_by_id(id: int) -> Any`

Delete a Geo node.

`DELETE /api/v4/geo_nodes/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_geo_nodes_by_id_status(id: int, refresh: bool | None = None) -> Any`

Retrieve metrics for a Geo node.

`GET /api/v4/geo_nodes/{id}/status`

- Flags: read-only
- A step that uses it is safe: yes

### `post_geo_nodes_repair(id: int) -> Any`

Repair authentication of the Geo node.

`POST /api/v4/geo_nodes/{id}/repair`

- Flags: neither
- A step that uses it is safe: no

### `get_geo_proxy() -> Any`

Returns a Geo proxy response.

`GET /api/v4/geo/proxy`

- Flags: read-only
- A step that uses it is safe: yes

### `get_geo_retrieve_by_replicable_id(replicable_name: str, replicable_id: int) -> Any`

Retrieve a replicable file.

`GET /api/v4/geo/retrieve/{replicable_name}/{replicable_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_geo_repositories_pipeline_refs(gl_repository: str) -> Any`

List all pipeline refs for a project.

`GET /api/v4/geo/repositories/{gl_repository}/pipeline_refs`

- Flags: read-only
- A step that uses it is safe: yes

### `post_geo_status(body: dict[str, typing.Any] | None = None) -> Any`

Create a status for a secondary site.

`POST /api/v4/geo/status`

- Flags: neither
- A step that uses it is safe: no

### `post_geo_failures(body: dict[str, typing.Any]) -> Any`

Create a report of persistent verification failures.

`POST /api/v4/geo/failures`

- Flags: neither
- A step that uses it is safe: no

### `post_geo_node_proxy_graphql(id: int) -> Any`

Query the GraphQL endpoint of an existing Geo site.

`POST /api/v4/geo/node_proxy/{id}/graphql`

- Flags: neither
- A step that uses it is safe: no
