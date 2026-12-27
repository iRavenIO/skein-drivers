# Driver `github`: copilot-spaces

[All groups](driver-github.md)

## Capabilities

### `copilot_spaces_list_for_org(org: str, per_page: int | None = None, before: str | None = None, after: str | None = None) -> Any`

List organization Copilot Spaces.

`GET /orgs/{org}/copilot-spaces`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_spaces_create_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Create an organization Copilot Space.

`POST /orgs/{org}/copilot-spaces`

- Flags: neither
- A step that uses it is safe: no

### `copilot_spaces_get_for_org(org: str, space_number: int) -> Any`

Get an organization Copilot Space.

`GET /orgs/{org}/copilot-spaces/{space_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_spaces_update_for_org(org: str, space_number: int, body: dict[str, typing.Any]) -> Any`

Set an organization Copilot Space.

`PUT /orgs/{org}/copilot-spaces/{space_number}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_delete_for_org(org: str, space_number: int) -> Any`

Delete an organization Copilot Space.

`DELETE /orgs/{org}/copilot-spaces/{space_number}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_list_collaborators_for_org(org: str, space_number: int) -> Any`

List collaborators for an organization Copilot Space.

`GET /orgs/{org}/copilot-spaces/{space_number}/collaborators`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_spaces_add_collaborator_for_org(org: str, space_number: int, body: dict[str, typing.Any]) -> Any`

Add a collaborator to an organization Copilot Space.

`POST /orgs/{org}/copilot-spaces/{space_number}/collaborators`

- Flags: neither
- A step that uses it is safe: no

### `copilot_spaces_update_collaborator_for_org(org: str, space_number: int, actor_type: str, actor_identifier: str, body: dict[str, typing.Any]) -> Any`

Set a collaborator role for an organization Copilot Space.

`PUT /orgs/{org}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_remove_collaborator_for_org(org: str, space_number: int, actor_type: str, actor_identifier: str) -> Any`

Remove a collaborator from an organization Copilot Space.

`DELETE /orgs/{org}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_list_resources_for_org(org: str, space_number: int) -> Any`

List resources for an organization Copilot Space.

`GET /orgs/{org}/copilot-spaces/{space_number}/resources`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_spaces_create_resource_for_org(org: str, space_number: int, body: dict[str, typing.Any]) -> Any`

Create a resource for an organization Copilot Space.

`POST /orgs/{org}/copilot-spaces/{space_number}/resources`

- Flags: neither
- A step that uses it is safe: no

### `copilot_spaces_get_resource_for_org(org: str, space_number: int, space_resource_id: int) -> Any`

Get a resource for an organization Copilot Space.

`GET /orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_spaces_update_resource_for_org(org: str, space_number: int, space_resource_id: int, body: dict[str, typing.Any]) -> Any`

Set a resource for an organization Copilot Space.

`PUT /orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_delete_resource_for_org(org: str, space_number: int, space_resource_id: int) -> Any`

Delete a resource from an organization Copilot Space.

`DELETE /orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_list_for_user(username: str, per_page: int | None = None, before: str | None = None, after: str | None = None) -> Any`

List Copilot Spaces for a user.

`GET /users/{username}/copilot-spaces`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_spaces_create_for_user(username: str, body: dict[str, typing.Any]) -> Any`

Create a Copilot Space for a user.

`POST /users/{username}/copilot-spaces`

- Flags: neither
- A step that uses it is safe: no

### `copilot_spaces_get_for_user(username: str, space_number: int) -> Any`

Get a Copilot Space for a user.

`GET /users/{username}/copilot-spaces/{space_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_spaces_update_for_user(username: str, space_number: int, body: dict[str, typing.Any]) -> Any`

Set a Copilot Space for a user.

`PUT /users/{username}/copilot-spaces/{space_number}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_delete_for_user(username: str, space_number: int) -> Any`

Delete a Copilot Space for a user.

`DELETE /users/{username}/copilot-spaces/{space_number}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_list_collaborators_for_user(username: str, space_number: int) -> Any`

List collaborators for a Copilot Space for a user.

`GET /users/{username}/copilot-spaces/{space_number}/collaborators`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_spaces_add_collaborator_for_user(username: str, space_number: int, body: dict[str, typing.Any]) -> Any`

Add a collaborator to a Copilot Space for a user.

`POST /users/{username}/copilot-spaces/{space_number}/collaborators`

- Flags: neither
- A step that uses it is safe: no

### `copilot_spaces_update_collaborator_for_user(username: str, space_number: int, actor_type: str, actor_identifier: str, body: dict[str, typing.Any]) -> Any`

Set a collaborator role for a Copilot Space for a user.

`PUT /users/{username}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_remove_collaborator_for_user(username: str, space_number: int, actor_type: str, actor_identifier: str) -> Any`

Remove a collaborator from a Copilot Space for a user.

`DELETE /users/{username}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_list_resources_for_user(username: str, space_number: int) -> Any`

List resources for a Copilot Space for a user.

`GET /users/{username}/copilot-spaces/{space_number}/resources`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_spaces_create_resource_for_user(username: str, space_number: int, body: dict[str, typing.Any]) -> Any`

Create a resource for a Copilot Space for a user.

`POST /users/{username}/copilot-spaces/{space_number}/resources`

- Flags: neither
- A step that uses it is safe: no

### `copilot_spaces_get_resource_for_user(username: str, space_number: int, space_resource_id: int) -> Any`

Get a resource for a Copilot Space for a user.

`GET /users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_spaces_update_resource_for_user(username: str, space_number: int, space_resource_id: int, body: dict[str, typing.Any]) -> Any`

Set a resource for a Copilot Space for a user.

`PUT /users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_spaces_delete_resource_for_user(username: str, space_number: int, space_resource_id: int) -> Any`

Delete a resource from a Copilot Space for a user.

`DELETE /users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}`

- Flags: idempotent
- A step that uses it is safe: yes
