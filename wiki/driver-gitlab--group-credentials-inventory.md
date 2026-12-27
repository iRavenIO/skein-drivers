# Driver `gitlab`: Group credentials inventory

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_manage_personal_access_tokens(id: str, revoked: bool | None = None, state: str | None = None, created_before: str | None = None, created_after: str | None = None, last_used_before: str | None = None, last_used_after: str | None = None, expires_before: str | None = None, expires_after: str | None = None, search: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all personal access tokens for a group.

`GET /api/v4/groups/{id}/manage/personal_access_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_manage_personal_access_tokens_by_pat_id(id: str, pat_id: int) -> Any`

Revoke a personal access token for an enterprise user.

`DELETE /api/v4/groups/{id}/manage/personal_access_tokens/{pat_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_manage_personal_access_tokens_rotate(id: str, pat_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Rotate a personal access token for an enterprise user.

`POST /api/v4/groups/{id}/manage/personal_access_tokens/{pat_id}/rotate`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_manage_resource_access_tokens(id: str | int, revoked: bool | None = None, state: str | None = None, created_before: str | None = None, created_after: str | None = None, last_used_before: str | None = None, last_used_after: str | None = None, expires_before: str | None = None, expires_after: str | None = None, search: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all group and project access tokens for a group.

`GET /api/v4/groups/{id}/manage/resource_access_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_manage_resource_access_tokens_by_prat_id(id: str | int, prat_id: int, expires_at: str | None = None) -> Any`

Revoke a group or project access token for a group.

`DELETE /api/v4/groups/{id}/manage/resource_access_tokens/{prat_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_manage_resource_access_tokens_rotate(id: str | int, prat_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Rotate a group or project access token for a group.

`POST /api/v4/groups/{id}/manage/resource_access_tokens/{prat_id}/rotate`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_manage_ssh_keys(id: str | int, created_before: str | None = None, created_after: str | None = None, expires_before: str | None = None, expires_after: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all SSH keys for a group.

`GET /api/v4/groups/{id}/manage/ssh_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_manage_ssh_keys_by_key_id(id: str | int, key_id: int) -> Any`

Delete an SSH key for an enterprise user.

`DELETE /api/v4/groups/{id}/manage/ssh_keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes
