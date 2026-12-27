# Driver `gitlab`: Repositories

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_repository_tree(id: str | int, ref: str | None = None, path: str | None = None, recursive: bool | None = None, with_last_commit: bool | None = None, page: int | None = None, per_page: int | None = None, pagination: str | None = None, page_token: str | None = None) -> Any`

List all repository trees in a project.

`GET /api/v4/projects/{id}/repository/tree`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_blobs_raw(id: str | int, sha: str) -> Any`

Retrieve raw blob content.

`GET /api/v4/projects/{id}/repository/blobs/{sha}/raw`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_blobs_by_sha(id: str | int, sha: str) -> Any`

Retrieve a blob from a repository.

`GET /api/v4/projects/{id}/repository/blobs/{sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_archive(id: str | int, sha: str | None = None, ref_type: str | None = None, format: str | None = None, path: str | None = None, include_lfs_blobs: bool | None = None, exclude_paths: list[str] | None = None) -> Any`

Retrieve file archive from a repository.

`GET /api/v4/projects/{id}/repository/archive`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_compare(id: str | int, from_: str, to: str, from_project_id: int | None = None, straight: bool | None = None, unidiff: bool | None = None) -> Any`

Compare branches, tags, or commits.

`GET /api/v4/projects/{id}/repository/compare`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_health(id: str | int, generate: bool | None = None) -> Any`

Retrieve repository health statistics.

`GET /api/v4/projects/{id}/repository/health`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_contributors(id: str | int, page: int | None = None, per_page: int | None = None, ref: str | None = None, order_by: str | None = None, sort: str | None = None) -> Any`

Retrieve contributors metrics.

`GET /api/v4/projects/{id}/repository/contributors`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_merge_base(id: str | int, refs: list[str]) -> Any`

Retrieve a merge base.

`GET /api/v4/projects/{id}/repository/merge_base`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_blobs_batch(id: str | int, body: dict[str, typing.Any]) -> Any`

Get contents of multiple files in a single request.

`POST /api/v4/projects/{id}/repository/blobs/batch`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_repository_changed_paths(id: str | int, from_: str, to: str, find_renames: bool | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List files changed between two commits.

`GET /api/v4/projects/{id}/repository/changed_paths`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_diverging_commits(id: str | int, from_: str, to: str, max_count: int | None = None) -> Any`

Retrieve diverging commit counts between two refs.

`GET /api/v4/projects/{id}/repository/diverging_commits`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_diff_stats(id: str | int, from_: str, to: str, page: int | None = None, per_page: int | None = None) -> Any`

Get diff statistics between two commits.

`GET /api/v4/projects/{id}/repository/diff_stats`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_changelog(id: str | int, version: str, from_: str | None = None, to: str | None = None, date: str | None = None, trailer: str | None = None, config_file: str | None = None, config_file_ref: str | None = None) -> Any`

Generate changelog data.

`GET /api/v4/projects/{id}/repository/changelog`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_changelog(id: str | int, body: dict[str, typing.Any]) -> Any`

Add changelog data to file.

`POST /api/v4/projects/{id}/repository/changelog`

- Flags: neither
- A step that uses it is safe: no
