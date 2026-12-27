# Driver `gitlab`: To-dos

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_merge_requests_todo(id: str, merge_request_iid: int) -> Any`

Create a to-do item for an issuable.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/todo`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_issues_todo(id: str, issue_iid: int) -> Any`

Create a to-do item for an issuable.

`POST /api/v4/projects/{id}/issues/{issue_iid}/todo`

- Flags: neither
- A step that uses it is safe: no

### `get_todos(page: int | None = None, per_page: int | None = None, action: str | None = None, author_id: int | None = None, project_id: int | None = None, group_id: int | None = None, state: str | None = None, type: str | None = None) -> Any`

List all to-do items.

`GET /api/v4/todos`

- Flags: read-only
- A step that uses it is safe: yes

### `post_todos_by_id_mark_as_done(id: int) -> Any`

Mark a to-do item as done.

`POST /api/v4/todos/{id}/mark_as_done`

- Flags: neither
- A step that uses it is safe: no

### `post_todos_mark_as_done() -> Any`

Mark all to-do items as done.

`POST /api/v4/todos/mark_as_done`

- Flags: neither
- A step that uses it is safe: no
