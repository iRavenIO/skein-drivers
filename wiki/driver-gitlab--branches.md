# Driver `gitlab`: Branches

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_repository_branches(id: str | int, page: int | None = None, per_page: int | None = None, search: str | None = None, regex: str | None = None, sort: str | None = None, page_token: str | None = None) -> Any`

List all repository branches.

`GET /api/v4/projects/{id}/repository/branches`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_branches(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a repository branch.

`POST /api/v4/projects/{id}/repository/branches`

- Flags: neither
- A step that uses it is safe: no

### `head_projects_repository_branches_by_branch(id: str | int, branch: str) -> Any`

Check if a branch exists.

`HEAD /api/v4/projects/{id}/repository/branches/{branch}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_branches_by_branch(id: str | int, branch: str) -> Any`

Retrieve a repository branch.

`GET /api/v4/projects/{id}/repository/branches/{branch}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_repository_branches_by_branch(id: str | int, branch: str) -> Any`

Delete a repository branch.

`DELETE /api/v4/projects/{id}/repository/branches/{branch}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_repository_branches_protect(id: str | int, branch: str, body: dict[str, typing.Any] | None = None) -> Any`

Protect a single branch.

`PUT /api/v4/projects/{id}/repository/branches/{branch}/protect`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_repository_branches_unprotect(id: str | int, branch: str) -> Any`

Unprotect a single branch.

`PUT /api/v4/projects/{id}/repository/branches/{branch}/unprotect`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_repository_merged_branches(id: str | int) -> Any`

Delete all merged branches.

`DELETE /api/v4/projects/{id}/repository/merged_branches`

- Flags: idempotent
- A step that uses it is safe: yes
