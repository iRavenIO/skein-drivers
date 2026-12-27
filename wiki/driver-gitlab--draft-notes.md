# Driver `gitlab`: Draft notes

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_merge_requests_draft_notes(id: str, merge_request_iid: int) -> Any`

List all merge request draft notes.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/draft_notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_draft_notes(id: str, merge_request_iid: int, body: dict[str, typing.Any]) -> Any`

Create a draft note.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/draft_notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_draft_notes_by_draft_note_id(id: str, merge_request_iid: int, draft_note_id: int) -> Any`

Retrieve a draft note.

`GET /api/v4/projects/{id}/merge_requests/{merge_request_iid}/draft_notes/{draft_note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_merge_requests_draft_notes_by_draft_note_id(id: str, merge_request_iid: int, draft_note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a draft note.

`PUT /api/v4/projects/{id}/merge_requests/{merge_request_iid}/draft_notes/{draft_note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_merge_requests_draft_notes_by_draft_note_id(id: str, merge_request_iid: int, draft_note_id: int) -> Any`

Delete a draft note.

`DELETE /api/v4/projects/{id}/merge_requests/{merge_request_iid}/draft_notes/{draft_note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_merge_requests_draft_notes_publish(id: str, merge_request_iid: int, draft_note_id: int) -> Any`

Publish a draft note.

`PUT /api/v4/projects/{id}/merge_requests/{merge_request_iid}/draft_notes/{draft_note_id}/publish`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_merge_requests_draft_notes_bulk_publish(id: str, merge_request_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Publish all pending draft notes.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/draft_notes/bulk_publish`

- Flags: neither
- A step that uses it is safe: no
