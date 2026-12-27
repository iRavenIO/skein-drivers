# Driver `gitlab`: Clusters

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_clusters(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all clusters in a project.

`GET /api/v4/projects/{id}/clusters`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_clusters_by_cluster_id(id: str | int, cluster_id: int) -> Any`

Retrieve a cluster from a project.

`GET /api/v4/projects/{id}/clusters/{cluster_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_clusters_by_cluster_id(id: str | int, cluster_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a cluster in a project.

`PUT /api/v4/projects/{id}/clusters/{cluster_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_clusters_by_cluster_id(id: str | int, cluster_id: int) -> Any`

Delete cluster from a project.

`DELETE /api/v4/projects/{id}/clusters/{cluster_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_clusters_user(id: str | int, body: dict[str, typing.Any]) -> Any`

Add a cluster to a project.

`POST /api/v4/projects/{id}/clusters/user`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_clusters(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all group clusters.

`GET /api/v4/groups/{id}/clusters`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_clusters_by_cluster_id(id: str, cluster_id: int) -> Any`

Retrieve a group cluster.

`GET /api/v4/groups/{id}/clusters/{cluster_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_clusters_by_cluster_id(id: str, cluster_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a group cluster.

`PUT /api/v4/groups/{id}/clusters/{cluster_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_clusters_by_cluster_id(id: str, cluster_id: int) -> Any`

Delete a group cluster.

`DELETE /api/v4/groups/{id}/clusters/{cluster_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_clusters_user(id: str, body: dict[str, typing.Any]) -> Any`

Create a group cluster.

`POST /api/v4/groups/{id}/clusters/user`

- Flags: neither
- A step that uses it is safe: no

### `get_discover_cert_based_clusters(group_id: int) -> Any`

List all certificate-based clusters.

`GET /api/v4/discover-cert-based-clusters`

- Flags: read-only
- A step that uses it is safe: yes

### `get_admin_clusters() -> Any`

List all instance clusters.

`GET /api/v4/admin/clusters`

- Flags: read-only
- A step that uses it is safe: yes

### `get_admin_clusters_by_cluster_id(cluster_id: int) -> Any`

Retrieve a single instance cluster.

`GET /api/v4/admin/clusters/{cluster_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_clusters_by_cluster_id(cluster_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an instance cluster.

`PUT /api/v4/admin/clusters/{cluster_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_admin_clusters_by_cluster_id(cluster_id: int) -> Any`

Delete instance cluster.

`DELETE /api/v4/admin/clusters/{cluster_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_admin_clusters_add(body: dict[str, typing.Any]) -> Any`

Create an instance cluster.

`POST /api/v4/admin/clusters/add`

- Flags: neither
- A step that uses it is safe: no
