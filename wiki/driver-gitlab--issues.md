# Driver `gitlab`: Issues

[All groups](driver-gitlab.md)

## Capabilities

### `get_issues_statistics(labels: list[str] | None = None, milestone: str | None = None, milestone_id: str | None = None, iids: list[int] | None = None, search: str | None = None, in_: str | None = None, author_id: int | None = None, author_username: str | None = None, assignee_id: int | str | None = None, assignee_username: list[str] | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, not_: dict[str, typing.Any] | None = None, not_labels: list[str] | None = None, not_milestone: str | None = None, not_milestone_id: str | None = None, not_iids: list[int] | None = None, not_author_id: int | None = None, not_author_username: str | None = None, not_assignee_id: int | None = None, not_assignee_username: list[str] | None = None, not_weight: int | None = None, not_iteration_id: int | str | None = None, not_iteration_title: str | None = None, scope: str | None = None, my_reaction_emoji: str | None = None, confidential: bool | None = None, weight: int | str | None = None, epic_id: int | str | None = None, health_status: str | None = None, iteration_id: int | str | None = None, iteration_title: str | None = None) -> Any`

Retrieve issues statistics for the currently authenticated user.

`GET /api/v4/issues_statistics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_issues(with_labels_details: bool | None = None, state: str | None = None, closed_by_id: int | None = None, order_by: str | None = None, sort: str | None = None, due_date: str | None = None, issue_type: str | None = None, labels: list[str] | None = None, milestone: str | None = None, milestone_id: str | None = None, iids: list[int] | None = None, search: str | None = None, in_: str | None = None, author_id: int | None = None, author_username: str | None = None, assignee_id: int | str | None = None, assignee_username: list[str] | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, not_: dict[str, typing.Any] | None = None, not_labels: list[str] | None = None, not_milestone: str | None = None, not_milestone_id: str | None = None, not_iids: list[int] | None = None, not_author_id: int | None = None, not_author_username: str | None = None, not_assignee_id: int | None = None, not_assignee_username: list[str] | None = None, not_weight: int | None = None, not_iteration_id: int | str | None = None, not_iteration_title: str | None = None, scope: str | None = None, my_reaction_emoji: str | None = None, confidential: bool | None = None, weight: int | str | None = None, epic_id: int | str | None = None, health_status: str | None = None, iteration_id: int | str | None = None, iteration_title: str | None = None, page: int | None = None, per_page: int | None = None, non_archived: bool | None = None) -> Any`

List all issues for the currently authenticated user.

`GET /api/v4/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `get_issues_by_id(id: str) -> Any`

Retrieve an issue.

`GET /api/v4/issues/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_issues_time_estimate(id: str | int, issue_iid: int, body: dict[str, typing.Any]) -> Any`

Set the estimated time for an issue.

`POST /api/v4/projects/{id}/issues/{issue_iid}/time_estimate`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_issues_reset_time_estimate(id: str | int, issue_iid: int) -> Any`

Reset the estimated time for an issue.

`POST /api/v4/projects/{id}/issues/{issue_iid}/reset_time_estimate`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_issues_add_spent_time(id: str | int, issue_iid: int, body: dict[str, typing.Any]) -> Any`

Add spent time for an issue.

`POST /api/v4/projects/{id}/issues/{issue_iid}/add_spent_time`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_issues_reset_spent_time(id: str | int, issue_iid: int) -> Any`

Reset spent time for an issue.

`POST /api/v4/projects/{id}/issues/{issue_iid}/reset_spent_time`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_issues_time_stats(id: str | int, issue_iid: int) -> Any`

Retrieve time tracking stats for an issue.

`GET /api/v4/projects/{id}/issues/{issue_iid}/time_stats`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_related_merge_requests(id: str | int, issue_iid: int) -> Any`

List all merge requests related to an issue.

`GET /api/v4/projects/{id}/issues/{issue_iid}/related_merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_participants(id: str | int, issue_iid: int) -> Any`

List all participants in an issue.

`GET /api/v4/projects/{id}/issues/{issue_iid}/participants`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_user_agent_detail(id: str | int, issue_iid: int) -> Any`

Retrieve user agent details for an issue.

`GET /api/v4/projects/{id}/issues/{issue_iid}/user_agent_detail`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_links(id: str | int, issue_iid: int) -> Any`

List all issue links.

`GET /api/v4/projects/{id}/issues/{issue_iid}/links`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_issues_links(id: str | int, issue_iid: int, body: dict[str, typing.Any]) -> Any`

Create an issue link.

`POST /api/v4/projects/{id}/issues/{issue_iid}/links`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_issues_links_by_issue_link_id(id: str | int, issue_iid: int, issue_link_id: str | int) -> Any`

Retrieve an issue link.

`GET /api/v4/projects/{id}/issues/{issue_iid}/links/{issue_link_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_issues_links_by_issue_link_id(id: str | int, issue_iid: int, issue_link_id: str | int) -> Any`

Delete an issue link.

`DELETE /api/v4/projects/{id}/issues/{issue_iid}/links/{issue_link_id}`

- Flags: idempotent
- A step that uses it is safe: yes
