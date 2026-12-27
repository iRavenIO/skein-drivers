# Driver `gitlab`: Merge request approvals

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_merge_requests_approval_rules(id: str | int, merge_request_iid: int, page: int | None = None, per_page: int | None = None) -> Any`

List all approval rules for a merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/approval_rules`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_approval_rules(id: str | int, merge_request_iid: int, body: dict[str, typing.Any]) -> Any`

Create an approval rule for a merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/approval_rules`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_approval_rules_by_approval_rule_id(id: str | int, merge_request_iid: int, approval_rule_id: int) -> Any`

Retrieve an approval rule for a specific merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/approval_rules/{approval_rule_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_merge_requests_approval_rules_by_approval_rule_id(id: str | int, merge_request_iid: int, approval_rule_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an approval rule for a merge request.

`PUT /api/v4/projects/{id}/merge_requests/{merge_request_iid}/approval_rules/{approval_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_merge_requests_approval_rules_by_approval_rule_id(id: str | int, merge_request_iid: int, approval_rule_id: int) -> Any`

Delete an approval rule for a merge request.

`DELETE /api/v4/projects/{id}/merge_requests/{merge_request_iid}/approval_rules/{approval_rule_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_request_approval_setting(id: str | int) -> Any`

Retrieve MR approval settings for a project.

`GET /api/v4/projects/{id}/merge_request_approval_setting`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_merge_request_approval_setting(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update MR approval settings for a project.

`PUT /api/v4/projects/{id}/merge_request_approval_setting`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_merge_request_approval_setting(id: str) -> Any`

Retrieve MR approval settings for a group.

`GET /api/v4/groups/{id}/merge_request_approval_setting`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_merge_request_approval_setting(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update MR approval settings for a group.

`PUT /api/v4/groups/{id}/merge_request_approval_setting`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_approvals(id: str | int, merge_request_iid: int) -> Any`

Retrieve approval state for a merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/approvals`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_approvals(id: str | int, merge_request_iid: int, body: dict[str, typing.Any]) -> Any`

Change approval-related configuration. Deprecated.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/approvals`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_merge_requests_approve(id: str | int, merge_request_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Approve merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/approve`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_merge_requests_unapprove(id: str | int, merge_request_iid: int) -> Any`

Unapprove a merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/unapprove`

- Flags: neither
- A step that uses it is safe: no

### `put_projects_merge_requests_reset_approvals(id: str | int, merge_request_iid: int) -> Any`

Reset approvals for a merge request.

`PUT /api/v4/projects/{id}/merge_requests/{merge_request_iid}/reset_approvals`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_approval_state(id: str | int, merge_request_iid: int) -> Any`

Retrieve approval details for a merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/approval_state`

- Flags: read-only
- A step that uses it is safe: yes
