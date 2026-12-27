# Driver `gitlab`: Metric images

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_issues_metric_images_authorize(id: str | int, issue_iid: int) -> Any`

Authorize metric image upload.

`POST /api/v4/projects/{id}/issues/{issue_iid}/metric_images/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_issues_metric_images(id: str | int, issue_iid: int, body: dict[str, typing.Any]) -> Any`

Upload a metric image for an incident.

`POST /api/v4/projects/{id}/issues/{issue_iid}/metric_images`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_issues_metric_images(id: str | int, issue_iid: int) -> Any`

List all metric images for an incident.

`GET /api/v4/projects/{id}/issues/{issue_iid}/metric_images`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_issues_metric_images_by_metric_image_id(id: str | int, issue_iid: int, metric_image_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a metric image for an incident.

`PUT /api/v4/projects/{id}/issues/{issue_iid}/metric_images/{metric_image_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_issues_metric_images_by_metric_image_id(id: str | int, issue_iid: int, metric_image_id: int) -> Any`

Delete a metric image from an incident.

`DELETE /api/v4/projects/{id}/issues/{issue_iid}/metric_images/{metric_image_id}`

- Flags: idempotent
- A step that uses it is safe: yes
