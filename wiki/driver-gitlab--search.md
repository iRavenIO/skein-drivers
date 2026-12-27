# Driver `gitlab`: Search

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_search_semantic(id: str | int, q: str, directory_path: str | None = None, knn: int | None = None, limit: int | None = None) -> Any`

Search project code using natural language.

`GET /api/v4/projects/{id}/search/semantic`

- Flags: read-only
- A step that uses it is safe: yes

### `get_admin_search_migrations() -> Any`

List all advanced search migrations.

`GET /api/v4/admin/search/migrations`

- Flags: read-only
- A step that uses it is safe: yes

### `get_admin_search_migrations_by_migration_id(migration_id: int | str) -> Any`

Retrieve an advanced search migration.

`GET /api/v4/admin/search/migrations/{migration_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_search(search: str, scope: str, state: str | None = None, confidential: bool | None = None, type: list[str] | None = None, include_archived: bool | None = None, fields: list[str] | None = None, exclude_forks: bool | None = None, num_context_lines: int | None = None, regex: bool | None = None, source_branch: str | None = None, target_branch: str | None = None, author_username: str | None = None, label_name: list[str] | None = None, not_: dict[str, typing.Any] | None = None, not_source_branch: str | None = None, not_target_branch: str | None = None, not_author_username: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

Search an instance.

`GET /api/v4/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_search(id: str | int, search: str, scope: str, state: str | None = None, confidential: bool | None = None, type: list[str] | None = None, include_archived: bool | None = None, fields: list[str] | None = None, exclude_forks: bool | None = None, num_context_lines: int | None = None, regex: bool | None = None, source_branch: str | None = None, target_branch: str | None = None, author_username: str | None = None, label_name: list[str] | None = None, not_: dict[str, typing.Any] | None = None, not_source_branch: str | None = None, not_target_branch: str | None = None, not_author_username: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

Search on GitLab within a group.

`GET /api/v4/groups/{id}/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_search(id: str | int, search: str, scope: str, ref: str | None = None, state: str | None = None, confidential: bool | None = None, type: list[str] | None = None, fields: list[str] | None = None, num_context_lines: int | None = None, regex: bool | None = None, source_branch: str | None = None, target_branch: str | None = None, author_username: str | None = None, label_name: list[str] | None = None, not_: dict[str, typing.Any] | None = None, not_source_branch: str | None = None, not_target_branch: str | None = None, not_author_username: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

Search a project.

`GET /api/v4/projects/{id}/search`

- Flags: read-only
- A step that uses it is safe: yes
