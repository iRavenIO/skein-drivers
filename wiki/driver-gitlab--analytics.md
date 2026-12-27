# Driver `gitlab`: Analytics

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_analytics_deployment_frequency(id: str | int, environment: str, from_: str, to: str | None = None, interval: str | None = None) -> Any`

List deployment frequencies for the project.

`GET /api/v4/projects/{id}/analytics/deployment_frequency`

- Flags: read-only
- A step that uses it is safe: yes

### `get_analytics_group_activity_issues_count(group_path: str) -> Any`

Retrieve count of recently created issues for a group.

`GET /api/v4/analytics/group_activity/issues_count`

- Flags: read-only
- A step that uses it is safe: yes

### `get_analytics_group_activity_merge_requests_count(group_path: str) -> Any`

Retrieve count of recently created merge requests for a group.

`GET /api/v4/analytics/group_activity/merge_requests_count`

- Flags: read-only
- A step that uses it is safe: yes

### `get_analytics_group_activity_new_members_count(group_path: str) -> Any`

Retrieve count of members recently added to a group.

`GET /api/v4/analytics/group_activity/new_members_count`

- Flags: read-only
- A step that uses it is safe: yes
