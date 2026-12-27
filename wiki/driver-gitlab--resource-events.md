# Driver `gitlab`: Resource events

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_issues_resource_iteration_events(id: str | int, eventable_id: int | str, page: int | None = None, per_page: int | None = None) -> Any`

List all issue iteration events.

`GET /api/v4/projects/{id}/issues/{eventable_id}/resource_iteration_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_resource_iteration_events_by_event_id(id: str | int, eventable_id: int | str, event_id: str) -> Any`

Retrieve an issue iteration event.

`GET /api/v4/projects/{id}/issues/{eventable_id}/resource_iteration_events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_resource_weight_events(id: str | int, eventable_id: int | str, page: int | None = None, per_page: int | None = None) -> Any`

List all project issue weight events.

`GET /api/v4/projects/{id}/issues/{eventable_id}/resource_weight_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_resource_weight_events_by_event_id(id: str | int, eventable_id: int | str, event_id: str) -> Any`

Retrieve single issue weight event.

`GET /api/v4/projects/{id}/issues/{eventable_id}/resource_weight_events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_resource_state_events(id: str, eventable_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all project issue state events.

`GET /api/v4/projects/{id}/issues/{eventable_id}/resource_state_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_resource_state_events_by_event_id(id: str, eventable_id: int, event_id: int) -> Any`

Retrieve an issue state event.

`GET /api/v4/projects/{id}/issues/{eventable_id}/resource_state_events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_resource_state_events(id: str, eventable_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all project merge request state events.

`GET /api/v4/projects/{id}/merge_requests/{eventable_id}/resource_state_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_resource_state_events_by_event_id(id: str, eventable_id: int, event_id: int) -> Any`

Retrieve a merge request state event.

`GET /api/v4/projects/{id}/merge_requests/{eventable_id}/resource_state_events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_epics_resource_state_events(id: str, eventable_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all group epic state events.

`GET /api/v4/groups/{id}/epics/{eventable_id}/resource_state_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_epics_resource_state_events_by_event_id(id: str, eventable_id: int, event_id: int) -> Any`

Retrieve an epic state event.

`GET /api/v4/groups/{id}/epics/{eventable_id}/resource_state_events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_resource_label_events(id: str, eventable_id: int | str, page: int | None = None, per_page: int | None = None) -> Any`

List all project issue label events.

`GET /api/v4/projects/{id}/issues/{eventable_id}/resource_label_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_resource_label_events_by_event_id(id: str, eventable_id: int | str, event_id: str) -> Any`

Retrieve an issue label event.

`GET /api/v4/projects/{id}/issues/{eventable_id}/resource_label_events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_resource_label_events(id: str, eventable_id: int | str, page: int | None = None, per_page: int | None = None) -> Any`

List all project merge request label events.

`GET /api/v4/projects/{id}/merge_requests/{eventable_id}/resource_label_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_resource_label_events_by_event_id(id: str, eventable_id: int | str, event_id: str) -> Any`

Retrieve a merge request label event.

`GET /api/v4/projects/{id}/merge_requests/{eventable_id}/resource_label_events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_epics_resource_label_events(id: str, eventable_id: int | str, page: int | None = None, per_page: int | None = None) -> Any`

List all group epic label events.

`GET /api/v4/groups/{id}/epics/{eventable_id}/resource_label_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_epics_resource_label_events_by_event_id(id: str, eventable_id: int | str, event_id: str) -> Any`

Retrieve an epic label event.

`GET /api/v4/groups/{id}/epics/{eventable_id}/resource_label_events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_resource_milestone_events(id: str | int, eventable_id: int | str, page: int | None = None, per_page: int | None = None) -> Any`

List all project issue milestone events.

`GET /api/v4/projects/{id}/issues/{eventable_id}/resource_milestone_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_issues_resource_milestone_events_by_event_id(id: str | int, eventable_id: int | str, event_id: str) -> Any`

Retrieve an issue milestone event.

`GET /api/v4/projects/{id}/issues/{eventable_id}/resource_milestone_events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_resource_milestone_events(id: str | int, eventable_id: int | str, page: int | None = None, per_page: int | None = None) -> Any`

List all project merge request milestone events.

`GET /api/v4/projects/{id}/merge_requests/{eventable_id}/resource_milestone_events`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_merge_requests_resource_milestone_events_by_event_id(id: str | int, eventable_id: int | str, event_id: str) -> Any`

Retrieve a merge request milestone event.

`GET /api/v4/projects/{id}/merge_requests/{eventable_id}/resource_milestone_events/{event_id}`

- Flags: read-only
- A step that uses it is safe: yes
