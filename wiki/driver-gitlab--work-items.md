# Driver `gitlab`: Work items

[All groups](driver-gitlab.md)

## Capabilities

### `get_namespaces_work_items_feature_flags(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List feature flags of a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/feature_flags`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_work_items_feature_flags(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List feature flags of a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/feature_flags`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_work_items_feature_flags(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List feature flags of a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/feature_flags`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_work_items_email_participants(id: str | int, work_item_iid: int, fields: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List email participants of a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/email_participants`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_work_items_email_participants(id: str | int, work_item_iid: int, fields: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List email participants of a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/email_participants`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_work_items_email_participants(id: str | int, work_item_iid: int, fields: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List email participants of a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/email_participants`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_work_items_discussions_notes(id: str | int, work_item_iid: int, discussion_id: str, cursor: str | None = None, per_page: int | None = None) -> Any`

List notes in a discussion on a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_namespaces_work_items_discussions_notes(id: str | int, work_item_iid: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Create a note in a discussion on a work item.

`POST /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_namespaces_work_items_discussions_notes_by_note_id(id: str | int, work_item_iid: int, discussion_id: str, note_id: int) -> Any`

Get a note in a discussion on a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_namespaces_work_items_discussions_notes_by_note_id(id: str | int, work_item_iid: int, discussion_id: str, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a note in a discussion on a work item.

`PUT /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_namespaces_work_items_discussions_notes_by_note_id(id: str | int, work_item_iid: int, discussion_id: str, note_id: int) -> Any`

Delete a note from a discussion on a work item.

`DELETE /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_work_items_discussions_notes(id: str | int, work_item_iid: int, discussion_id: str, cursor: str | None = None, per_page: int | None = None) -> Any`

List notes in a discussion on a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_work_items_discussions_notes(id: str | int, work_item_iid: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Create a note in a discussion on a work item in a project.

`POST /api/v4/projects/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_work_items_discussions_notes_by_note_id(id: str | int, work_item_iid: int, discussion_id: str, note_id: int) -> Any`

Get a note in a discussion on a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_work_items_discussions_notes_by_note_id(id: str | int, work_item_iid: int, discussion_id: str, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a note in a discussion on a work item in a project.

`PUT /api/v4/projects/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_work_items_discussions_notes_by_note_id(id: str | int, work_item_iid: int, discussion_id: str, note_id: int) -> Any`

Delete a note from a discussion on a work item in a project.

`DELETE /api/v4/projects/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_work_items_discussions_notes(id: str | int, work_item_iid: int, discussion_id: str, cursor: str | None = None, per_page: int | None = None) -> Any`

List notes in a discussion on a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_work_items_discussions_notes(id: str | int, work_item_iid: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Create a note in a discussion on a work item in a group.

`POST /api/v4/groups/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_work_items_discussions_notes_by_note_id(id: str | int, work_item_iid: int, discussion_id: str, note_id: int) -> Any`

Get a note in a discussion on a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_work_items_discussions_notes_by_note_id(id: str | int, work_item_iid: int, discussion_id: str, note_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a note in a discussion on a work item in a group.

`PUT /api/v4/groups/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_work_items_discussions_notes_by_note_id(id: str | int, work_item_iid: int, discussion_id: str, note_id: int) -> Any`

Delete a note from a discussion on a work item in a group.

`DELETE /api/v4/groups/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_namespaces_work_items_discussions(id: str | int, work_item_iid: int, sort: str | None = None, activity_filter: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List discussions on a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/discussions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_namespaces_work_items_discussions(id: str | int, work_item_iid: int, body: dict[str, typing.Any]) -> Any`

Create a discussion on a work item.

`POST /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/discussions`

- Flags: neither
- A step that uses it is safe: no

### `get_namespaces_work_items_discussions_by_discussion_id(id: str | int, work_item_iid: int, discussion_id: str) -> Any`

Get a discussion on a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_namespaces_work_items_discussions_by_discussion_id(id: str | int, work_item_iid: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Resolve or unresolve a discussion on a work item.

`PUT /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_work_items_discussions(id: str | int, work_item_iid: int, sort: str | None = None, activity_filter: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List discussions on a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/discussions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_work_items_discussions(id: str | int, work_item_iid: int, body: dict[str, typing.Any]) -> Any`

Create a discussion on a work item in a project.

`POST /api/v4/projects/{id}/-/work_items/{work_item_iid}/discussions`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_work_items_discussions_by_discussion_id(id: str | int, work_item_iid: int, discussion_id: str) -> Any`

Get a discussion on a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_work_items_discussions_by_discussion_id(id: str | int, work_item_iid: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Resolve or unresolve a discussion on a work item in a project.

`PUT /api/v4/projects/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_work_items_discussions(id: str | int, work_item_iid: int, sort: str | None = None, activity_filter: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List discussions on a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/discussions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_work_items_discussions(id: str | int, work_item_iid: int, body: dict[str, typing.Any]) -> Any`

Create a discussion on a work item in a group.

`POST /api/v4/groups/{id}/-/work_items/{work_item_iid}/discussions`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_work_items_discussions_by_discussion_id(id: str | int, work_item_iid: int, discussion_id: str) -> Any`

Get a discussion on a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_work_items_discussions_by_discussion_id(id: str | int, work_item_iid: int, discussion_id: str, body: dict[str, typing.Any]) -> Any`

Resolve or unresolve a discussion on a work item in a group.

`PUT /api/v4/groups/{id}/-/work_items/{work_item_iid}/discussions/{discussion_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_namespaces_work_items_notes(id: str | int, work_item_iid: int, order_by: str | None = None, sort: str | None = None, activity_filter: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List notes on a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_namespaces_work_items_notes(id: str | int, work_item_iid: int, body: dict[str, typing.Any]) -> Any`

Create a note on a work item.

`POST /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_namespaces_work_items_notes_by_note_id(id: str | int, work_item_iid: int, note_id: int) -> Any`

Get a note on a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_namespaces_work_items_notes_by_note_id(id: str | int, work_item_iid: int, note_id: int, body: dict[str, typing.Any]) -> Any`

Update a note on a work item.

`PUT /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_namespaces_work_items_notes_by_note_id(id: str | int, work_item_iid: int, note_id: int) -> Any`

Delete a note on a work item.

`DELETE /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_work_items_notes(id: str | int, work_item_iid: int, order_by: str | None = None, sort: str | None = None, activity_filter: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List notes on a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_work_items_notes(id: str | int, work_item_iid: int, body: dict[str, typing.Any]) -> Any`

Create a note on a work item in a project.

`POST /api/v4/projects/{id}/-/work_items/{work_item_iid}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_work_items_notes_by_note_id(id: str | int, work_item_iid: int, note_id: int) -> Any`

Get a note on a work item.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_work_items_notes_by_note_id(id: str | int, work_item_iid: int, note_id: int, body: dict[str, typing.Any]) -> Any`

Update a note on a work item.

`PUT /api/v4/projects/{id}/-/work_items/{work_item_iid}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_work_items_notes_by_note_id(id: str | int, work_item_iid: int, note_id: int) -> Any`

Delete a note on a work item.

`DELETE /api/v4/projects/{id}/-/work_items/{work_item_iid}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_work_items_notes(id: str | int, work_item_iid: int, order_by: str | None = None, sort: str | None = None, activity_filter: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List notes on a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/notes`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_work_items_notes(id: str | int, work_item_iid: int, body: dict[str, typing.Any]) -> Any`

Create a note on a work item in a group.

`POST /api/v4/groups/{id}/-/work_items/{work_item_iid}/notes`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_work_items_notes_by_note_id(id: str | int, work_item_iid: int, note_id: int) -> Any`

Get a note on a work item.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/notes/{note_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_work_items_notes_by_note_id(id: str | int, work_item_iid: int, note_id: int, body: dict[str, typing.Any]) -> Any`

Update a note on a work item.

`PUT /api/v4/groups/{id}/-/work_items/{work_item_iid}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_work_items_notes_by_note_id(id: str | int, work_item_iid: int, note_id: int) -> Any`

Delete a note on a work item.

`DELETE /api/v4/groups/{id}/-/work_items/{work_item_iid}/notes/{note_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_namespaces_work_items_current_user_todos(id: str | int, work_item_iid: int, state: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List current user to-do items on a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/current_user_todos`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_work_items_current_user_todos(id: str | int, work_item_iid: int, state: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List current user to-do items on a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/current_user_todos`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_work_items_current_user_todos(id: str | int, work_item_iid: int, state: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List current user to-do items on a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/current_user_todos`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_work_items_related_merge_requests(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List related merge requests of a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/related_merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_work_items_related_merge_requests(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List related merge requests of a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/related_merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_work_items_related_merge_requests(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List related merge requests of a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/related_merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_work_items_related_branches(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List related branches of a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/related_branches`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_work_items_related_branches(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List related branches of a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/related_branches`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_work_items_related_branches(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List related branches of a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/related_branches`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_work_items_closing_merge_requests(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List closing merge requests of a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/closing_merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_work_items_closing_merge_requests(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List closing merge requests of a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/closing_merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_work_items_closing_merge_requests(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List closing merge requests of a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/closing_merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_work_items_award_emoji(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List emoji reactions on a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_work_items_award_emoji(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List emoji reactions on a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_work_items_award_emoji(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List emoji reactions on a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/award_emoji`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_work_items_linked_resources(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List linked resources of a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/linked_resources`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_work_items_linked_resources(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List linked resources of a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/linked_resources`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_work_items_linked_resources(id: str | int, work_item_iid: int, cursor: str | None = None, per_page: int | None = None) -> Any`

List linked resources of a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/linked_resources`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_work_items_linked_items(id: str | int, work_item_iid: int, fields: str | None = None, features: str | None = None, state: str | None = None, link_type: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List linked items of a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/linked_items`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_work_items_linked_items(id: str | int, work_item_iid: int, fields: str | None = None, features: str | None = None, state: str | None = None, link_type: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List linked items of a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/linked_items`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_work_items_linked_items(id: str | int, work_item_iid: int, fields: str | None = None, features: str | None = None, state: str | None = None, link_type: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List linked items of a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/linked_items`

- Flags: read-only
- A step that uses it is safe: yes

### `get_namespaces_work_items_children(id: str | int, work_item_iid: int, fields: str | None = None, features: str | None = None, state: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List child work items of a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/children`

- Flags: read-only
- A step that uses it is safe: yes

### `post_namespaces_work_items_children_by_child_id(id: str | int, work_item_iid: int, child_id: int) -> Any`

Attach a child work item.

`POST /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/children/{child_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_namespaces_work_items_children_by_child_id(id: str | int, work_item_iid: int, child_id: int) -> Any`

Detach a child work item.

`DELETE /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/children/{child_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_namespaces_work_items_children_by_child_id(id: str | int, work_item_iid: int, child_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Reorder a child work item.

`PUT /api/v4/namespaces/{id}/-/work_items/{work_item_iid}/children/{child_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_work_items_children(id: str | int, work_item_iid: int, fields: str | None = None, features: str | None = None, state: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List child work items of a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}/children`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_work_items_children_by_child_id(id: str | int, work_item_iid: int, child_id: int) -> Any`

Attach a child work item to a work item in a project.

`POST /api/v4/projects/{id}/-/work_items/{work_item_iid}/children/{child_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_work_items_children_by_child_id(id: str | int, work_item_iid: int, child_id: int) -> Any`

Detach a child work item from a work item in a project.

`DELETE /api/v4/projects/{id}/-/work_items/{work_item_iid}/children/{child_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_work_items_children_by_child_id(id: str | int, work_item_iid: int, child_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Reorder a child work item in a project.

`PUT /api/v4/projects/{id}/-/work_items/{work_item_iid}/children/{child_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_work_items_children(id: str | int, work_item_iid: int, fields: str | None = None, features: str | None = None, state: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List child work items of a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}/children`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_work_items_children_by_child_id(id: str | int, work_item_iid: int, child_id: int) -> Any`

Attach a child work item to a work item in a group.

`POST /api/v4/groups/{id}/-/work_items/{work_item_iid}/children/{child_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_work_items_children_by_child_id(id: str | int, work_item_iid: int, child_id: int) -> Any`

Detach a child work item from a work item in a group.

`DELETE /api/v4/groups/{id}/-/work_items/{work_item_iid}/children/{child_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_work_items_children_by_child_id(id: str | int, work_item_iid: int, child_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Reorder a child work item in a group.

`PUT /api/v4/groups/{id}/-/work_items/{work_item_iid}/children/{child_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_namespaces_work_items_by_work_item_iid(id: str | int, work_item_iid: int, fields: str | None = None, features: str | None = None) -> Any`

Get a work item.

`GET /api/v4/namespaces/{id}/-/work_items/{work_item_iid}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_namespaces_work_items_by_work_item_iid(id: str | int, work_item_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a work item.

`PATCH /api/v4/namespaces/{id}/-/work_items/{work_item_iid}`

- Flags: neither
- A step that uses it is safe: no

### `delete_namespaces_work_items_by_work_item_iid(id: str | int, work_item_iid: int) -> Any`

Delete a work item.

`DELETE /api/v4/namespaces/{id}/-/work_items/{work_item_iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_work_items_by_work_item_iid(id: str | int, work_item_iid: int, fields: str | None = None, features: str | None = None) -> Any`

Get a work item in a project.

`GET /api/v4/projects/{id}/-/work_items/{work_item_iid}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_projects_work_items_by_work_item_iid(id: str | int, work_item_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a work item in a project.

`PATCH /api/v4/projects/{id}/-/work_items/{work_item_iid}`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_work_items_by_work_item_iid(id: str | int, work_item_iid: int) -> Any`

Delete a work item in a project.

`DELETE /api/v4/projects/{id}/-/work_items/{work_item_iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_work_items_by_work_item_iid(id: str | int, work_item_iid: int, fields: str | None = None, features: str | None = None) -> Any`

Get a work item in a group.

`GET /api/v4/groups/{id}/-/work_items/{work_item_iid}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_groups_work_items_by_work_item_iid(id: str | int, work_item_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a work item in a group.

`PATCH /api/v4/groups/{id}/-/work_items/{work_item_iid}`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_work_items_by_work_item_iid(id: str | int, work_item_iid: int) -> Any`

Delete a work item in a group.

`DELETE /api/v4/groups/{id}/-/work_items/{work_item_iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_namespaces_work_items(id: str | int, relative_date_filters_created_after_amount: int, relative_date_filters_created_after_unit: str, relative_date_filters_created_before_amount: int, relative_date_filters_created_before_unit: str, relative_date_filters_updated_after_amount: int, relative_date_filters_updated_after_unit: str, relative_date_filters_updated_before_amount: int, relative_date_filters_updated_before_unit: str, relative_date_filters_closed_after_amount: int, relative_date_filters_closed_after_unit: str, relative_date_filters_closed_before_amount: int, relative_date_filters_closed_before_unit: str, relative_date_filters_due_after_amount: int, relative_date_filters_due_after_unit: str, relative_date_filters_due_before_amount: int, relative_date_filters_due_before_unit: str, cursor: str | None = None, per_page: int | None = None, ids: list[int] | None = None, iids: list[str] | None = None, state: str | None = None, work_item_type_ids: list[int] | None = None, work_item_type_names: list[str] | None = None, author_username: str | None = None, assignee_usernames: list[str] | None = None, assignee_wildcard_id: str | None = None, label_name: list[str] | None = None, milestone_title: list[str] | None = None, milestone_wildcard_id: str | None = None, my_reaction_emoji: str | None = None, created_before: str | None = None, created_after: str | None = None, updated_before: str | None = None, updated_after: str | None = None, closed_before: str | None = None, closed_after: str | None = None, due_before: str | None = None, due_after: str | None = None, relative_date_filters: dict[str, typing.Any] | None = None, relative_date_filters_created_after: dict[str, typing.Any] | None = None, relative_date_filters_created_before: dict[str, typing.Any] | None = None, relative_date_filters_updated_after: dict[str, typing.Any] | None = None, relative_date_filters_updated_before: dict[str, typing.Any] | None = None, relative_date_filters_closed_after: dict[str, typing.Any] | None = None, relative_date_filters_closed_before: dict[str, typing.Any] | None = None, relative_date_filters_due_after: dict[str, typing.Any] | None = None, relative_date_filters_due_before: dict[str, typing.Any] | None = None, search: str | None = None, in_: list[str] | None = None, timeframe: dict[str, typing.Any] | None = None, timeframe_start: str | None = None, timeframe_end: str | None = None, confidential: bool | None = None, subscribed: str | None = None, parent_ids: list[int] | None = None, parent_wildcard_id: str | None = None, include_descendant_work_items: bool | None = None, release_tag: list[str] | None = None, release_tag_wildcard_id: str | None = None, crm_contact_id: str | None = None, crm_organization_id: str | None = None, not_: dict[str, typing.Any] | None = None, not_assignee_usernames: list[str] | None = None, not_author_username: list[str] | None = None, not_label_name: list[str] | None = None, not_milestone_title: list[str] | None = None, not_milestone_wildcard_id: str | None = None, not_my_reaction_emoji: str | None = None, not_parent_ids: list[int] | None = None, not_release_tag: list[str] | None = None, not_work_item_type_ids: list[int] | None = None, not_work_item_type_names: list[str] | None = None, not_iteration_id: int | None = None, not_iteration_wildcard_id: str | None = None, not_health_status_filter: list[str] | None = None, not_weight: str | None = None, or_: dict[str, typing.Any] | None = None, or_assignee_usernames: list[str] | None = None, or_author_usernames: list[str] | None = None, or_label_names: list[str] | None = None, iteration_id: int | None = None, iteration_wildcard_id: str | None = None, iteration_cadence_id: list[int] | None = None, health_status_filter: str | None = None, weight: str | None = None, weight_wildcard_id: str | None = None, custom_field: list[typing.Any] | None = None, custom_field_custom_field_id: int | None = None, custom_field_custom_field_name: str | None = None, custom_field_selected_option_ids: list[int] | None = None, custom_field_selected_option_values: list[str] | None = None, status: dict[str, typing.Any] | None = None, status_id: int | None = None, status_name: str | None = None, verification_status_widget: dict[str, typing.Any] | None = None, verification_status_widget_verification_status: str | None = None, progress_widget: dict[str, typing.Any] | None = None, progress_widget_greater_than_or_equal_to: int | None = None, progress_widget_less_than_or_equal_to: int | None = None, order_by: str | None = None, sort: str | None = None, fields: str | None = None, features: str | None = None, include_ancestors: bool | None = None, include_descendants: bool | None = None, include_archived: bool | None = None) -> Any`

List work items.

`GET /api/v4/namespaces/{id}/-/work_items`

- Flags: read-only
- A step that uses it is safe: yes

### `post_namespaces_work_items(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a work item.

`POST /api/v4/namespaces/{id}/-/work_items`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_work_items(id: str | int, relative_date_filters_created_after_amount: int, relative_date_filters_created_after_unit: str, relative_date_filters_created_before_amount: int, relative_date_filters_created_before_unit: str, relative_date_filters_updated_after_amount: int, relative_date_filters_updated_after_unit: str, relative_date_filters_updated_before_amount: int, relative_date_filters_updated_before_unit: str, relative_date_filters_closed_after_amount: int, relative_date_filters_closed_after_unit: str, relative_date_filters_closed_before_amount: int, relative_date_filters_closed_before_unit: str, relative_date_filters_due_after_amount: int, relative_date_filters_due_after_unit: str, relative_date_filters_due_before_amount: int, relative_date_filters_due_before_unit: str, cursor: str | None = None, per_page: int | None = None, ids: list[int] | None = None, iids: list[str] | None = None, state: str | None = None, work_item_type_ids: list[int] | None = None, work_item_type_names: list[str] | None = None, author_username: str | None = None, assignee_usernames: list[str] | None = None, assignee_wildcard_id: str | None = None, label_name: list[str] | None = None, milestone_title: list[str] | None = None, milestone_wildcard_id: str | None = None, my_reaction_emoji: str | None = None, created_before: str | None = None, created_after: str | None = None, updated_before: str | None = None, updated_after: str | None = None, closed_before: str | None = None, closed_after: str | None = None, due_before: str | None = None, due_after: str | None = None, relative_date_filters: dict[str, typing.Any] | None = None, relative_date_filters_created_after: dict[str, typing.Any] | None = None, relative_date_filters_created_before: dict[str, typing.Any] | None = None, relative_date_filters_updated_after: dict[str, typing.Any] | None = None, relative_date_filters_updated_before: dict[str, typing.Any] | None = None, relative_date_filters_closed_after: dict[str, typing.Any] | None = None, relative_date_filters_closed_before: dict[str, typing.Any] | None = None, relative_date_filters_due_after: dict[str, typing.Any] | None = None, relative_date_filters_due_before: dict[str, typing.Any] | None = None, search: str | None = None, in_: list[str] | None = None, timeframe: dict[str, typing.Any] | None = None, timeframe_start: str | None = None, timeframe_end: str | None = None, confidential: bool | None = None, subscribed: str | None = None, parent_ids: list[int] | None = None, parent_wildcard_id: str | None = None, include_descendant_work_items: bool | None = None, release_tag: list[str] | None = None, release_tag_wildcard_id: str | None = None, crm_contact_id: str | None = None, crm_organization_id: str | None = None, not_: dict[str, typing.Any] | None = None, not_assignee_usernames: list[str] | None = None, not_author_username: list[str] | None = None, not_label_name: list[str] | None = None, not_milestone_title: list[str] | None = None, not_milestone_wildcard_id: str | None = None, not_my_reaction_emoji: str | None = None, not_parent_ids: list[int] | None = None, not_release_tag: list[str] | None = None, not_work_item_type_ids: list[int] | None = None, not_work_item_type_names: list[str] | None = None, not_iteration_id: int | None = None, not_iteration_wildcard_id: str | None = None, not_health_status_filter: list[str] | None = None, not_weight: str | None = None, or_: dict[str, typing.Any] | None = None, or_assignee_usernames: list[str] | None = None, or_author_usernames: list[str] | None = None, or_label_names: list[str] | None = None, iteration_id: int | None = None, iteration_wildcard_id: str | None = None, iteration_cadence_id: list[int] | None = None, health_status_filter: str | None = None, weight: str | None = None, weight_wildcard_id: str | None = None, custom_field: list[typing.Any] | None = None, custom_field_custom_field_id: int | None = None, custom_field_custom_field_name: str | None = None, custom_field_selected_option_ids: list[int] | None = None, custom_field_selected_option_values: list[str] | None = None, status: dict[str, typing.Any] | None = None, status_id: int | None = None, status_name: str | None = None, verification_status_widget: dict[str, typing.Any] | None = None, verification_status_widget_verification_status: str | None = None, progress_widget: dict[str, typing.Any] | None = None, progress_widget_greater_than_or_equal_to: int | None = None, progress_widget_less_than_or_equal_to: int | None = None, order_by: str | None = None, sort: str | None = None, fields: str | None = None, features: str | None = None) -> Any`

List work items in a project.

`GET /api/v4/projects/{id}/-/work_items`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_work_items(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a work item in a project.

`POST /api/v4/projects/{id}/-/work_items`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_work_items(id: str | int, relative_date_filters_created_after_amount: int, relative_date_filters_created_after_unit: str, relative_date_filters_created_before_amount: int, relative_date_filters_created_before_unit: str, relative_date_filters_updated_after_amount: int, relative_date_filters_updated_after_unit: str, relative_date_filters_updated_before_amount: int, relative_date_filters_updated_before_unit: str, relative_date_filters_closed_after_amount: int, relative_date_filters_closed_after_unit: str, relative_date_filters_closed_before_amount: int, relative_date_filters_closed_before_unit: str, relative_date_filters_due_after_amount: int, relative_date_filters_due_after_unit: str, relative_date_filters_due_before_amount: int, relative_date_filters_due_before_unit: str, cursor: str | None = None, per_page: int | None = None, ids: list[int] | None = None, iids: list[str] | None = None, state: str | None = None, work_item_type_ids: list[int] | None = None, work_item_type_names: list[str] | None = None, author_username: str | None = None, assignee_usernames: list[str] | None = None, assignee_wildcard_id: str | None = None, label_name: list[str] | None = None, milestone_title: list[str] | None = None, milestone_wildcard_id: str | None = None, my_reaction_emoji: str | None = None, created_before: str | None = None, created_after: str | None = None, updated_before: str | None = None, updated_after: str | None = None, closed_before: str | None = None, closed_after: str | None = None, due_before: str | None = None, due_after: str | None = None, relative_date_filters: dict[str, typing.Any] | None = None, relative_date_filters_created_after: dict[str, typing.Any] | None = None, relative_date_filters_created_before: dict[str, typing.Any] | None = None, relative_date_filters_updated_after: dict[str, typing.Any] | None = None, relative_date_filters_updated_before: dict[str, typing.Any] | None = None, relative_date_filters_closed_after: dict[str, typing.Any] | None = None, relative_date_filters_closed_before: dict[str, typing.Any] | None = None, relative_date_filters_due_after: dict[str, typing.Any] | None = None, relative_date_filters_due_before: dict[str, typing.Any] | None = None, search: str | None = None, in_: list[str] | None = None, timeframe: dict[str, typing.Any] | None = None, timeframe_start: str | None = None, timeframe_end: str | None = None, confidential: bool | None = None, subscribed: str | None = None, parent_ids: list[int] | None = None, parent_wildcard_id: str | None = None, include_descendant_work_items: bool | None = None, release_tag: list[str] | None = None, release_tag_wildcard_id: str | None = None, crm_contact_id: str | None = None, crm_organization_id: str | None = None, not_: dict[str, typing.Any] | None = None, not_assignee_usernames: list[str] | None = None, not_author_username: list[str] | None = None, not_label_name: list[str] | None = None, not_milestone_title: list[str] | None = None, not_milestone_wildcard_id: str | None = None, not_my_reaction_emoji: str | None = None, not_parent_ids: list[int] | None = None, not_release_tag: list[str] | None = None, not_work_item_type_ids: list[int] | None = None, not_work_item_type_names: list[str] | None = None, not_iteration_id: int | None = None, not_iteration_wildcard_id: str | None = None, not_health_status_filter: list[str] | None = None, not_weight: str | None = None, or_: dict[str, typing.Any] | None = None, or_assignee_usernames: list[str] | None = None, or_author_usernames: list[str] | None = None, or_label_names: list[str] | None = None, iteration_id: int | None = None, iteration_wildcard_id: str | None = None, iteration_cadence_id: list[int] | None = None, health_status_filter: str | None = None, weight: str | None = None, weight_wildcard_id: str | None = None, custom_field: list[typing.Any] | None = None, custom_field_custom_field_id: int | None = None, custom_field_custom_field_name: str | None = None, custom_field_selected_option_ids: list[int] | None = None, custom_field_selected_option_values: list[str] | None = None, status: dict[str, typing.Any] | None = None, status_id: int | None = None, status_name: str | None = None, verification_status_widget: dict[str, typing.Any] | None = None, verification_status_widget_verification_status: str | None = None, progress_widget: dict[str, typing.Any] | None = None, progress_widget_greater_than_or_equal_to: int | None = None, progress_widget_less_than_or_equal_to: int | None = None, order_by: str | None = None, sort: str | None = None, fields: str | None = None, features: str | None = None, include_ancestors: bool | None = None, include_descendants: bool | None = None, include_archived: bool | None = None) -> Any`

List work items in a group.

`GET /api/v4/groups/{id}/-/work_items`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_work_items(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a work item in a group.

`POST /api/v4/groups/{id}/-/work_items`

- Flags: neither
- A step that uses it is safe: no
