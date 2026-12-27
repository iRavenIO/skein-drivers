# Driver `gitlab`: Deploy resources

[All groups](driver-gitlab.md)

## Capabilities

### `get_users_project_deploy_keys(user_id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all project deploy keys for a user.

`GET /api/v4/users/{user_id}/project_deploy_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_deployments(id: str | int, page: int | None = None, per_page: int | None = None, order_by: str | None = None, sort: str | None = None, updated_after: str | None = None, updated_before: str | None = None, finished_after: str | None = None, finished_before: str | None = None, environment: str | None = None, status: str | None = None) -> Any`

List all project deployments.

`GET /api/v4/projects/{id}/deployments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_deployments(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a deployment.

`POST /api/v4/projects/{id}/deployments`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_deployments_by_deployment_id(id: str | int, deployment_id: int) -> Any`

Retrieve a deployment.

`GET /api/v4/projects/{id}/deployments/{deployment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_deployments_by_deployment_id(id: str | int, deployment_id: int, body: dict[str, typing.Any]) -> Any`

Update a deployment.

`PUT /api/v4/projects/{id}/deployments/{deployment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_deployments_by_deployment_id(id: str | int, deployment_id: int) -> Any`

Delete a deployment.

`DELETE /api/v4/projects/{id}/deployments/{deployment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_deployments_merge_requests(id: str | int, deployment_id: int, page: int | None = None, per_page: int | None = None, author_id: int | None = None, author_username: str | None = None, assignee_id: int | str | None = None, assignee_username: list[str] | None = None, reviewer_username: str | None = None, labels: list[str] | None = None, milestone: str | None = None, my_reaction_emoji: str | None = None, reviewer_id: int | str | None = None, state: str | None = None, order_by: str | None = None, sort: str | None = None, with_labels_details: bool | None = None, with_merge_status_recheck: bool | None = None, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, merged_after: str | None = None, merged_before: str | None = None, view: str | None = None, scope: str | None = None, source_branch: str | None = None, source_project_id: int | None = None, target_branch: str | None = None, search: str | None = None, in_: str | None = None, wip: str | None = None, draft: bool | None = None, not_: dict[str, typing.Any] | None = None, not_author_id: int | None = None, not_author_username: str | None = None, not_assignee_id: int | str | None = None, not_assignee_username: list[str] | None = None, not_reviewer_username: str | None = None, not_labels: list[str] | None = None, not_milestone: str | None = None, not_my_reaction_emoji: str | None = None, not_reviewer_id: int | None = None, deployed_before: str | None = None, deployed_after: str | None = None, environment: str | None = None, merge_user_id: int | None = None, merge_user_username: str | None = None) -> Any`

List all merge requests associated with a deployment.

`GET /api/v4/projects/{id}/deployments/{deployment_id}/merge_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_deployments_approval(id: str | int, deployment_id: int, body: dict[str, typing.Any]) -> Any`

Approve or reject a deployment.

`POST /api/v4/projects/{id}/deployments/{deployment_id}/approval`

- Flags: neither
- A step that uses it is safe: no

### `get_deploy_tokens(page: int | None = None, per_page: int | None = None, active: bool | None = None) -> Any`

List all deploy tokens.

`GET /api/v4/deploy_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_deploy_tokens(id: str | int, page: int | None = None, per_page: int | None = None, active: bool | None = None) -> Any`

List all project deploy tokens.

`GET /api/v4/projects/{id}/deploy_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_deploy_tokens(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a project deploy token.

`POST /api/v4/projects/{id}/deploy_tokens`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_deploy_tokens_by_token_id(id: str | int, token_id: int) -> Any`

Retrieve a project deploy token.

`GET /api/v4/projects/{id}/deploy_tokens/{token_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_deploy_tokens_by_token_id(id: str | int, token_id: int) -> Any`

Delete a project deploy token.

`DELETE /api/v4/projects/{id}/deploy_tokens/{token_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_deploy_tokens(id: int | str, page: int | None = None, per_page: int | None = None, active: bool | None = None) -> Any`

List all group deploy tokens.

`GET /api/v4/groups/{id}/deploy_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_deploy_tokens(id: int | str, body: dict[str, typing.Any]) -> Any`

Create a group deploy token.

`POST /api/v4/groups/{id}/deploy_tokens`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_deploy_tokens_by_token_id(id: int | str, token_id: int) -> Any`

Retrieve a group deploy token.

`GET /api/v4/groups/{id}/deploy_tokens/{token_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_deploy_tokens_by_token_id(id: int | str, token_id: int) -> Any`

Delete a group deploy token.

`DELETE /api/v4/groups/{id}/deploy_tokens/{token_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_deploy_keys(page: int | None = None, per_page: int | None = None, public: bool | None = None) -> Any`

List all deploy keys.

`GET /api/v4/deploy_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `post_deploy_keys(body: dict[str, typing.Any]) -> Any`

Create a deploy key.

`POST /api/v4/deploy_keys`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_deploy_keys(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all deploy keys for project.

`GET /api/v4/projects/{id}/deploy_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_deploy_keys(id: str | int, body: dict[str, typing.Any]) -> Any`

Add a deploy key for a project.

`POST /api/v4/projects/{id}/deploy_keys`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_deploy_keys_by_key_id(id: str | int, key_id: int) -> Any`

Retrieve a deploy key.

`GET /api/v4/projects/{id}/deploy_keys/{key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_deploy_keys_by_key_id(id: str | int, key_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a deploy key.

`PUT /api/v4/projects/{id}/deploy_keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_deploy_keys_by_key_id(id: str | int, key_id: int) -> Any`

Delete a deploy key.

`DELETE /api/v4/projects/{id}/deploy_keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_deploy_keys_enable(id: str | int, key_id: int) -> Any`

Enable a deploy key.

`POST /api/v4/projects/{id}/deploy_keys/{key_id}/enable`

- Flags: neither
- A step that uses it is safe: no
