# Driver `github`: pulls

[All groups](driver-github.md)

## Capabilities

### `pulls_list(owner: str, repo: str, state: str | None = None, head: str | None = None, base: str | None = None, sort: str | None = None, direction: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List pull requests.

`GET /repos/{owner}/{repo}/pulls`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_create(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a pull request.

`POST /repos/{owner}/{repo}/pulls`

- Flags: neither
- A step that uses it is safe: no

### `pulls_list_review_comments_for_repo(owner: str, repo: str, sort: str | None = None, direction: str | None = None, since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List review comments in a repository.

`GET /repos/{owner}/{repo}/pulls/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_get_review_comment(owner: str, repo: str, comment_id: int) -> Any`

Get a review comment for a pull request.

`GET /repos/{owner}/{repo}/pulls/comments/{comment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_update_review_comment(owner: str, repo: str, comment_id: int, body: dict[str, typing.Any]) -> Any`

Update a review comment for a pull request.

`PATCH /repos/{owner}/{repo}/pulls/comments/{comment_id}`

- Flags: neither
- A step that uses it is safe: no

### `pulls_delete_review_comment(owner: str, repo: str, comment_id: int) -> Any`

Delete a review comment for a pull request.

`DELETE /repos/{owner}/{repo}/pulls/comments/{comment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pulls_get(owner: str, repo: str, pull_number: int) -> Any`

Get a pull request.

`GET /repos/{owner}/{repo}/pulls/{pull_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_update(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a pull request.

`PATCH /repos/{owner}/{repo}/pulls/{pull_number}`

- Flags: neither
- A step that uses it is safe: no

### `pulls_list_pull_request_artifacts(owner: str, repo: str, pull_number: int, commit_oid: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List pull request artifacts.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/artifacts`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_get_pull_request_artifact(owner: str, repo: str, pull_number: int, identifier: str, page: int | None = None, per_page: int | None = None) -> Any`

Get a pull request artifact.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_create_or_update_pull_request_artifact(owner: str, repo: str, pull_number: int, identifier: str, body: dict[str, typing.Any]) -> Any`

Create or update a pull request artifact.

`PUT /repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pulls_update_pull_request_artifact(owner: str, repo: str, pull_number: int, identifier: str, body: dict[str, typing.Any]) -> Any`

Update a pull request artifact.

`PATCH /repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}`

- Flags: neither
- A step that uses it is safe: no

### `pulls_delete_pull_request_artifact(owner: str, repo: str, pull_number: int, identifier: str) -> Any`

Delete a pull request artifact.

`DELETE /repos/{owner}/{repo}/pulls/{pull_number}/artifacts/{identifier}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pulls_list_review_comments(owner: str, repo: str, pull_number: int, sort: str | None = None, direction: str | None = None, since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List review comments on a pull request.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_create_review_comment(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any]) -> Any`

Create a review comment for a pull request.

`POST /repos/{owner}/{repo}/pulls/{pull_number}/comments`

- Flags: neither
- A step that uses it is safe: no

### `pulls_create_reply_for_review_comment(owner: str, repo: str, pull_number: int, comment_id: int, body: dict[str, typing.Any]) -> Any`

Create a reply for a review comment.

`POST /repos/{owner}/{repo}/pulls/{pull_number}/comments/{comment_id}/replies`

- Flags: neither
- A step that uses it is safe: no

### `pulls_list_commits(owner: str, repo: str, pull_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List commits on a pull request.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/commits`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_request_copilot_code_review(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Request a Copilot code review for a pull request.

`POST /repos/{owner}/{repo}/pulls/{pull_number}/copilot-code-review`

- Flags: neither
- A step that uses it is safe: no

### `pulls_list_files(owner: str, repo: str, pull_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List pull requests files.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/files`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_check_if_merged(owner: str, repo: str, pull_number: int) -> Any`

Check if a pull request has been merged.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/merge`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_merge(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Merge a pull request.

`PUT /repos/{owner}/{repo}/pulls/{pull_number}/merge`

- Flags: idempotent
- A step that uses it is safe: yes

### `pulls_merge_async(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Merge a pull request asynchronously.

`PUT /repos/{owner}/{repo}/pulls/{pull_number}/merge-async`

- Flags: idempotent
- A step that uses it is safe: yes

### `pulls_get_merge_async_result(owner: str, repo: str, pull_number: int, uuid: str) -> Any`

Get the result of an asynchronous merge.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/merge-async/{uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_list_requested_reviewers(owner: str, repo: str, pull_number: int) -> Any`

Get all requested reviewers for a pull request.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_request_reviewers(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Request reviewers for a pull request.

`POST /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers`

- Flags: neither
- A step that uses it is safe: no

### `pulls_remove_requested_reviewers(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any]) -> Any`

Remove requested reviewers from a pull request.

`DELETE /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers`

- Flags: idempotent
- A step that uses it is safe: yes

### `pulls_rerequest_reviewers(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Rerequest reviewers for a pull request.

`POST /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers/rerequest`

- Flags: neither
- A step that uses it is safe: no

### `pulls_list_reviews(owner: str, repo: str, pull_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List reviews for a pull request.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_create_review(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Create a review for a pull request.

`POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews`

- Flags: neither
- A step that uses it is safe: no

### `pulls_get_review(owner: str, repo: str, pull_number: int, review_id: int) -> Any`

Get a review for a pull request.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_update_review(owner: str, repo: str, pull_number: int, review_id: int, body: dict[str, typing.Any]) -> Any`

Update a review for a pull request.

`PUT /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pulls_delete_pending_review(owner: str, repo: str, pull_number: int, review_id: int) -> Any`

Delete a pending review for a pull request.

`DELETE /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `pulls_list_comments_for_review(owner: str, repo: str, pull_number: int, review_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List comments for a pull request review.

`GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `pulls_dismiss_review(owner: str, repo: str, pull_number: int, review_id: int, body: dict[str, typing.Any]) -> Any`

Dismiss a review for a pull request.

`PUT /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/dismissals`

- Flags: idempotent
- A step that uses it is safe: yes

### `pulls_submit_review(owner: str, repo: str, pull_number: int, review_id: int, body: dict[str, typing.Any]) -> Any`

Submit a review for a pull request.

`POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/events`

- Flags: neither
- A step that uses it is safe: no

### `pulls_update_branch(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a pull request branch.

`PUT /repos/{owner}/{repo}/pulls/{pull_number}/update-branch`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `pull_request_stacks_list(owner: str, repo: str, pull_request: int | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List pull request stacks.

`GET /repos/{owner}/{repo}/stacks`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_stacks_create(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a pull request stack.

`POST /repos/{owner}/{repo}/stacks`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_stacks_get(owner: str, repo: str, stack_number: int) -> Any`

Get a pull request stack.

`GET /repos/{owner}/{repo}/stacks/{stack_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `pull_request_stacks_add(owner: str, repo: str, stack_number: int, body: dict[str, typing.Any]) -> Any`

Add pull requests to a pull request stack.

`POST /repos/{owner}/{repo}/stacks/{stack_number}/add`

- Flags: neither
- A step that uses it is safe: no

### `pull_request_stacks_unstack(owner: str, repo: str, stack_number: int) -> Any`

Remove pull requests from a pull request stack.

`POST /repos/{owner}/{repo}/stacks/{stack_number}/unstack`

- Flags: neither
- A step that uses it is safe: no
