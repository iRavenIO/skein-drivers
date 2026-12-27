# Driver `gitlab`: Milestones

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_milestones(id: str | int, state: str | None = None, iids: list[int] | None = None, title: str | None = None, search: str | None = None, search_title: str | None = None, include_parent_milestones: bool | None = None, include_ancestors: bool | None = None, updated_before: str | None = None, updated_after: str | None = None, containing_date: str | None = None, start_date: str | None = None, end_date: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all project milestones.

`GET /api/v4/projects/{id}/milestones`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_milestones(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a project milestone.

`POST /api/v4/projects/{id}/milestones`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_milestones_by_milestone_id(id: str | int, milestone_id: int) -> Any`

Retrieve a project milestone.

`GET /api/v4/projects/{id}/milestones/{milestone_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_milestones_by_milestone_id(id: str | int, milestone_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a project milestone.

`PUT /api/v4/projects/{id}/milestones/{milestone_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_milestones_by_milestone_id(id: str | int, milestone_id: int) -> Any`

Delete a project milestone.

`DELETE /api/v4/projects/{id}/milestones/{milestone_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_milestones_issues(id: str | int, milestone_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all issues for a project milestone.

`GET /api/v4/projects/{id}/milestones/{milestone_id}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_milestones_merge_requests(id: str | int, milestone_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all merge requests for a project milestone.

`GET /api/v4/projects/{id}/milestones/{milestone_id}/merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_milestones_promote(id: str | int, milestone_id: int) -> Any`

Promote a project milestone to a group milestone.

`POST /api/v4/projects/{id}/milestones/{milestone_id}/promote`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_milestones_burndown_events(id: str | int, milestone_id: int) -> Any`

List all burndown chart events for a milestone.

`GET /api/v4/projects/{id}/milestones/{milestone_id}/burndown_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_milestones(id: str, state: str | None = None, iids: list[int] | None = None, title: str | None = None, search: str | None = None, search_title: str | None = None, include_parent_milestones: bool | None = None, include_ancestors: bool | None = None, updated_before: str | None = None, updated_after: str | None = None, containing_date: str | None = None, start_date: str | None = None, end_date: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None, include_descendants: bool | None = None) -> Any`

List all group milestones.

`GET /api/v4/groups/{id}/milestones`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_milestones(id: str, body: dict[str, typing.Any]) -> Any`

Create a group milestone.

`POST /api/v4/groups/{id}/milestones`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_milestones_by_milestone_id(id: str, milestone_id: int) -> Any`

Retrieve a group milestone.

`GET /api/v4/groups/{id}/milestones/{milestone_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_milestones_by_milestone_id(id: str, milestone_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a group milestone.

`PUT /api/v4/groups/{id}/milestones/{milestone_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_milestones_by_milestone_id(id: str, milestone_id: int) -> Any`

Delete a group milestone.

`DELETE /api/v4/groups/{id}/milestones/{milestone_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_milestones_issues(id: str, milestone_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all issues assigned to a single milestone.

`GET /api/v4/groups/{id}/milestones/{milestone_id}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_milestones_merge_requests(id: str, milestone_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all merge requests assigned to a single milestone.

`GET /api/v4/groups/{id}/milestones/{milestone_id}/merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_milestones_burndown_events(id: str, milestone_id: int) -> Any`

List all burndown chart events for a milestone.

`GET /api/v4/groups/{id}/milestones/{milestone_id}/burndown_events`

- Flags: read-only
- A step that uses it is safe: yes
