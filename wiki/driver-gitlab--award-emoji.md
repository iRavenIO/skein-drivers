# Driver `gitlab`: Award emoji

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_issues_award_emoji(id: str | int, issue_iid: int, page: int | None = None, per_page: int | None = None) -> Any`

List all emoji reactions for an issue.

`GET /api/v4/projects/{id}/issues/{issue_iid}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_issues_award_emoji(id: str | int, issue_iid: int, body: dict[str, typing.Any]) -> Any`

Add an emoji reaction to an issue.

`POST /api/v4/projects/{id}/issues/{issue_iid}/award_emoji`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_issues_award_emoji_by_award_id(id: str | int, issue_iid: int, award_id: int) -> Any`

Retrieve an emoji reaction from an issue.

`GET /api/v4/projects/{id}/issues/{issue_iid}/award_emoji/{award_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_issues_award_emoji_by_award_id(id: str | int, issue_iid: int, award_id: int) -> Any`

Delete an emoji reaction from an issue.

`DELETE /api/v4/projects/{id}/issues/{issue_iid}/award_emoji/{award_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_issues_notes_award_emoji(id: str | int, issue_iid: int, note_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all emoji reactions for an issue comment.

`GET /api/v4/projects/{id}/issues/{issue_iid}/notes/{note_id}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_issues_notes_award_emoji(id: str | int, issue_iid: int, note_id: int, body: dict[str, typing.Any]) -> Any`

Add an emoji reaction to an issue comment.

`POST /api/v4/projects/{id}/issues/{issue_iid}/notes/{note_id}/award_emoji`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_issues_notes_award_emoji_by_award_id(id: str | int, issue_iid: int, note_id: int, award_id: int) -> Any`

Retrieve an emoji reaction from an issue comment.

`GET /api/v4/projects/{id}/issues/{issue_iid}/notes/{note_id}/award_emoji/{award_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_issues_notes_award_emoji_by_award_id(id: str | int, issue_iid: int, note_id: int, award_id: int) -> Any`

Delete an emoji reaction from an issue comment.

`DELETE /api/v4/projects/{id}/issues/{issue_iid}/notes/{note_id}/award_emoji/{award_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_award_emoji(id: str | int, merge_request_iid: int, page: int | None = None, per_page: int | None = None) -> Any`

List all emoji reactions for a merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_award_emoji(id: str | int, merge_request_iid: int, body: dict[str, typing.Any]) -> Any`

Add an emoji reaction to a merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/award_emoji`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_award_emoji_by_award_id(id: str | int, merge_request_iid: int, award_id: int) -> Any`

Retrieve an emoji reaction from a merge request.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/award_emoji/{award_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_merge_requests_award_emoji_by_award_id(id: str | int, merge_request_iid: int, award_id: int) -> Any`

Delete an emoji reaction from a merge request.

`DELETE /api/v4/projects/{id}/merge_requests/{merge_request_iid}/award_emoji/{award_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_notes_award_emoji(id: str | int, merge_request_iid: int, note_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all emoji reactions for a merge request comment.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/notes/{note_id}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_notes_award_emoji(id: str | int, merge_request_iid: int, note_id: int, body: dict[str, typing.Any]) -> Any`

Add an emoji reaction to a merge request comment.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/notes/{note_id}/award_emoji`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_notes_award_emoji_by_award_id(id: str | int, merge_request_iid: int, note_id: int, award_id: int) -> Any`

Retrieve an emoji reaction from a merge request comment.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/notes/{note_id}/award_emoji/{award_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_merge_requests_notes_award_emoji_by_award_id(id: str | int, merge_request_iid: int, note_id: int, award_id: int) -> Any`

Delete an emoji reaction from a merge request comment.

`DELETE /api/v4/projects/{id}/merge_requests/{merge_request_iid}/notes/{note_id}/award_emoji/{award_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_snippets_award_emoji(id: str | int, snippet_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all emoji reactions for a snippet.

`GET /api/v4/projects/{id}/snippets/{snippet_id}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_snippets_award_emoji(id: str | int, snippet_id: int, body: dict[str, typing.Any]) -> Any`

Add an emoji reaction to a snippet.

`POST /api/v4/projects/{id}/snippets/{snippet_id}/award_emoji`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_snippets_award_emoji_by_award_id(id: str | int, snippet_id: int, award_id: int) -> Any`

Retrieve an emoji reaction from a snippet.

`GET /api/v4/projects/{id}/snippets/{snippet_id}/award_emoji/{award_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_snippets_award_emoji_by_award_id(id: str | int, snippet_id: int, award_id: int) -> Any`

Delete an emoji reaction from a snippet.

`DELETE /api/v4/projects/{id}/snippets/{snippet_id}/award_emoji/{award_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_snippets_notes_award_emoji(id: str | int, snippet_id: int, note_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all emoji reactions for a snippet comment.

`GET /api/v4/projects/{id}/snippets/{snippet_id}/notes/{note_id}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_snippets_notes_award_emoji(id: str | int, snippet_id: int, note_id: int, body: dict[str, typing.Any]) -> Any`

Add an emoji reaction to a snippet comment.

`POST /api/v4/projects/{id}/snippets/{snippet_id}/notes/{note_id}/award_emoji`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_snippets_notes_award_emoji_by_award_id(id: str | int, snippet_id: int, note_id: int, award_id: int) -> Any`

Retrieve an emoji reaction from a snippet comment.

`GET /api/v4/projects/{id}/snippets/{snippet_id}/notes/{note_id}/award_emoji/{award_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_snippets_notes_award_emoji_by_award_id(id: str | int, snippet_id: int, note_id: int, award_id: int) -> Any`

Delete an emoji reaction from a snippet comment.

`DELETE /api/v4/projects/{id}/snippets/{snippet_id}/notes/{note_id}/award_emoji/{award_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_epics_award_emoji(id: str | int, epic_iid: int, page: int | None = None, per_page: int | None = None) -> Any`

List all emoji reactions for an epic.

`GET /api/v4/groups/{id}/epics/{epic_iid}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_epics_award_emoji(id: str | int, epic_iid: int, body: dict[str, typing.Any]) -> Any`

Add an emoji reaction to an epic.

`POST /api/v4/groups/{id}/epics/{epic_iid}/award_emoji`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_epics_award_emoji_by_award_id(id: str | int, epic_iid: int, award_id: int) -> Any`

Retrieve an emoji reaction from an epic.

`GET /api/v4/groups/{id}/epics/{epic_iid}/award_emoji/{award_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_epics_award_emoji_by_award_id(id: str | int, epic_iid: int, award_id: int) -> Any`

Delete an emoji reaction from an epic.

`DELETE /api/v4/groups/{id}/epics/{epic_iid}/award_emoji/{award_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_epics_notes_award_emoji(id: str | int, epic_iid: int, note_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all emoji reactions for an epic comment.

`GET /api/v4/groups/{id}/epics/{epic_iid}/notes/{note_id}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_epics_notes_award_emoji(id: str | int, epic_iid: int, note_id: int, body: dict[str, typing.Any]) -> Any`

Add an emoji reaction to an epic comment.

`POST /api/v4/groups/{id}/epics/{epic_iid}/notes/{note_id}/award_emoji`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_epics_notes_award_emoji_by_award_id(id: str | int, epic_iid: int, note_id: int, award_id: int) -> Any`

Retrieve an emoji reaction from an epic comment.

`GET /api/v4/groups/{id}/epics/{epic_iid}/notes/{note_id}/award_emoji/{award_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_epics_notes_award_emoji_by_award_id(id: str | int, epic_iid: int, note_id: int, award_id: int) -> Any`

Delete an emoji reaction from an epic comment.

`DELETE /api/v4/groups/{id}/epics/{epic_iid}/notes/{note_id}/award_emoji/{award_id}`

- Flags: idempotent
- A step that uses it is safe: yes
