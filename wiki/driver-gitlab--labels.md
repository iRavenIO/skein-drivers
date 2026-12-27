# Driver `gitlab`: Labels

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_labels(id: str | int, with_counts: bool | None = None, include_ancestor_groups: bool | None = None, search: str | None = None, archived: bool | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all project labels.

`GET /api/v4/projects/{id}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_labels(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a project label.

`POST /api/v4/projects/{id}/labels`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_labels(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update an existing label. At least one optional parameter is required. Deprecated.

`PUT /api/v4/projects/{id}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_labels(id: str | int, label_id: int | None = None, name: str | None = None) -> Any`

Delete an existing label. Deprecated.

`DELETE /api/v4/projects/{id}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_labels_by_name(id: str | int, name: str | int, include_ancestor_groups: bool | None = None) -> Any`

Retrieve a project label.

`GET /api/v4/projects/{id}/labels/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_labels_by_name(id: str | int, name: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a project label.

`PUT /api/v4/projects/{id}/labels/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_labels_by_name(id: str | int, name: str) -> Any`

Delete a project label.

`DELETE /api/v4/projects/{id}/labels/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_by_id_labels_promote(id: str | int, body: dict[str, typing.Any]) -> Any`

Promote a label to a group label. Deprecated.

`PUT /api/v4/projects/{id}/labels/promote`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_by_id_labels_by_name_promote(id: str | int, name: str) -> Any`

Promote a project label to a group label.

`PUT /api/v4/projects/{id}/labels/{name}/promote`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_labels(id: str, with_counts: bool | None = None, include_ancestor_groups: bool | None = None, include_descendant_groups: bool | None = None, only_group_labels: bool | None = None, search: str | None = None, archived: bool | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all group labels.

`GET /api/v4/groups/{id}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_labels(id: str, body: dict[str, typing.Any]) -> Any`

Create a group label.

`POST /api/v4/groups/{id}/labels`

- Flags: neither
- A step that uses it is safe: no

### `put_groups_labels(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a group label. Deprecated.

`PUT /api/v4/groups/{id}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_labels(id: str, name: str) -> Any`

Delete a group label. Deprecated.

`DELETE /api/v4/groups/{id}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_labels_by_name(id: str, name: str | int, include_ancestor_groups: bool | None = None, include_descendant_groups: bool | None = None, only_group_labels: bool | None = None) -> Any`

Retrieve a group label.

`GET /api/v4/groups/{id}/labels/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_labels_by_name(id: str, name: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a group label.

`PUT /api/v4/groups/{id}/labels/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_labels_by_name(id: str, name: str) -> Any`

Delete a group label.

`DELETE /api/v4/groups/{id}/labels/{name}`

- Flags: idempotent
- A step that uses it is safe: yes
