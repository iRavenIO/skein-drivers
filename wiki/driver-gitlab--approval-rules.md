# Driver `gitlab`: Approval rules

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_approval_settings(id: str | int, target_branch: str | None = None) -> Any`

Get all project approval rules.

`GET /api/v4/projects/{id}/approval_settings`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_approval_settings_rules(id: str | int, body: dict[str, typing.Any]) -> Any`

Create new approval rule.

`POST /api/v4/projects/{id}/approval_settings/rules`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_approval_settings_rules_by_approval_rule_id(id: str | int, approval_rule_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update approval rule.

`PUT /api/v4/projects/{id}/approval_settings/rules/{approval_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_approval_settings_rules_by_approval_rule_id(id: str | int, approval_rule_id: int) -> Any`

Delete an approval rule.

`DELETE /api/v4/projects/{id}/approval_settings/rules/{approval_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_approval_rules(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all approval rules for a group.

`GET /api/v4/groups/{id}/approval_rules`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_approval_rules(id: str, body: dict[str, typing.Any]) -> Any`

Create an approval rule for a group.

`POST /api/v4/groups/{id}/approval_rules`

- Flags: neither
- A step that uses it is safe: no

### `put_groups_approval_rules_by_approval_rule_id(id: str, approval_rule_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update group approval rule.

`PUT /api/v4/groups/{id}/approval_rules/{approval_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_approval_rules(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all approval rules for a project.

`GET /api/v4/projects/{id}/approval_rules`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_approval_rules(id: str | int, body: dict[str, typing.Any]) -> Any`

Create an approval rule for a project.

`POST /api/v4/projects/{id}/approval_rules`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_approval_rules_by_approval_rule_id(id: str | int, approval_rule_id: int) -> Any`

Retrieve an approval rule for a project.

`GET /api/v4/projects/{id}/approval_rules/{approval_rule_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_approval_rules_by_approval_rule_id(id: str | int, approval_rule_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an approval rule for a project.

`PUT /api/v4/projects/{id}/approval_rules/{approval_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_approval_rules_by_approval_rule_id(id: str | int, approval_rule_id: int) -> Any`

Delete an approval rule for a project.

`DELETE /api/v4/projects/{id}/approval_rules/{approval_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes
