# Driver `gitlab`: CI resource groups

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_resource_groups(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all resource groups.

`GET /api/v4/projects/{id}/resource_groups`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_resource_groups_by_key(id: str | int, key: str) -> Any`

Retrieve a resource group.

`GET /api/v4/projects/{id}/resource_groups/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_resource_groups_by_key(id: str | int, key: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a resource group.

`PUT /api/v4/projects/{id}/resource_groups/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_resource_groups_current_job(id: str | int, key: str) -> Any`

Retrieve current job for a resource group.

`GET /api/v4/projects/{id}/resource_groups/{key}/current_job`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_resource_groups_upcoming_jobs(id: str | int, key: str, page: int | None = None, per_page: int | None = None) -> Any`

List all upcoming jobs for a resource group.

`GET /api/v4/projects/{id}/resource_groups/{key}/upcoming_jobs`

- Flags: read-only
- A step that uses it is safe: yes
