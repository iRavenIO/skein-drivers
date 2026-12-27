# Driver `gitlab`: Epics

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_related_epic_links(id: str, updated_before: str | None = None, updated_after: str | None = None, created_before: str | None = None, created_after: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all related epic links for a group.

`GET /api/v4/groups/{id}/related_epic_links`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_epics_related_epics(id: str, epic_iid: int) -> Any`

List all linked epics for an epic.

`GET /api/v4/groups/{id}/epics/{epic_iid}/related_epics`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_epics_related_epics(id: str, epic_iid: int, body: dict[str, typing.Any]) -> Any`

Create a related epic link.

`POST /api/v4/groups/{id}/epics/{epic_iid}/related_epics`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_epics_related_epics_by_related_epic_link_id(id: str, epic_iid: int, related_epic_link_id: int) -> Any`

Delete a related epic link.

`DELETE /api/v4/groups/{id}/epics/{epic_iid}/related_epics/{related_epic_link_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_epic_boards(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all epic boards in a group.

`GET /api/v4/groups/{id}/epic_boards`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_epic_boards_by_board_id(id: str, board_id: int) -> Any`

Retrieve a group epic board.

`GET /api/v4/groups/{id}/epic_boards/{board_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_epic_boards_lists(id: str, board_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all group epic board lists.

`GET /api/v4/groups/{id}/epic_boards/{board_id}/lists`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_epic_boards_lists_by_list_id(id: str, board_id: int, list_id: int) -> Any`

Retrieve a group epic board list.

`GET /api/v4/groups/{id}/epic_boards/{board_id}/lists/{list_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_by_id_epics(id: str, order_by: str | None = None, sort: str | None = None, search: str | None = None, state: str | None = None, author_id: int | None = None, author_username: str | None = None, labels: list[str] | None = None, with_labels_details: bool | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, include_ancestor_groups: bool | None = None, include_descendant_groups: bool | None = None, my_reaction_emoji: str | None = None, confidential: bool | None = None, page: int | None = None, per_page: int | None = None, not_: dict[str, typing.Any] | None = None, not_labels: list[str] | None = None, not_author_id: int | None = None, not_author_username: str | None = None) -> Any`

List all group epics.

`GET /api/v4/groups/{id}/epics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_by_id_dash_epics(id: str, order_by: str | None = None, sort: str | None = None, search: str | None = None, state: str | None = None, author_id: int | None = None, author_username: str | None = None, labels: list[str] | None = None, with_labels_details: bool | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, include_ancestor_groups: bool | None = None, include_descendant_groups: bool | None = None, my_reaction_emoji: str | None = None, confidential: bool | None = None, page: int | None = None, per_page: int | None = None, not_: dict[str, typing.Any] | None = None, not_labels: list[str] | None = None, not_author_id: int | None = None, not_author_username: str | None = None) -> Any`

List all group epics.

`GET /api/v4/groups/{id}/-/epics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_by_id_epics_by_epic_iid(id: str, epic_iid: int) -> Any`

Get details of an epic.

`GET /api/v4/groups/{id}/epics/{epic_iid}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_by_id_dash_epics_by_epic_iid(id: str, epic_iid: int) -> Any`

Get details of an epic.

`GET /api/v4/groups/{id}/-/epics/{epic_iid}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_epics(id: str, body: dict[str, typing.Any]) -> Any`

Create a new epic.

`POST /api/v4/groups/{id}/epics`

- Flags: neither
- A step that uses it is safe: no

### `put_groups_epics_by_epic_iid(id: str, epic_iid: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an epic.

`PUT /api/v4/groups/{id}/epics/{epic_iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_epics_by_epic_iid(id: str, epic_iid: int) -> Any`

Destroy an epic.

`DELETE /api/v4/groups/{id}/epics/{epic_iid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_epics_epics(id: str, epic_iid: int) -> Any`

Get related epics.

`GET /api/v4/groups/{id}/epics/{epic_iid}/epics`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_epics_epics(id: str, epic_iid: int, body: dict[str, typing.Any]) -> Any`

Create and relate epic to a parent.

`POST /api/v4/groups/{id}/epics/{epic_iid}/epics`

- Flags: neither
- A step that uses it is safe: no

### `post_groups_epics_epics_by_child_epic_id(id: str, epic_iid: int, child_epic_id: int) -> Any`

Relate epics.

`POST /api/v4/groups/{id}/epics/{epic_iid}/epics/{child_epic_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_epics_epics_by_child_epic_id(id: str, epic_iid: int, child_epic_id: int) -> Any`

Remove epics relation.

`DELETE /api/v4/groups/{id}/epics/{epic_iid}/epics/{child_epic_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_epics_epics_by_child_epic_id(id: str, epic_iid: int, child_epic_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Reorder child epics.

`PUT /api/v4/groups/{id}/epics/{epic_iid}/epics/{child_epic_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_groups_epics_issues_by_epic_issue_id(id: int | str, epic_iid: int | str, epic_issue_id: int | str, body: dict[str, typing.Any] | None = None) -> Any`

Update a related epic link.

`PUT /api/v4/groups/{id}/epics/{epic_iid}/issues/{epic_issue_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_epics_issues_by_epic_issue_id(id: int | str, epic_iid: int | str, epic_issue_id: int | str) -> Any`

Add an issue to an epic.

`POST /api/v4/groups/{id}/epics/{epic_iid}/issues/{epic_issue_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_epics_issues_by_epic_issue_id(id: int | str, epic_iid: int | str, epic_issue_id: int | str) -> Any`

Remove an issue from the epic.

`DELETE /api/v4/groups/{id}/epics/{epic_iid}/issues/{epic_issue_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_by_id_epics_by_epic_iid_issues(id: int | str, epic_iid: int | str, page: int | None = None, per_page: int | None = None) -> Any`

List all issues for an epic.

`GET /api/v4/groups/{id}/epics/{epic_iid}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_by_id_dash_epics_by_epic_iid_issues(id: int | str, epic_iid: int | str, page: int | None = None, per_page: int | None = None) -> Any`

List all issues for an epic.

`GET /api/v4/groups/{id}/-/epics/{epic_iid}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_epics_todo(id: str, epic_iid: int) -> Any`

Create a to-do item for an epic.

`POST /api/v4/groups/{id}/epics/{epic_iid}/todo`

- Flags: neither
- A step that uses it is safe: no
