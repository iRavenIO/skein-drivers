# Driver `gitlab`: Service accounts

[All groups](driver-gitlab.md)

## Capabilities

### `post_service_accounts(body: dict[str, typing.Any] | None = None) -> Any`

Create an instance service account.

`POST /api/v4/service_accounts`

- Flags: neither
- A step that uses it is safe: no

### `get_service_accounts(page: int | None = None, per_page: int | None = None, order_by: str | None = None, sort: str | None = None) -> Any`

List all instance service accounts.

`GET /api/v4/service_accounts`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_service_accounts_by_user_id(user_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an instance service account.

`PATCH /api/v4/service_accounts/{user_id}`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_service_accounts(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create a project service account.

`POST /api/v4/projects/{id}/service_accounts`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_service_accounts(id: str | int, page: int | None = None, per_page: int | None = None, order_by: str | None = None, sort: str | None = None) -> Any`

List all project service accounts.

`GET /api/v4/projects/{id}/service_accounts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_service_accounts_by_user_id(id: str | int, user_id: int) -> Any`

Get a single project service account.

`GET /api/v4/projects/{id}/service_accounts/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_service_accounts_by_user_id(id: str | int, user_id: int, hard_delete: bool | None = None) -> Any`

Delete a project service account.

`DELETE /api/v4/projects/{id}/service_accounts/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `patch_projects_service_accounts_by_user_id(id: str | int, user_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a project service account.

`PATCH /api/v4/projects/{id}/service_accounts/{user_id}`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_service_accounts(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create a group service account.

`POST /api/v4/groups/{id}/service_accounts`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_service_accounts(id: str | int, page: int | None = None, per_page: int | None = None, order_by: str | None = None, sort: str | None = None) -> Any`

List all group service accounts.

`GET /api/v4/groups/{id}/service_accounts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_service_accounts_by_user_id(id: str | int, user_id: int) -> Any`

Get a single group service account.

`GET /api/v4/groups/{id}/service_accounts/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_service_accounts_by_user_id(id: str | int, user_id: int, hard_delete: bool | None = None) -> Any`

Delete a group service account.

`DELETE /api/v4/groups/{id}/service_accounts/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `patch_groups_service_accounts_by_user_id(id: str | int, user_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a group service account.

`PATCH /api/v4/groups/{id}/service_accounts/{user_id}`

- Flags: neither
- A step that uses it is safe: no
