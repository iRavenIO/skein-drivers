# Driver `gitlab`: Alert management

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_alert_management_alerts_metric_images_authorize(id: str | int, alert_iid: int) -> Any`

Workhorse authorize metric image file upload.

`POST /api/v4/projects/{id}/alert_management_alerts/{alert_iid}/metric_images/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_alert_management_alerts_metric_images(id: str | int, alert_iid: int, body: dict[str, typing.Any]) -> Any`

Upload a metric image.

`POST /api/v4/projects/{id}/alert_management_alerts/{alert_iid}/metric_images`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_alert_management_alerts_metric_images(id: str | int, alert_iid: int) -> Any`

List all metric images.

`GET /api/v4/projects/{id}/alert_management_alerts/{alert_iid}/metric_images`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_alert_management_alerts_metric_images_by_metric_image_id(id: str | int, alert_iid: int, metric_image_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a metric image.

`PUT /api/v4/projects/{id}/alert_management_alerts/{alert_iid}/metric_images/{metric_image_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_alert_management_alerts_metric_images_by_metric_image_id(id: str | int, alert_iid: int, metric_image_id: int) -> Any`

Delete a metric image.

`DELETE /api/v4/projects/{id}/alert_management_alerts/{alert_iid}/metric_images/{metric_image_id}`

- Flags: idempotent
- A step that uses it is safe: yes
