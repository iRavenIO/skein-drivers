# Driver `gitlab`: Knowledge graph

[All groups](driver-gitlab.md)

## Capabilities

### `get_admin_knowledge_graph_namespaces() -> Any`

Get all enabled namespaces for Knowledge Graph.

`GET /api/v4/admin/knowledge_graph/namespaces`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_knowledge_graph_namespaces_by_id(id: str | int) -> Any`

Enable a namespace for Knowledge Graph.

`PUT /api/v4/admin/knowledge_graph/namespaces/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_admin_knowledge_graph_namespaces_by_id(id: str | int) -> Any`

Disable a namespace for Knowledge Graph.

`DELETE /api/v4/admin/knowledge_graph/namespaces/{id}`

- Flags: idempotent
- A step that uses it is safe: yes
