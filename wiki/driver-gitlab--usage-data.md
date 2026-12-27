# Driver `gitlab`: Usage data

[All groups](driver-gitlab.md)

## Capabilities

### `get_usage_data_queries() -> Any`

List all Service Ping SQL queries.

`GET /api/v4/usage_data/queries`

- Flags: read-only
- A step that uses it is safe: yes

### `get_usage_data_non_sql_metrics() -> Any`

List all non-SQL metrics.

`GET /api/v4/usage_data/non_sql_metrics`

- Flags: read-only
- A step that uses it is safe: yes

### `post_usage_data_increment_counter(body: dict[str, typing.Any]) -> Any`

Track usage data event.

`POST /api/v4/usage_data/increment_counter`

- Flags: neither
- A step that uses it is safe: no

### `post_usage_data_increment_unique_users(body: dict[str, typing.Any]) -> Any`

Track usage data event for the current user.

`POST /api/v4/usage_data/increment_unique_users`

- Flags: neither
- A step that uses it is safe: no

### `post_usage_data_track_events(body: dict[str, typing.Any]) -> Any`

Track multiple internal GitLab events.

`POST /api/v4/usage_data/track_events`

- Flags: neither
- A step that uses it is safe: no

### `post_usage_data_track_event(body: dict[str, typing.Any]) -> Any`

Track an internal GitLab event.

`POST /api/v4/usage_data/track_event`

- Flags: neither
- A step that uses it is safe: no

### `get_usage_data_service_ping() -> Any`

Retrieve Service Ping payload.

`GET /api/v4/usage_data/service_ping`

- Flags: read-only
- A step that uses it is safe: yes
