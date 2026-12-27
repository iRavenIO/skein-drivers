# Driver `gitlab`: Member roles

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_member_roles(id: str | int) -> Any`

List all group member roles.

`GET /api/v4/groups/{id}/member_roles`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_member_roles(id: str | int, body: dict[str, typing.Any]) -> Any`

Add a member role to a group.

`POST /api/v4/groups/{id}/member_roles`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_member_roles_by_member_role_id(id: str | int, member_role_id: int) -> Any`

Remove member role of a group.

`DELETE /api/v4/groups/{id}/member_roles/{member_role_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_member_roles() -> Any`

List all instance member roles.

`GET /api/v4/member_roles`

- Flags: read-only
- A step that uses it is safe: yes

### `post_member_roles(body: dict[str, typing.Any]) -> Any`

Create an instance member role.

`POST /api/v4/member_roles`

- Flags: neither
- A step that uses it is safe: no

### `delete_member_roles_by_member_role_id(member_role_id: int) -> Any`

Delete an instance member role.

`DELETE /api/v4/member_roles/{member_role_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_admin_member_roles() -> Any`

Get Admin Roles for this GitLab instance.

`GET /api/v4/admin_member_roles`

- Flags: read-only
- A step that uses it is safe: yes

### `post_admin_member_roles(body: dict[str, typing.Any] | None = None) -> Any`

Create Admin Role on the GitLab instance.

`POST /api/v4/admin_member_roles`

- Flags: neither
- A step that uses it is safe: no

### `delete_admin_member_roles_by_member_role_id(member_role_id: int) -> Any`

Delete Admin Role.

`DELETE /api/v4/admin_member_roles/{member_role_id}`

- Flags: idempotent
- A step that uses it is safe: yes
