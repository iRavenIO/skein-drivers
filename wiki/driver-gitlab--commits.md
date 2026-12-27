# Driver `gitlab`: Commits

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_repository_commits(id: str | int, ref_name: str | None = None, since: str | None = None, until: str | None = None, path: str | None = None, follow: bool | None = None, author: str | None = None, all: bool | None = None, with_stats: bool | None = None, first_parent: bool | None = None, order: str | None = None, trailers: bool | None = None, page: int | None = None, per_page: int | None = None, pagination: str | None = None, page_token: str | None = None) -> Any`

List all repository commits.

`GET /api/v4/projects/{id}/repository/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_commits(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a commit.

`POST /api/v4/projects/{id}/repository/commits`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_repository_commits_by_sha(id: str | int, sha: str, stats: bool | None = None) -> Any`

Retrieve a commit.

`GET /api/v4/projects/{id}/repository/commits/{sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_commits_diff(id: str | int, sha: str, page: int | None = None, per_page: int | None = None, unidiff: bool | None = None) -> Any`

Retrieve a commit diff.

`GET /api/v4/projects/{id}/repository/commits/{sha}/diff`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_commits_comments(id: str | int, sha: str, page: int | None = None, per_page: int | None = None) -> Any`

List all commit comments.

`GET /api/v4/projects/{id}/repository/commits/{sha}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_commits_comments(id: str | int, sha: str, body: dict[str, typing.Any]) -> Any`

Create a comment on a commit.

`POST /api/v4/projects/{id}/repository/commits/{sha}/comments`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_repository_commits_sequence(id: str | int, sha: str, first_parent: bool | None = None) -> Any`

Retrieve a commit sequence.

`GET /api/v4/projects/{id}/repository/commits/{sha}/sequence`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_commits_cherry_pick(id: str | int, sha: str, body: dict[str, typing.Any]) -> Any`

Cherry-pick a commit.

`POST /api/v4/projects/{id}/repository/commits/{sha}/cherry_pick`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_repository_commits_revert(id: str | int, sha: str, body: dict[str, typing.Any]) -> Any`

Revert a commit.

`POST /api/v4/projects/{id}/repository/commits/{sha}/revert`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_repository_commits_refs(id: str | int, sha: str, type: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all references a commit is pushed to.

`GET /api/v4/projects/{id}/repository/commits/{sha}/refs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_commits_merge_requests(id: str | int, sha: str, state: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all merge requests associated with a commit.

`GET /api/v4/projects/{id}/repository/commits/{sha}/merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_commits_signature(id: str | int, sha: str) -> Any`

Retrieve a commit signature.

`GET /api/v4/projects/{id}/repository/commits/{sha}/signature`

- Flags: read-only
- A step that uses it is safe: yes
