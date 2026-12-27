# Driver `gitlab`: Projects job token scope

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_job_token_scope(id: str | int) -> Any`

Retrieve the CI/CD job token access settings for a project.

`GET /api/v4/projects/{id}/job_token_scope`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_projects_job_token_scope(id: str | int, body: dict[str, typing.Any]) -> Any`

Update the CI/CD job token access settings for a project.

`PATCH /api/v4/projects/{id}/job_token_scope`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_job_token_scope_allowlist(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all projects in a CI/CD job token allowlist.

`GET /api/v4/projects/{id}/job_token_scope/allowlist`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_job_token_scope_allowlist(id: int, body: dict[str, typing.Any]) -> Any`

Add a project to a CI/CD job token allowlist.

`POST /api/v4/projects/{id}/job_token_scope/allowlist`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_job_token_scope_groups_allowlist(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all groups in a CI/CD job token allowlist.

`GET /api/v4/projects/{id}/job_token_scope/groups_allowlist`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_job_token_scope_groups_allowlist(id: int, body: dict[str, typing.Any]) -> Any`

Add a group to a CI/CD job token allowlist.

`POST /api/v4/projects/{id}/job_token_scope/groups_allowlist`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_job_token_scope_groups_allowlist_by_target_group_id(id: int, target_group_id: int) -> Any`

Delete a group from a CI/CD job token allowlist.

`DELETE /api/v4/projects/{id}/job_token_scope/groups_allowlist/{target_group_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_job_token_scope_allowlist_by_target_project_id(id: int, target_project_id: int) -> Any`

Delete a project from a CI/CD job token allowlist.

`DELETE /api/v4/projects/{id}/job_token_scope/allowlist/{target_project_id}`

- Flags: idempotent
- A step that uses it is safe: yes
