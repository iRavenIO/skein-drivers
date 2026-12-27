# Driver `gitlab`: Storage moves

[All groups](driver-gitlab.md)

## Capabilities

### `get_group_repository_storage_moves(page: int | None = None, per_page: int | None = None) -> Any`

List all group repository storage moves.

`GET /api/v4/group_repository_storage_moves`

- Flags: read-only
- A step that uses it is safe: yes

### `post_group_repository_storage_moves(body: dict[str, typing.Any]) -> Any`

Create group repository storage moves for a storage shard.

`POST /api/v4/group_repository_storage_moves`

- Flags: neither
- A step that uses it is safe: no

### `get_group_repository_storage_moves_by_repository_storage_move_id(repository_storage_move_id: int) -> Any`

Retrieve a group repository storage move.

`GET /api/v4/group_repository_storage_moves/{repository_storage_move_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_repository_storage_moves(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all repository storage moves for a group.

`GET /api/v4/groups/{id}/repository_storage_moves`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_repository_storage_moves(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a group repository storage move.

`POST /api/v4/groups/{id}/repository_storage_moves`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_repository_storage_moves_by_repository_storage_move_id(id: str, repository_storage_move_id: int) -> Any`

Retrieve a repository storage move for a group.

`GET /api/v4/groups/{id}/repository_storage_moves/{repository_storage_move_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_snippet_repository_storage_moves(page: int | None = None, per_page: int | None = None) -> Any`

List all snippet repository storage moves.

`GET /api/v4/snippet_repository_storage_moves`

- Flags: read-only
- A step that uses it is safe: yes

### `post_snippet_repository_storage_moves(body: dict[str, typing.Any]) -> Any`

Schedule repository storage moves for all snippets on a storage shard.

`POST /api/v4/snippet_repository_storage_moves`

- Flags: neither
- A step that uses it is safe: no

### `get_snippet_repository_storage_moves_by_repository_storage_move_id(repository_storage_move_id: int) -> Any`

Retrieve a snippet repository storage move.

`GET /api/v4/snippet_repository_storage_moves/{repository_storage_move_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_snippets_repository_storage_moves(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all repository storage moves for a snippet.

`GET /api/v4/snippets/{id}/repository_storage_moves`

- Flags: read-only
- A step that uses it is safe: yes

### `post_snippets_repository_storage_moves(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Schedule a repository storage move for a snippet.

`POST /api/v4/snippets/{id}/repository_storage_moves`

- Flags: neither
- A step that uses it is safe: no

### `get_snippets_repository_storage_moves_by_repository_storage_move_id(id: str, repository_storage_move_id: int) -> Any`

Retrieve a repository storage move for a snippet.

`GET /api/v4/snippets/{id}/repository_storage_moves/{repository_storage_move_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_repository_storage_moves(page: int | None = None, per_page: int | None = None) -> Any`

List all project repository storage moves.

`GET /api/v4/project_repository_storage_moves`

- Flags: read-only
- A step that uses it is safe: yes

### `post_project_repository_storage_moves(body: dict[str, typing.Any]) -> Any`

Create repository storage moves for all projects on a storage shard.

`POST /api/v4/project_repository_storage_moves`

- Flags: neither
- A step that uses it is safe: no

### `get_project_repository_storage_moves_by_repository_storage_move_id(repository_storage_move_id: int) -> Any`

Retrieve a project repository storage move.

`GET /api/v4/project_repository_storage_moves/{repository_storage_move_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_storage_moves(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all repository storage moves for a project.

`GET /api/v4/projects/{id}/repository_storage_moves`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_storage_moves(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create a repository storage move for a project.

`POST /api/v4/projects/{id}/repository_storage_moves`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_repository_storage_moves_by_repository_storage_move_id(id: str | int, repository_storage_move_id: int) -> Any`

Retrieve a repository storage move for a project.

`GET /api/v4/projects/{id}/repository_storage_moves/{repository_storage_move_id}`

- Flags: read-only
- A step that uses it is safe: yes
