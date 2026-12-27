# Driver `gitlab`: CI variables

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_variables(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all group variables.

`GET /api/v4/groups/{id}/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_variables(id: str, body: dict[str, typing.Any]) -> Any`

Create a group variable.

`POST /api/v4/groups/{id}/variables`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_variables_by_key(id: str, key: str) -> Any`

Retrieve details of a group variable.

`GET /api/v4/groups/{id}/variables/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_variables_by_key(id: str, key: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a group variable.

`PUT /api/v4/groups/{id}/variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_variables_by_key(id: str, key: str) -> Any`

Delete a group variable.

`DELETE /api/v4/groups/{id}/variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_variables(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all project variables.

`GET /api/v4/projects/{id}/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_variables(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a variable.

`POST /api/v4/projects/{id}/variables`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_variables_by_key(id: str | int, key: str, filter: dict[str, typing.Any] | None = None, filter_environment_scope: str | None = None) -> Any`

Retrieve a single variable.

`GET /api/v4/projects/{id}/variables/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_variables_by_key(id: str | int, key: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a variable.

`PUT /api/v4/projects/{id}/variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_variables_by_key(id: str | int, key: str, filter: dict[str, typing.Any] | None = None, filter_environment_scope: str | None = None) -> Any`

Delete a variable.

`DELETE /api/v4/projects/{id}/variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_admin_ci_variables(page: int | None = None, per_page: int | None = None) -> Any`

List all instance variables.

`GET /api/v4/admin/ci/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `post_admin_ci_variables(body: dict[str, typing.Any]) -> Any`

Create instance variable.

`POST /api/v4/admin/ci/variables`

- Flags: neither
- A step that uses it is safe: no

### `get_admin_ci_variables_by_key(key: str) -> Any`

Retrieve instance variable details.

`GET /api/v4/admin/ci/variables/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_ci_variables_by_key(key: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an instance variable.

`PUT /api/v4/admin/ci/variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_admin_ci_variables_by_key(key: str) -> Any`

Delete instance variable.

`DELETE /api/v4/admin/ci/variables/{key}`

- Flags: idempotent
- A step that uses it is safe: yes
