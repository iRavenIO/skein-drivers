# Driver `gitlab`: Members

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_members(id: str, query: str | None = None, user_ids: list[int] | None = None, skip_users: list[int] | None = None, show_seat_info: bool | None = None, with_saml_identity: bool | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all direct members of a group.

`GET /api/v4/groups/{id}/members`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_members(id: str, body: dict[str, typing.Any]) -> Any`

Add a member to a group.

`POST /api/v4/groups/{id}/members`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_members_all(id: str, query: str | None = None, user_ids: list[int] | None = None, show_seat_info: bool | None = None, state: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all members of a group.

`GET /api/v4/groups/{id}/members/all`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_members_by_user_id(id: str, user_id: int) -> Any`

Retrieve a direct group member.

`GET /api/v4/groups/{id}/members/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_members_by_user_id(id: str, user_id: int, body: dict[str, typing.Any]) -> Any`

Update a group member.

`PUT /api/v4/groups/{id}/members/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_members_by_user_id(id: str, user_id: int, skip_subresources: bool | None = None, unassign_issuables: bool | None = None) -> Any`

Remove a member from a group.

`DELETE /api/v4/groups/{id}/members/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_members_all_by_user_id(id: str, user_id: int) -> Any`

Retrieve a group member.

`GET /api/v4/groups/{id}/members/all/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_members(id: str, query: str | None = None, user_ids: list[int] | None = None, skip_users: list[int] | None = None, show_seat_info: bool | None = None, with_saml_identity: bool | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all direct members of a project.

`GET /api/v4/projects/{id}/members`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_members(id: str, body: dict[str, typing.Any]) -> Any`

Add a member to a project.

`POST /api/v4/projects/{id}/members`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_members_all(id: str, query: str | None = None, user_ids: list[int] | None = None, show_seat_info: bool | None = None, state: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all members of a project.

`GET /api/v4/projects/{id}/members/all`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_members_by_user_id(id: str, user_id: int) -> Any`

Retrieve a direct project member.

`GET /api/v4/projects/{id}/members/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_members_by_user_id(id: str, user_id: int, body: dict[str, typing.Any]) -> Any`

Update a project member.

`PUT /api/v4/projects/{id}/members/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_members_by_user_id(id: str, user_id: int, skip_subresources: bool | None = None, unassign_issuables: bool | None = None) -> Any`

Remove a member from a project.

`DELETE /api/v4/projects/{id}/members/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_members_all_by_user_id(id: str, user_id: int) -> Any`

Retrieve a project member.

`GET /api/v4/projects/{id}/members/all/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_members_override(id: str, user_id: int) -> Any`

Set override flag for a member of a group.

`POST /api/v4/groups/{id}/members/{user_id}/override`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_members_override(id: str, user_id: int) -> Any`

Remove an LDAP access level override.

`DELETE /api/v4/groups/{id}/members/{user_id}/override`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_members_approve(id: str, member_id: int) -> Any`

Approve a group member.

`PUT /api/v4/groups/{id}/members/{member_id}/approve`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_members_approve_all(id: str) -> Any`

Approve all pending group members.

`POST /api/v4/groups/{id}/members/approve_all`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_pending_members(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all pending group members.

`GET /api/v4/groups/{id}/pending_members`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_members_state(id: str, user_id: int, body: dict[str, typing.Any]) -> Any`

Update group membership state for a user.

`PUT /api/v4/groups/{id}/members/{user_id}/state`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_billable_members_memberships(id: str, user_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all memberships for a billable group member.

`GET /api/v4/groups/{id}/billable_members/{user_id}/memberships`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_billable_members_indirect(id: str, user_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all indirect memberships for a billable group member.

`GET /api/v4/groups/{id}/billable_members/{user_id}/indirect`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_billable_members_by_user_id(id: str, user_id: int) -> Any`

Remove a billable member from a group.

`DELETE /api/v4/groups/{id}/billable_members/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes
