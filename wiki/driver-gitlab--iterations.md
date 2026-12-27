# Driver `gitlab`: Iterations

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_iterations(id: str | int, state: str | None = None, search: str | None = None, in_: list[str] | None = None, include_ancestors: bool | None = None, include_descendants: bool | None = None, updated_before: str | None = None, updated_after: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all project iterations.

`GET /api/v4/projects/{id}/iterations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_iterations(id: str, state: str | None = None, search: str | None = None, in_: list[str] | None = None, include_ancestors: bool | None = None, include_descendants: bool | None = None, updated_before: str | None = None, updated_after: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all group iterations.

`GET /api/v4/groups/{id}/iterations`

- Flags: read-only
- A step that uses it is safe: yes
