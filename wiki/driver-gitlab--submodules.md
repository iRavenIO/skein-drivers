# Driver `gitlab`: Submodules

[All groups](driver-gitlab.md)

## Capabilities

### `put_projects_repository_submodules_by_submodule(id: str, submodule: str, body: dict[str, typing.Any]) -> Any`

Update a submodule reference.

`PUT /api/v4/projects/{id}/repository/submodules/{submodule}`

- Flags: idempotent
- A step that uses it is safe: yes
