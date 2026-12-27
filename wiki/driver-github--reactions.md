# Driver `github`: reactions

[All groups](driver-github.md)

## Capabilities

### `reactions_list_for_commit_comment(owner: str, repo: str, comment_id: int, content: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List reactions for a commit comment.

`GET /repos/{owner}/{repo}/comments/{comment_id}/reactions`

- Flags: read-only
- A step that uses it is safe: yes

### `reactions_create_for_commit_comment(owner: str, repo: str, comment_id: int, body: dict[str, typing.Any]) -> Any`

Create reaction for a commit comment.

`POST /repos/{owner}/{repo}/comments/{comment_id}/reactions`

- Flags: neither
- A step that uses it is safe: no

### `reactions_delete_for_commit_comment(owner: str, repo: str, comment_id: int, reaction_id: int) -> Any`

Delete a commit comment reaction.

`DELETE /repos/{owner}/{repo}/comments/{comment_id}/reactions/{reaction_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `reactions_list_for_issue_comment(owner: str, repo: str, comment_id: int, content: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List reactions for an issue comment.

`GET /repos/{owner}/{repo}/issues/comments/{comment_id}/reactions`

- Flags: read-only
- A step that uses it is safe: yes

### `reactions_create_for_issue_comment(owner: str, repo: str, comment_id: int, body: dict[str, typing.Any]) -> Any`

Create reaction for an issue comment.

`POST /repos/{owner}/{repo}/issues/comments/{comment_id}/reactions`

- Flags: neither
- A step that uses it is safe: no

### `reactions_delete_for_issue_comment(owner: str, repo: str, comment_id: int, reaction_id: int) -> Any`

Delete an issue comment reaction.

`DELETE /repos/{owner}/{repo}/issues/comments/{comment_id}/reactions/{reaction_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `reactions_list_for_issue(owner: str, repo: str, issue_number: int, content: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List reactions for an issue.

`GET /repos/{owner}/{repo}/issues/{issue_number}/reactions`

- Flags: read-only
- A step that uses it is safe: yes

### `reactions_create_for_issue(owner: str, repo: str, issue_number: int, body: dict[str, typing.Any]) -> Any`

Create reaction for an issue.

`POST /repos/{owner}/{repo}/issues/{issue_number}/reactions`

- Flags: neither
- A step that uses it is safe: no

### `reactions_delete_for_issue(owner: str, repo: str, issue_number: int, reaction_id: int) -> Any`

Delete an issue reaction.

`DELETE /repos/{owner}/{repo}/issues/{issue_number}/reactions/{reaction_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `reactions_list_for_pull_request_review_comment(owner: str, repo: str, comment_id: int, content: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List reactions for a pull request review comment.

`GET /repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions`

- Flags: read-only
- A step that uses it is safe: yes

### `reactions_create_for_pull_request_review_comment(owner: str, repo: str, comment_id: int, body: dict[str, typing.Any]) -> Any`

Create reaction for a pull request review comment.

`POST /repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions`

- Flags: neither
- A step that uses it is safe: no

### `reactions_delete_for_pull_request_comment(owner: str, repo: str, comment_id: int, reaction_id: int) -> Any`

Delete a pull request comment reaction.

`DELETE /repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions/{reaction_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `reactions_list_for_release(owner: str, repo: str, release_id: int, content: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List reactions for a release.

`GET /repos/{owner}/{repo}/releases/{release_id}/reactions`

- Flags: read-only
- A step that uses it is safe: yes

### `reactions_create_for_release(owner: str, repo: str, release_id: int, body: dict[str, typing.Any]) -> Any`

Create reaction for a release.

`POST /repos/{owner}/{repo}/releases/{release_id}/reactions`

- Flags: neither
- A step that uses it is safe: no

### `reactions_delete_for_release(owner: str, repo: str, release_id: int, reaction_id: int) -> Any`

Delete a release reaction.

`DELETE /repos/{owner}/{repo}/releases/{release_id}/reactions/{reaction_id}`

- Flags: idempotent
- A step that uses it is safe: yes
