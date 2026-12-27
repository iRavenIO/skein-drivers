# Driver `gitlab`: Notes

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_issues_notes(id: str, noteable_id: int, order_by: str | None = None, sort: str | None = None, activity_filter: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all issue notes.

`GET /api/v4/projects/{id}/issues/{noteable_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_issues_notes(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create an issue note.

`POST /api/v4/projects/{id}/issues/{noteable_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_issues_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Retrieve an issue note.

`GET /api/v4/projects/{id}/issues/{noteable_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_issues_notes_by_note_id(id: str, noteable_id: int, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an issue note.

`PUT /api/v4/projects/{id}/issues/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_issues_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Delete an issue note.

`DELETE /api/v4/projects/{id}/issues/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_merge_requests_notes(id: str, noteable_id: int, order_by: str | None = None, sort: str | None = None, activity_filter: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all merge request notes.

`GET /api/v4/projects/{id}/merge_requests/{noteable_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_merge_requests_notes(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create a merge request note.

`POST /api/v4/projects/{id}/merge_requests/{noteable_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_merge_requests_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Retrieve a merge request note.

`GET /api/v4/projects/{id}/merge_requests/{noteable_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_merge_requests_notes_by_note_id(id: str, noteable_id: int, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a merge request note.

`PUT /api/v4/projects/{id}/merge_requests/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_merge_requests_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Delete a merge request note.

`DELETE /api/v4/projects/{id}/merge_requests/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_snippets_notes(id: str, noteable_id: int, order_by: str | None = None, sort: str | None = None, activity_filter: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all snippet notes.

`GET /api/v4/projects/{id}/snippets/{noteable_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_snippets_notes(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create a snippet note.

`POST /api/v4/projects/{id}/snippets/{noteable_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_snippets_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Retrieve a snippet note.

`GET /api/v4/projects/{id}/snippets/{noteable_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_snippets_notes_by_note_id(id: str, noteable_id: int, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a snippet note.

`PUT /api/v4/projects/{id}/snippets/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_snippets_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Delete a snippet note.

`DELETE /api/v4/projects/{id}/snippets/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_wiki_pages_notes(id: str, noteable_id: int, order_by: str | None = None, sort: str | None = None, activity_filter: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all wiki page meta notes.

`GET /api/v4/projects/{id}/wiki_pages/{noteable_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_wiki_pages_notes(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create a wiki page meta note.

`POST /api/v4/projects/{id}/wiki_pages/{noteable_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_wiki_pages_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Retrieve a wiki page meta note.

`GET /api/v4/projects/{id}/wiki_pages/{noteable_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_wiki_pages_notes_by_note_id(id: str, noteable_id: int, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a wiki page meta note.

`PUT /api/v4/projects/{id}/wiki_pages/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_wiki_pages_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Delete a wiki page meta note.

`DELETE /api/v4/projects/{id}/wiki_pages/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_epics_notes(id: str, noteable_id: int, order_by: str | None = None, sort: str | None = None, activity_filter: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all epic notes.

`GET /api/v4/groups/{id}/epics/{noteable_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_epics_notes(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create an epic note.

`POST /api/v4/groups/{id}/epics/{noteable_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_epics_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Retrieve an epic note.

`GET /api/v4/groups/{id}/epics/{noteable_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_epics_notes_by_note_id(id: str, noteable_id: int, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an epic note.

`PUT /api/v4/groups/{id}/epics/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_epics_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Delete an epic note.

`DELETE /api/v4/groups/{id}/epics/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_vulnerabilities_notes(id: str, noteable_id: int, order_by: str | None = None, sort: str | None = None, activity_filter: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all vulnerability notes.

`GET /api/v4/projects/{id}/vulnerabilities/{noteable_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_vulnerabilities_notes(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create a vulnerability note.

`POST /api/v4/projects/{id}/vulnerabilities/{noteable_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_vulnerabilities_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Retrieve a vulnerability note.

`GET /api/v4/projects/{id}/vulnerabilities/{noteable_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_vulnerabilities_notes_by_note_id(id: str, noteable_id: int, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a vulnerability note.

`PUT /api/v4/projects/{id}/vulnerabilities/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_vulnerabilities_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Delete a vulnerability note.

`DELETE /api/v4/projects/{id}/vulnerabilities/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_wiki_pages_notes(id: str, noteable_id: int, order_by: str | None = None, sort: str | None = None, activity_filter: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all wiki page meta notes.

`GET /api/v4/groups/{id}/wiki_pages/{noteable_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_wiki_pages_notes(id: str, noteable_id: int, body: dict[str, typing.Any]) -> Any`

Create a wiki page meta note.

`POST /api/v4/groups/{id}/wiki_pages/{noteable_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_wiki_pages_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Retrieve a wiki page meta note.

`GET /api/v4/groups/{id}/wiki_pages/{noteable_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_wiki_pages_notes_by_note_id(id: str, noteable_id: int, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a wiki page meta note.

`PUT /api/v4/groups/{id}/wiki_pages/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_wiki_pages_notes_by_note_id(id: str, noteable_id: int, note_id: int) -> Any`

Delete a wiki page meta note.

`DELETE /api/v4/groups/{id}/wiki_pages/{noteable_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes
