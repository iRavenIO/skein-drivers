# Driver `github`: git

[All groups](driver-github.md)

## Capabilities

### `git_create_blob(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a blob.

`POST /repos/{owner}/{repo}/git/blobs`

- Flags: neither
- A step that uses it is safe: no

### `git_get_blob(owner: str, repo: str, file_sha: str) -> Any`

Get a blob.

`GET /repos/{owner}/{repo}/git/blobs/{file_sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `git_create_commit(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a commit.

`POST /repos/{owner}/{repo}/git/commits`

- Flags: neither
- A step that uses it is safe: no

### `git_get_commit(owner: str, repo: str, commit_sha: str) -> Any`

Get a commit object.

`GET /repos/{owner}/{repo}/git/commits/{commit_sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `git_list_matching_refs(owner: str, repo: str, ref: str) -> Any`

List matching references.

`GET /repos/{owner}/{repo}/git/matching-refs/{ref}`

- Flags: read-only
- A step that uses it is safe: yes

### `git_get_ref(owner: str, repo: str, ref: str) -> Any`

Get a reference.

`GET /repos/{owner}/{repo}/git/ref/{ref}`

- Flags: read-only
- A step that uses it is safe: yes

### `git_create_ref(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a reference.

`POST /repos/{owner}/{repo}/git/refs`

- Flags: neither
- A step that uses it is safe: no

### `git_update_ref(owner: str, repo: str, ref: str, body: dict[str, typing.Any]) -> Any`

Update a reference.

`PATCH /repos/{owner}/{repo}/git/refs/{ref}`

- Flags: neither
- A step that uses it is safe: no

### `git_delete_ref(owner: str, repo: str, ref: str) -> Any`

Delete a reference.

`DELETE /repos/{owner}/{repo}/git/refs/{ref}`

- Flags: idempotent
- A step that uses it is safe: yes

### `git_create_tag(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a tag object.

`POST /repos/{owner}/{repo}/git/tags`

- Flags: neither
- A step that uses it is safe: no

### `git_get_tag(owner: str, repo: str, tag_sha: str) -> Any`

Get a tag.

`GET /repos/{owner}/{repo}/git/tags/{tag_sha}`

- Flags: read-only
- A step that uses it is safe: yes

### `git_create_tree(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a tree.

`POST /repos/{owner}/{repo}/git/trees`

- Flags: neither
- A step that uses it is safe: no

### `git_get_tree(owner: str, repo: str, tree_sha: str, recursive: str | None = None) -> Any`

Get a tree.

`GET /repos/{owner}/{repo}/git/trees/{tree_sha}`

- Flags: read-only
- A step that uses it is safe: yes
