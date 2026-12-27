# Driver `gitlab`: Discussions

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_issues_discussions(id: str, noteable_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all discussions for an issue.

`GET /api/v4/projects/{id}/issues/{noteable_id}/discussions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_issues_discussions(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create an issue discussion.

`POST /api/v4/projects/{id}/issues/{noteable_id}/discussions`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_issues_discussions_by_discussion_id(id: str, noteable_id: int, discussion_id: str) -> Any`

Retrieve a discussion for an issue.

`GET /api/v4/projects/{id}/issues/{noteable_id}/discussions/{discussion_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_issues_discussions_by_discussion_id(id: str, noteable_id: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Resolve or unresolve an issue discussion.

`PUT /api/v4/projects/{id}/issues/{noteable_id}/discussions/{discussion_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_issues_discussions_notes(id: str, noteable_id: int, discussion_id: str) -> Any`

List comments in an issue discussion.

`GET /api/v4/projects/{id}/issues/{noteable_id}/discussions/{discussion_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_issues_discussions_notes(id: str, noteable_id: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Add a comment to an issue discussion.

`POST /api/v4/projects/{id}/issues/{noteable_id}/discussions/{discussion_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_issues_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int) -> Any`

Retrieve a comment from an issue discussion.

`GET /api/v4/projects/{id}/issues/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_issues_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a comment in an issue discussion.

`PUT /api/v4/projects/{id}/issues/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_issues_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int) -> Any`

Delete a comment from an issue discussion.

`DELETE /api/v4/projects/{id}/issues/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_snippets_discussions(id: str, noteable_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all discussions for a snippet.

`GET /api/v4/projects/{id}/snippets/{noteable_id}/discussions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_snippets_discussions(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create a snippet discussion.

`POST /api/v4/projects/{id}/snippets/{noteable_id}/discussions`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_snippets_discussions_by_discussion_id(id: str, noteable_id: int, discussion_id: str) -> Any`

Retrieve a discussion for a snippet.

`GET /api/v4/projects/{id}/snippets/{noteable_id}/discussions/{discussion_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_snippets_discussions_notes(id: str, noteable_id: int, discussion_id: str) -> Any`

List comments in a snippet discussion.

`GET /api/v4/projects/{id}/snippets/{noteable_id}/discussions/{discussion_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_snippets_discussions_notes(id: str, noteable_id: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Add a comment to a snippet discussion.

`POST /api/v4/projects/{id}/snippets/{noteable_id}/discussions/{discussion_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_snippets_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int) -> Any`

Retrieve a comment from a snippet discussion.

`GET /api/v4/projects/{id}/snippets/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_snippets_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a comment in a snippet discussion.

`PUT /api/v4/projects/{id}/snippets/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_snippets_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int) -> Any`

Delete a comment from a snippet discussion.

`DELETE /api/v4/projects/{id}/snippets/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_discussions(id: str, noteable_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all discussions for a merge request.

`GET /api/v4/projects/{id}/merge_requests/{noteable_id}/discussions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_discussions(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create a merge request discussion.

`POST /api/v4/projects/{id}/merge_requests/{noteable_id}/discussions`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_discussions_by_discussion_id(id: str, noteable_id: int, discussion_id: str) -> Any`

Retrieve a discussion for a merge request.

`GET /api/v4/projects/{id}/merge_requests/{noteable_id}/discussions/{discussion_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_merge_requests_discussions_by_discussion_id(id: str, noteable_id: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Resolve or unresolve a merge request discussion.

`PUT /api/v4/projects/{id}/merge_requests/{noteable_id}/discussions/{discussion_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_discussions_notes(id: str, noteable_id: int, discussion_id: str) -> Any`

List comments in a merge request discussion.

`GET /api/v4/projects/{id}/merge_requests/{noteable_id}/discussions/{discussion_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_discussions_notes(id: str, noteable_id: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Add a comment to a merge request discussion.

`POST /api/v4/projects/{id}/merge_requests/{noteable_id}/discussions/{discussion_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int) -> Any`

Retrieve a comment from a merge request discussion.

`GET /api/v4/projects/{id}/merge_requests/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_merge_requests_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a comment in a merge request discussion.

`PUT /api/v4/projects/{id}/merge_requests/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_merge_requests_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int) -> Any`

Delete a comment from a merge request discussion.

`DELETE /api/v4/projects/{id}/merge_requests/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_repository_commits_discussions(id: str, noteable_id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all discussions for a commit.

`GET /api/v4/projects/{id}/repository/commits/{noteable_id}/discussions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_commits_discussions(id: str, noteable_id: str, body: dict[str, typing.Any]) -> Any`

Create a commit discussion.

`POST /api/v4/projects/{id}/repository/commits/{noteable_id}/discussions`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_repository_commits_discussions_by_discussion_id(id: str, noteable_id: str, discussion_id: str) -> Any`

Retrieve a discussion for a commit.

`GET /api/v4/projects/{id}/repository/commits/{noteable_id}/discussions/{discussion_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_repository_commits_discussions_notes(id: str, noteable_id: str, discussion_id: str) -> Any`

List comments in a commit discussion.

`GET /api/v4/projects/{id}/repository/commits/{noteable_id}/discussions/{discussion_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_repository_commits_discussions_notes(id: str, noteable_id: str, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Add a comment to a commit discussion.

`POST /api/v4/projects/{id}/repository/commits/{noteable_id}/discussions/{discussion_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_repository_commits_discussions_notes_by_note_id(id: str, noteable_id: str, discussion_id: str, note_id: int) -> Any`

Retrieve a comment from a commit discussion.

`GET /api/v4/projects/{id}/repository/commits/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_repository_commits_discussions_notes_by_note_id(id: str, noteable_id: str, discussion_id: str, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a comment in a commit discussion.

`PUT /api/v4/projects/{id}/repository/commits/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_repository_commits_discussions_notes_by_note_id(id: str, noteable_id: str, discussion_id: str, note_id: int) -> Any`

Delete a comment from a commit discussion.

`DELETE /api/v4/projects/{id}/repository/commits/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_epics_discussions(id: str, noteable_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all discussions for an epic.

`GET /api/v4/groups/{id}/epics/{noteable_id}/discussions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_epics_discussions(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create an epic discussion.

`POST /api/v4/groups/{id}/epics/{noteable_id}/discussions`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_epics_discussions_by_discussion_id(id: str, noteable_id: int, discussion_id: str) -> Any`

Retrieve a discussion for an epic.

`GET /api/v4/groups/{id}/epics/{noteable_id}/discussions/{discussion_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_epics_discussions_by_discussion_id(id: str, noteable_id: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Resolve or unresolve an epic discussion.

`PUT /api/v4/groups/{id}/epics/{noteable_id}/discussions/{discussion_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_epics_discussions_notes(id: str, noteable_id: int, discussion_id: str) -> Any`

List comments in an epic discussion.

`GET /api/v4/groups/{id}/epics/{noteable_id}/discussions/{discussion_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_epics_discussions_notes(id: str, noteable_id: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Add a comment to an epic discussion.

`POST /api/v4/groups/{id}/epics/{noteable_id}/discussions/{discussion_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_epics_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int) -> Any`

Retrieve a comment from an epic discussion.

`GET /api/v4/groups/{id}/epics/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_epics_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a comment in an epic discussion.

`PUT /api/v4/groups/{id}/epics/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_epics_discussions_notes_by_note_id(id: str, noteable_id: int, discussion_id: str, note_id: int) -> Any`

Delete a comment from an epic discussion.

`DELETE /api/v4/groups/{id}/epics/{noteable_id}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes
