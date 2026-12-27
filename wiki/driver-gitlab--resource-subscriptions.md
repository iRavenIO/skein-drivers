# Driver `gitlab`: Resource subscriptions

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_merge_requests_subscribe(id: str, subscribable_id: str) -> Any`

Subscribe to a merge request.

`POST /api/v4/projects/{id}/merge_requests/{subscribable_id}/subscribe`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_merge_requests_unsubscribe(id: str, subscribable_id: str) -> Any`

Unsubscribe to a merge request.

`POST /api/v4/projects/{id}/merge_requests/{subscribable_id}/unsubscribe`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_issues_subscribe(id: str, subscribable_id: str) -> Any`

Subscribe to an issue.

`POST /api/v4/projects/{id}/issues/{subscribable_id}/subscribe`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_issues_unsubscribe(id: str, subscribable_id: str) -> Any`

Unsubscribe to an issue.

`POST /api/v4/projects/{id}/issues/{subscribable_id}/unsubscribe`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_labels_subscribe(id: str, subscribable_id: str) -> Any`

Subscribe to a project label.

`POST /api/v4/projects/{id}/labels/{subscribable_id}/subscribe`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_labels_unsubscribe(id: str, subscribable_id: str) -> Any`

Unsubscribe to a project label.

`POST /api/v4/projects/{id}/labels/{subscribable_id}/unsubscribe`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_labels_subscribe(id: str, subscribable_id: str) -> Any`

Subscribe to a group label.

`POST /api/v4/groups/{id}/labels/{subscribable_id}/subscribe`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_labels_unsubscribe(id: str, subscribable_id: str) -> Any`

Unsubscribe to a group label.

`POST /api/v4/groups/{id}/labels/{subscribable_id}/unsubscribe`

- Flags: neither
- A step that uses it is safe: no
