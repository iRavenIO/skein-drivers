# Driver `gitlab`: Project templates

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_templates_by_type(id: str | int, type: str, page: int | None = None, per_page: int | None = None) -> Any`

List all templates of a particular type.

`GET /api/v4/projects/{id}/templates/{type}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_templates_by_name(id: str | int, type: str, name: str, source_template_project_id: int | None = None, project: str | None = None, fullname: str | None = None) -> Any`

Retrieve a template of a particular type.

`GET /api/v4/projects/{id}/templates/{type}/{name}`

- Flags: read-only
- A step that uses it is safe: yes
