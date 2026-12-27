# Driver `github`: gists

[All groups](driver-github.md)

## Capabilities

### `gists_list(since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List gists for the authenticated user.

`GET /gists`

- Flags: read-only
- A step that uses it is safe: yes

### `gists_create(body: dict[str, typing.Any]) -> Any`

Create a gist.

`POST /gists`

- Flags: neither
- A step that uses it is safe: no

### `gists_list_public(since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List public gists.

`GET /gists/public`

- Flags: read-only
- A step that uses it is safe: yes

### `gists_list_starred(since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List starred gists.

`GET /gists/starred`

- Flags: read-only
- A step that uses it is safe: yes

### `gists_get(gist_id: str) -> Any`

Get a gist.

`GET /gists/{gist_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `gists_update(gist_id: str, body: dict[str, typing.Any]) -> Any`

Update a gist.

`PATCH /gists/{gist_id}`

- Flags: neither
- A step that uses it is safe: no

### `gists_delete(gist_id: str) -> Any`

Delete a gist.

`DELETE /gists/{gist_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `gists_list_comments(gist_id: str, per_page: int | None = None, page: int | None = None) -> Any`

List gist comments.

`GET /gists/{gist_id}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `gists_create_comment(gist_id: str, body: dict[str, typing.Any]) -> Any`

Create a gist comment.

`POST /gists/{gist_id}/comments`

- Flags: neither
- A step that uses it is safe: no

### `gists_get_comment(gist_id: str, comment_id: int) -> Any`

Get a gist comment.

`GET /gists/{gist_id}/comments/{comment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `gists_update_comment(gist_id: str, comment_id: int, body: dict[str, typing.Any]) -> Any`

Update a gist comment.

`PATCH /gists/{gist_id}/comments/{comment_id}`

- Flags: neither
- A step that uses it is safe: no

### `gists_delete_comment(gist_id: str, comment_id: int) -> Any`

Delete a gist comment.

`DELETE /gists/{gist_id}/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `gists_list_commits(gist_id: str, per_page: int | None = None, page: int | None = None) -> Any`

List gist commits.

`GET /gists/{gist_id}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `gists_list_forks(gist_id: str, per_page: int | None = None, page: int | None = None) -> Any`

List gist forks.

`GET /gists/{gist_id}/forks`

- Flags: read-only
- A step that uses it is safe: yes

### `gists_fork(gist_id: str) -> Any`

Fork a gist.

`POST /gists/{gist_id}/forks`

- Flags: neither
- A step that uses it is safe: no

### `gists_check_is_starred(gist_id: str) -> Any`

Check if a gist is starred.

`GET /gists/{gist_id}/star`

- Flags: read-only
- A step that uses it is safe: yes

### `gists_star(gist_id: str) -> Any`

Star a gist.

`PUT /gists/{gist_id}/star`

- Flags: idempotent
- A step that uses it is safe: yes

### `gists_unstar(gist_id: str) -> Any`

Unstar a gist.

`DELETE /gists/{gist_id}/star`

- Flags: idempotent
- A step that uses it is safe: yes

### `gists_get_revision(gist_id: str, sha: str) -> Any`

Get a gist revision.

`GET /gists/{gist_id}/{sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `gists_list_for_user(username: str, since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List gists for a user.

`GET /users/{username}/gists`

- Flags: read-only
- A step that uses it is safe: yes
