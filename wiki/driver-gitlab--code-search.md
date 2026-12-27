# Driver `gitlab`: Code search

[All groups](driver-gitlab.md)

## Capabilities

### `put_admin_zoekt_projects_index(project_id: int) -> Any`

Triggers indexing for the specified project.

`PUT /api/v4/admin/zoekt/projects/{project_id}/index`

- Flags: idempotent
- A step that uses it is safe: yes

### `patch_admin_zoekt_namespaces_by_id(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update the number of replicas override for an enabled namespace.

`PATCH /api/v4/admin/zoekt/namespaces/{id}`

- Flags: neither
- A step that uses it is safe: no

### `get_admin_zoekt_shards() -> Any`

Get all the Zoekt nodes.

`GET /api/v4/admin/zoekt/shards`

- Flags: read-only
- A step that uses it is safe: yes

### `get_admin_zoekt_shards_indexed_namespaces(node_id: int) -> Any`

Get all the indexed namespaces for this node.

`GET /api/v4/admin/zoekt/shards/{node_id}/indexed_namespaces`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_zoekt_shards_indexed_namespaces_by_namespace_id(node_id: int, namespace_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Add a namespace to a node for Zoekt indexing.

`PUT /api/v4/admin/zoekt/shards/{node_id}/indexed_namespaces/{namespace_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_admin_zoekt_shards_indexed_namespaces_by_namespace_id(node_id: int, namespace_id: int) -> Any`

Remove a namespace from a node for Zoekt indexing.

`DELETE /api/v4/admin/zoekt/shards/{node_id}/indexed_namespaces/{namespace_id}`

- Flags: idempotent
- A step that uses it is safe: yes
