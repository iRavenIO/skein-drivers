# Driver `gitlab`: Access tokens

[All groups](driver-gitlab.md)

## Capabilities

### `get_users_impersonation_tokens(user_id: int, page: int | None = None, per_page: int | None = None, revoked: bool | None = None, state: str | None = None, created_before: str | None = None, created_after: str | None = None, last_used_before: str | None = None, last_used_after: str | None = None, expires_before: str | None = None, expires_after: str | None = None, search: str | None = None, sort: str | None = None) -> Any`

List all impersonation tokens for a user.

`GET /api/v4/users/{user_id}/impersonation_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `post_users_impersonation_tokens(user_id: int, body: dict[str, typing.Any]) -> Any`

Create an impersonation token.

`POST /api/v4/users/{user_id}/impersonation_tokens`

- Flags: neither
- A step that uses it is safe: no

### `get_users_impersonation_tokens_by_impersonation_token_id(user_id: int, impersonation_token_id: int) -> Any`

Retrieve an impersonation token for a user.

`GET /api/v4/users/{user_id}/impersonation_tokens/{impersonation_token_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_users_impersonation_tokens_by_impersonation_token_id(user_id: int, impersonation_token_id: int) -> Any`

Revoke an impersonation token.

`DELETE /api/v4/users/{user_id}/impersonation_tokens/{impersonation_token_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_users_personal_access_tokens(user_id: int, body: dict[str, typing.Any]) -> Any`

Create a personal access token for a user.

`POST /api/v4/users/{user_id}/personal_access_tokens`

- Flags: neither
- A step that uses it is safe: no

### `post_user_personal_access_tokens(body: dict[str, typing.Any]) -> Any`

Create a personal access token.

`POST /api/v4/user/personal_access_tokens`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_service_accounts_personal_access_tokens(id: str | int, user_id: int, revoked: bool | None = None, state: str | None = None, created_before: str | None = None, created_after: str | None = None, last_used_before: str | None = None, last_used_after: str | None = None, expires_before: str | None = None, expires_after: str | None = None, search: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all personal access tokens for a project service account.

`GET /api/v4/projects/{id}/service_accounts/{user_id}/personal_access_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_service_accounts_personal_access_tokens(id: str | int, user_id: int, body: dict[str, typing.Any]) -> Any`

Create a personal access token for a project service account.

`POST /api/v4/projects/{id}/service_accounts/{user_id}/personal_access_tokens`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_service_accounts_personal_access_tokens_by_token_id(id: str | int, user_id: int, token_id: int) -> Any`

Revoke a personal access token for a project service account.

`DELETE /api/v4/projects/{id}/service_accounts/{user_id}/personal_access_tokens/{token_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_service_accounts_personal_access_tokens_rotate(id: str | int, user_id: int, token_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Rotate a personal access token for a project service account.

`POST /api/v4/projects/{id}/service_accounts/{user_id}/personal_access_tokens/{token_id}/rotate`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_service_accounts_personal_access_tokens(id: str | int, user_id: int, revoked: bool | None = None, state: str | None = None, created_before: str | None = None, created_after: str | None = None, last_used_before: str | None = None, last_used_after: str | None = None, expires_before: str | None = None, expires_after: str | None = None, search: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all personal access tokens for a group service account.

`GET /api/v4/groups/{id}/service_accounts/{user_id}/personal_access_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_service_accounts_personal_access_tokens(id: str | int, user_id: int, body: dict[str, typing.Any]) -> Any`

Create a personal access token for a group service account.

`POST /api/v4/groups/{id}/service_accounts/{user_id}/personal_access_tokens`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_service_accounts_personal_access_tokens_by_token_id(id: str | int, user_id: int, token_id: int) -> Any`

Revoke a personal access token for a group service account.

`DELETE /api/v4/groups/{id}/service_accounts/{user_id}/personal_access_tokens/{token_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_service_accounts_personal_access_tokens_rotate(id: str | int, user_id: int, token_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Rotate a personal access token for a group service account.

`POST /api/v4/groups/{id}/service_accounts/{user_id}/personal_access_tokens/{token_id}/rotate`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_access_tokens_self_rotate(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Rotate a project access token.

`POST /api/v4/projects/{id}/access_tokens/self/rotate`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_access_tokens_self_rotate(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Rotate a group access token.

`POST /api/v4/groups/{id}/access_tokens/self/rotate`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_access_tokens(id: str | int, revoked: bool | None = None, state: str | None = None, created_before: str | None = None, created_after: str | None = None, last_used_before: str | None = None, last_used_after: str | None = None, expires_before: str | None = None, expires_after: str | None = None, search: str | None = None, sort: str | None = None) -> Any`

List all project access tokens.

`GET /api/v4/projects/{id}/access_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_access_tokens(id: str, body: dict[str, typing.Any]) -> Any`

Create a project access token.

`POST /api/v4/projects/{id}/access_tokens`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_access_tokens_by_token_id(id: str | int, token_id: str) -> Any`

Retrieve details on a project access token.

`GET /api/v4/projects/{id}/access_tokens/{token_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_access_tokens_by_token_id(id: str, token_id: str) -> Any`

Revoke a project access token.

`DELETE /api/v4/projects/{id}/access_tokens/{token_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_access_tokens_rotate(id: str, token_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Rotate a project access token.

`POST /api/v4/projects/{id}/access_tokens/{token_id}/rotate`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_access_tokens(id: str | int, revoked: bool | None = None, state: str | None = None, created_before: str | None = None, created_after: str | None = None, last_used_before: str | None = None, last_used_after: str | None = None, expires_before: str | None = None, expires_after: str | None = None, search: str | None = None, sort: str | None = None) -> Any`

List all group access tokens.

`GET /api/v4/groups/{id}/access_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_access_tokens(id: str, body: dict[str, typing.Any]) -> Any`

Create a group access token.

`POST /api/v4/groups/{id}/access_tokens`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_access_tokens_by_token_id(id: str | int, token_id: str) -> Any`

Retrieve details on a group access token.

`GET /api/v4/groups/{id}/access_tokens/{token_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_access_tokens_by_token_id(id: str, token_id: str) -> Any`

Revoke a group access token.

`DELETE /api/v4/groups/{id}/access_tokens/{token_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_access_tokens_rotate(id: str, token_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Rotate a group access token.

`POST /api/v4/groups/{id}/access_tokens/{token_id}/rotate`

- Flags: neither
- A step that uses it is safe: no

### `post_personal_access_tokens_self_rotate(body: dict[str, typing.Any] | None = None) -> Any`

Rotate a personal access token.

`POST /api/v4/personal_access_tokens/self/rotate`

- Flags: neither
- A step that uses it is safe: no

### `get_personal_access_tokens_self() -> Any`

Retrieve a personal access token.

`GET /api/v4/personal_access_tokens/self`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_personal_access_tokens_self() -> Any`

Revoke a personal access token.

`DELETE /api/v4/personal_access_tokens/self`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_personal_access_tokens_self_associations(min_access_level: int | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all token associations.

`GET /api/v4/personal_access_tokens/self/associations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_personal_access_tokens(user_id: int | None = None, revoked: bool | None = None, state: str | None = None, created_before: str | None = None, created_after: str | None = None, last_used_before: str | None = None, last_used_after: str | None = None, expires_before: str | None = None, expires_after: str | None = None, search: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all personal access tokens.

`GET /api/v4/personal_access_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `get_personal_access_tokens_by_id(id: int) -> Any`

Retrieve a personal access token.

`GET /api/v4/personal_access_tokens/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_personal_access_tokens_by_id(id: int) -> Any`

Revoke a personal access token.

`DELETE /api/v4/personal_access_tokens/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_personal_access_tokens_rotate(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Rotate a personal access token.

`POST /api/v4/personal_access_tokens/{id}/rotate`

- Flags: neither
- A step that uses it is safe: no

### `post_admin_token(body: dict[str, typing.Any]) -> Any`

Get information about a token.

`POST /api/v4/admin/token`

- Flags: neither
- A step that uses it is safe: no

### `delete_admin_token(token: str) -> Any`

Revoke a token.

`DELETE /api/v4/admin/token`

- Flags: idempotent
- A step that uses it is safe: yes
