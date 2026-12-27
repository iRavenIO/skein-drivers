# Driver `gitlab`: Boards

[All groups](driver-gitlab.md)

## Capabilities

### `post_groups_boards(id: str, body: dict[str, typing.Any]) -> Any`

Create a group issue board.

`POST /api/v4/groups/{id}/boards`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_boards(id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all group issue boards in a group.

`GET /api/v4/groups/{id}/boards`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_boards_by_board_id(id: str, board_id: int) -> Any`

Delete a group issue board.

`DELETE /api/v4/groups/{id}/boards/{board_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_boards_by_board_id(id: str, board_id: int) -> Any`

Retrieve a group issue board.

`GET /api/v4/groups/{id}/boards/{board_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_boards_by_board_id(id: str, board_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a group issue board.

`PUT /api/v4/groups/{id}/boards/{board_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_boards_lists(id: str, board_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all group issue board lists.

`GET /api/v4/groups/{id}/boards/{board_id}/lists`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_boards_lists(id: str, board_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Create a group issue board list.

`POST /api/v4/groups/{id}/boards/{board_id}/lists`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_boards_lists_by_list_id(id: str, board_id: int, list_id: int) -> Any`

Retrieve a group issue board list.

`GET /api/v4/groups/{id}/boards/{board_id}/lists/{list_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_boards_lists_by_list_id(id: str, board_id: int, list_id: int, body: dict[str, typing.Any]) -> Any`

Update a group issue board list.

`PUT /api/v4/groups/{id}/boards/{board_id}/lists/{list_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_boards_lists_by_list_id(id: str, board_id: int, list_id: int) -> Any`

Delete a group issue board list.

`DELETE /api/v4/groups/{id}/boards/{board_id}/lists/{list_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_boards(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all project issue boards.

`GET /api/v4/projects/{id}/boards`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_boards(id: str | int, body: dict[str, typing.Any]) -> Any`

Create an issue board.

`POST /api/v4/projects/{id}/boards`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_boards_by_board_id(id: str | int, board_id: int) -> Any`

Retrieve an issue board.

`GET /api/v4/projects/{id}/boards/{board_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_boards_by_board_id(id: str | int, board_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an issue board.

`PUT /api/v4/projects/{id}/boards/{board_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_boards_by_board_id(id: str | int, board_id: int) -> Any`

Delete an issue board.

`DELETE /api/v4/projects/{id}/boards/{board_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_boards_lists(id: str | int, board_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all board lists in an issue board.

`GET /api/v4/projects/{id}/boards/{board_id}/lists`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_boards_lists(id: str | int, board_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Create an issue board list.

`POST /api/v4/projects/{id}/boards/{board_id}/lists`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_boards_lists_by_list_id(id: str | int, board_id: int, list_id: int) -> Any`

Retrieve a board list.

`GET /api/v4/projects/{id}/boards/{board_id}/lists/{list_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_boards_lists_by_list_id(id: str | int, board_id: int, list_id: int, body: dict[str, typing.Any]) -> Any`

Update position of a board list.

`PUT /api/v4/projects/{id}/boards/{board_id}/lists/{list_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_boards_lists_by_list_id(id: str | int, board_id: int, list_id: int) -> Any`

Delete a list from an issue board.

`DELETE /api/v4/projects/{id}/boards/{board_id}/lists/{list_id}`

- Flags: idempotent
- A step that uses it is safe: yes
