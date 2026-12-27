# Driver `gitlab`: Container registry

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_registry_repositories(id: str | int, page: int | None = None, per_page: int | None = None, tags: bool | None = None, tags_count: bool | None = None) -> Any`

List all registry repositories for a project.

`GET /api/v4/projects/{id}/registry/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_registry_repositories_by_repository_id(id: str | int, repository_id: int) -> Any`

Delete registry repository.

`DELETE /api/v4/projects/{id}/registry/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_registry_repositories_tags(id: str | int, repository_id: int, order_by: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all registry repository tags for a project.

`GET /api/v4/projects/{id}/registry/repositories/{repository_id}/tags`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_registry_repositories_tags(id: str | int, repository_id: int, name_regex_delete: str | None = None, name_regex: str | None = None, name_regex_keep: str | None = None, keep_n: int | None = None, older_than: str | None = None) -> Any`

Delete multiple registry repository tags.

`DELETE /api/v4/projects/{id}/registry/repositories/{repository_id}/tags`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_registry_repositories_tags_by_tag_name(id: str | int, repository_id: int, tag_name: str) -> Any`

Retrieve details of a registry repository tag.

`GET /api/v4/projects/{id}/registry/repositories/{repository_id}/tags/{tag_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_registry_repositories_tags_by_tag_name(id: str | int, repository_id: int, tag_name: str) -> Any`

Delete a registry repository tag.

`DELETE /api/v4/projects/{id}/registry/repositories/{repository_id}/tags/{tag_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_registry_repositories(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all registry repositories for a group.

`GET /api/v4/groups/{id}/registry/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `get_registry_repositories_by_id(id: str | int, tags: bool | None = None, tags_count: bool | None = None, size: bool | None = None) -> Any`

Retrieve details of a container registry repository.

`GET /api/v4/registry/repositories/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_container_registry_event_events() -> Any`

Receives notifications from the container registry when an operation occurs.

`POST /api/v4/container_registry_event/events`

- Flags: neither
- A step that uses it is safe: no
