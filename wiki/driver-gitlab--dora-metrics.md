# Driver `gitlab`: DORA metrics

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_dora_metrics(id: str | int, metric: str, start_date: str | None = None, end_date: str | None = None, interval: str | None = None, environment_tiers: list[str] | None = None) -> Any`

Retrieve project-level DORA metrics.

`GET /api/v4/projects/{id}/dora/metrics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_dora_metrics(id: str, metric: str, start_date: str | None = None, end_date: str | None = None, interval: str | None = None, environment_tiers: list[str] | None = None) -> Any`

Retrieve group-level DORA metrics.

`GET /api/v4/groups/{id}/dora/metrics`

- Flags: read-only
- A step that uses it is safe: yes
