# Driver `github`: search

[All groups](driver-github.md)

## Capabilities

### `search_code(q: str, sort: str | None = None, order: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

Search code.

`GET /search/code`

- Flags: read-only
- A step that uses it is safe: yes

### `search_commits(q: str, sort: str | None = None, order: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

Search commits.

`GET /search/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `search_issues_and_pull_requests(q: str, sort: str | None = None, order: str | None = None, per_page: int | None = None, page: int | None = None, advanced_search: str | None = None, search_type: str | None = None) -> Any`

Search issues and pull requests.

`GET /search/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `search_labels(repository_id: int, q: str, sort: str | None = None, order: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

Search labels.

`GET /search/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `search_repos(q: str, sort: str | None = None, order: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

Search repositories.

`GET /search/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `search_topics(q: str, per_page: int | None = None, page: int | None = None) -> Any`

Search topics.

`GET /search/topics`

- Flags: read-only
- A step that uses it is safe: yes

### `search_users(q: str, sort: str | None = None, order: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

Search users.

`GET /search/users`

- Flags: read-only
- A step that uses it is safe: yes
