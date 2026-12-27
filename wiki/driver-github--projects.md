# Driver `github`: projects

[All groups](driver-github.md)

## Capabilities

### `projects_list_for_org(org: str, q: str | None = None, before: str | None = None, after: str | None = None, per_page: int | None = None) -> Any`

List projects for organization.

`GET /orgs/{org}/projectsV2`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_get_for_org(org: str, project_number: int) -> Any`

Get project for organization.

`GET /orgs/{org}/projectsV2/{project_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_create_draft_item_for_org(org: str, project_number: int, body: dict[str, typing.Any]) -> Any`

Create draft item for organization owned project.

`POST /orgs/{org}/projectsV2/{project_number}/drafts`

- Flags: neither
- A step that uses it is safe: no

### `projects_list_fields_for_org(org: str, project_number: int, per_page: int | None = None, before: str | None = None, after: str | None = None) -> Any`

List project fields for organization.

`GET /orgs/{org}/projectsV2/{project_number}/fields`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_add_field_for_org(org: str, project_number: int, body: dict[str, typing.Any]) -> Any`

Add a field to an organization-owned project.

`POST /orgs/{org}/projectsV2/{project_number}/fields`

- Flags: neither
- A step that uses it is safe: no

### `projects_get_field_for_org(org: str, project_number: int, field_id: int) -> Any`

Get project field for organization.

`GET /orgs/{org}/projectsV2/{project_number}/fields/{field_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_list_items_for_org(org: str, project_number: int, q: str | None = None, fields: str | list[str] | None = None, before: str | None = None, after: str | None = None, per_page: int | None = None) -> Any`

List items for an organization owned project.

`GET /orgs/{org}/projectsV2/{project_number}/items`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_add_item_for_org(org: str, project_number: int, body: dict[str, typing.Any]) -> Any`

Add item to organization owned project.

`POST /orgs/{org}/projectsV2/{project_number}/items`

- Flags: neither
- A step that uses it is safe: no

### `projects_get_org_item(org: str, project_number: int, item_id: int, fields: str | list[str] | None = None) -> Any`

Get an item for an organization owned project.

`GET /orgs/{org}/projectsV2/{project_number}/items/{item_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_update_item_for_org(org: str, project_number: int, item_id: int, body: dict[str, typing.Any]) -> Any`

Update project item for organization.

`PATCH /orgs/{org}/projectsV2/{project_number}/items/{item_id}`

- Flags: neither
- A step that uses it is safe: no

### `projects_delete_item_for_org(org: str, project_number: int, item_id: int) -> Any`

Delete project item for organization.

`DELETE /orgs/{org}/projectsV2/{project_number}/items/{item_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `projects_create_view_for_org(org: str, project_number: int, body: dict[str, typing.Any]) -> Any`

Create a view for an organization-owned project.

`POST /orgs/{org}/projectsV2/{project_number}/views`

- Flags: neither
- A step that uses it is safe: no

### `projects_list_view_items_for_org(org: str, project_number: int, view_number: int, fields: str | list[str] | None = None, before: str | None = None, after: str | None = None, per_page: int | None = None) -> Any`

List items for an organization project view.

`GET /orgs/{org}/projectsV2/{project_number}/views/{view_number}/items`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_create_draft_item_for_authenticated_user(user_id: str, project_number: int, body: dict[str, typing.Any]) -> Any`

Create draft item for user owned project.

`POST /user/{user_id}/projectsV2/{project_number}/drafts`

- Flags: neither
- A step that uses it is safe: no

### `projects_create_view_for_user(user_id: str, project_number: int, body: dict[str, typing.Any]) -> Any`

Create a view for a user-owned project.

`POST /users/{user_id}/projectsV2/{project_number}/views`

- Flags: neither
- A step that uses it is safe: no

### `projects_list_for_user(username: str, q: str | None = None, before: str | None = None, after: str | None = None, per_page: int | None = None) -> Any`

List projects for user.

`GET /users/{username}/projectsV2`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_get_for_user(username: str, project_number: int) -> Any`

Get project for user.

`GET /users/{username}/projectsV2/{project_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_list_fields_for_user(username: str, project_number: int, per_page: int | None = None, before: str | None = None, after: str | None = None) -> Any`

List project fields for user.

`GET /users/{username}/projectsV2/{project_number}/fields`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_add_field_for_user(username: str, project_number: int, body: dict[str, typing.Any]) -> Any`

Add field to user owned project.

`POST /users/{username}/projectsV2/{project_number}/fields`

- Flags: neither
- A step that uses it is safe: no

### `projects_get_field_for_user(username: str, project_number: int, field_id: int) -> Any`

Get project field for user.

`GET /users/{username}/projectsV2/{project_number}/fields/{field_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_list_items_for_user(username: str, project_number: int, before: str | None = None, after: str | None = None, per_page: int | None = None, q: str | None = None, fields: str | list[str] | None = None) -> Any`

List items for a user owned project.

`GET /users/{username}/projectsV2/{project_number}/items`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_add_item_for_user(username: str, project_number: int, body: dict[str, typing.Any]) -> Any`

Add item to user owned project.

`POST /users/{username}/projectsV2/{project_number}/items`

- Flags: neither
- A step that uses it is safe: no

### `projects_get_user_item(username: str, project_number: int, item_id: int, fields: str | list[str] | None = None) -> Any`

Get an item for a user owned project.

`GET /users/{username}/projectsV2/{project_number}/items/{item_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `projects_update_item_for_user(username: str, project_number: int, item_id: int, body: dict[str, typing.Any]) -> Any`

Update project item for user.

`PATCH /users/{username}/projectsV2/{project_number}/items/{item_id}`

- Flags: neither
- A step that uses it is safe: no

### `projects_delete_item_for_user(username: str, project_number: int, item_id: int) -> Any`

Delete project item for user.

`DELETE /users/{username}/projectsV2/{project_number}/items/{item_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `projects_list_view_items_for_user(username: str, project_number: int, view_number: int, fields: str | list[str] | None = None, before: str | None = None, after: str | None = None, per_page: int | None = None) -> Any`

List items for a user project view.

`GET /users/{username}/projectsV2/{project_number}/views/{view_number}/items`

- Flags: read-only
- A step that uses it is safe: yes
