# Driver `gitlab`: Code review analytics

[All groups](driver-gitlab.md)

## Capabilities

### `get_analytics_code_review(project_id: int, label_name: list[str] | None = None, milestone_title: str | None = None, page: int | None = None, per_page: int | None = None, not_: dict[str, typing.Any] | None = None, not_label_name: list[str] | None = None, not_milestone_title: str | None = None) -> Any`

List code review information about project.

`GET /api/v4/analytics/code_review`

- Flags: read-only
- A step that uses it is safe: yes
