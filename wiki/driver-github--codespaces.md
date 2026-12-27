# Driver `github`: codespaces

[All groups](driver-github.md)

## Capabilities

### `codespaces_list_in_organization(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List codespaces for the organization.

`GET /orgs/{org}/codespaces`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_set_codespaces_access(org: str, body: dict[str, typing.Any]) -> Any`

Manage access control for organization codespaces. Deprecated.

`PUT /orgs/{org}/codespaces/access`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_set_codespaces_access_users(org: str, body: dict[str, typing.Any]) -> Any`

Add users to Codespaces access for an organization. Deprecated.

`POST /orgs/{org}/codespaces/access/selected_users`

- Flags: neither
- A step that uses it is safe: no

### `codespaces_delete_codespaces_access_users(org: str, body: dict[str, typing.Any]) -> Any`

Remove users from Codespaces access for an organization. Deprecated.

`DELETE /orgs/{org}/codespaces/access/selected_users`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_list_org_secrets(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List organization secrets.

`GET /orgs/{org}/codespaces/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_get_org_public_key(org: str) -> Any`

Get an organization public key.

`GET /orgs/{org}/codespaces/secrets/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_get_org_secret(org: str, secret_name: str) -> Any`

Get an organization secret.

`GET /orgs/{org}/codespaces/secrets/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_create_or_update_org_secret(org: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Create or update an organization secret.

`PUT /orgs/{org}/codespaces/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_delete_org_secret(org: str, secret_name: str) -> Any`

Delete an organization secret.

`DELETE /orgs/{org}/codespaces/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_list_selected_repos_for_org_secret(org: str, secret_name: str, page: int | None = None, per_page: int | None = None) -> Any`

List selected repositories for an organization secret.

`GET /orgs/{org}/codespaces/secrets/{secret_name}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_set_selected_repos_for_org_secret(org: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Set selected repositories for an organization secret.

`PUT /orgs/{org}/codespaces/secrets/{secret_name}/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_add_selected_repo_to_org_secret(org: str, secret_name: str, repository_id: int) -> Any`

Add selected repository to an organization secret.

`PUT /orgs/{org}/codespaces/secrets/{secret_name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_remove_selected_repo_from_org_secret(org: str, secret_name: str, repository_id: int) -> Any`

Remove selected repository from an organization secret.

`DELETE /orgs/{org}/codespaces/secrets/{secret_name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_get_codespaces_for_user_in_org(org: str, username: str, per_page: int | None = None, page: int | None = None) -> Any`

List codespaces for a user in organization.

`GET /orgs/{org}/members/{username}/codespaces`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_delete_from_organization(org: str, username: str, codespace_name: str) -> Any`

Delete a codespace from the organization.

`DELETE /orgs/{org}/members/{username}/codespaces/{codespace_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_stop_in_organization(org: str, username: str, codespace_name: str) -> Any`

Stop a codespace for an organization user.

`POST /orgs/{org}/members/{username}/codespaces/{codespace_name}/stop`

- Flags: neither
- A step that uses it is safe: no

### `codespaces_list_in_repository_for_authenticated_user(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List codespaces in a repository for the authenticated user.

`GET /repos/{owner}/{repo}/codespaces`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_create_with_repo_for_authenticated_user(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a codespace in a repository.

`POST /repos/{owner}/{repo}/codespaces`

- Flags: neither
- A step that uses it is safe: no

### `codespaces_list_devcontainers_in_repository_for_authenticated_user(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List devcontainer configurations in a repository for the authenticated user.

`GET /repos/{owner}/{repo}/codespaces/devcontainers`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_repo_machines_for_authenticated_user(owner: str, repo: str, location: str | None = None, client_ip: str | None = None, ref: str | None = None) -> Any`

List available machine types for a repository.

`GET /repos/{owner}/{repo}/codespaces/machines`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_pre_flight_with_repo_for_authenticated_user(owner: str, repo: str, ref: str | None = None, client_ip: str | None = None) -> Any`

Get default attributes for a codespace.

`GET /repos/{owner}/{repo}/codespaces/new`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_check_permissions_for_devcontainer(owner: str, repo: str, ref: str, devcontainer_path: str) -> Any`

Check if permissions defined by a devcontainer have been accepted by the authenticated user.

`GET /repos/{owner}/{repo}/codespaces/permissions_check`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_list_repo_secrets(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository secrets.

`GET /repos/{owner}/{repo}/codespaces/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_get_repo_public_key(owner: str, repo: str) -> Any`

Get a repository public key.

`GET /repos/{owner}/{repo}/codespaces/secrets/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_get_repo_secret(owner: str, repo: str, secret_name: str) -> Any`

Get a repository secret.

`GET /repos/{owner}/{repo}/codespaces/secrets/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_create_or_update_repo_secret(owner: str, repo: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Create or update a repository secret.

`PUT /repos/{owner}/{repo}/codespaces/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_delete_repo_secret(owner: str, repo: str, secret_name: str) -> Any`

Delete a repository secret.

`DELETE /repos/{owner}/{repo}/codespaces/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_create_with_pr_for_authenticated_user(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any]) -> Any`

Create a codespace from a pull request.

`POST /repos/{owner}/{repo}/pulls/{pull_number}/codespaces`

- Flags: neither
- A step that uses it is safe: no

### `codespaces_list_for_authenticated_user(per_page: int | None = None, page: int | None = None, repository_id: int | None = None) -> Any`

List codespaces for the authenticated user.

`GET /user/codespaces`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_create_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Create a codespace for the authenticated user.

`POST /user/codespaces`

- Flags: neither
- A step that uses it is safe: no

### `codespaces_list_secrets_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List secrets for the authenticated user.

`GET /user/codespaces/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_get_public_key_for_authenticated_user() -> Any`

Get public key for the authenticated user.

`GET /user/codespaces/secrets/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_get_secret_for_authenticated_user(secret_name: str) -> Any`

Get a secret for the authenticated user.

`GET /user/codespaces/secrets/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_create_or_update_secret_for_authenticated_user(secret_name: str, body: dict[str, typing.Any]) -> Any`

Create or update a secret for the authenticated user.

`PUT /user/codespaces/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_delete_secret_for_authenticated_user(secret_name: str) -> Any`

Delete a secret for the authenticated user.

`DELETE /user/codespaces/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_list_repositories_for_secret_for_authenticated_user(secret_name: str) -> Any`

List selected repositories for a user secret.

`GET /user/codespaces/secrets/{secret_name}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_set_repositories_for_secret_for_authenticated_user(secret_name: str, body: dict[str, typing.Any]) -> Any`

Set selected repositories for a user secret.

`PUT /user/codespaces/secrets/{secret_name}/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_add_repository_for_secret_for_authenticated_user(secret_name: str, repository_id: int) -> Any`

Add a selected repository to a user secret.

`PUT /user/codespaces/secrets/{secret_name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_remove_repository_for_secret_for_authenticated_user(secret_name: str, repository_id: int) -> Any`

Remove a selected repository from a user secret.

`DELETE /user/codespaces/secrets/{secret_name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_get_for_authenticated_user(codespace_name: str) -> Any`

Get a codespace for the authenticated user.

`GET /user/codespaces/{codespace_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_update_for_authenticated_user(codespace_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a codespace for the authenticated user.

`PATCH /user/codespaces/{codespace_name}`

- Flags: neither
- A step that uses it is safe: no

### `codespaces_delete_for_authenticated_user(codespace_name: str) -> Any`

Delete a codespace for the authenticated user.

`DELETE /user/codespaces/{codespace_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `codespaces_export_for_authenticated_user(codespace_name: str) -> Any`

Export a codespace for the authenticated user.

`POST /user/codespaces/{codespace_name}/exports`

- Flags: neither
- A step that uses it is safe: no

### `codespaces_get_export_details_for_authenticated_user(codespace_name: str, export_id: str) -> Any`

Get details about a codespace export.

`GET /user/codespaces/{codespace_name}/exports/{export_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_codespace_machines_for_authenticated_user(codespace_name: str) -> Any`

List machine types for a codespace.

`GET /user/codespaces/{codespace_name}/machines`

- Flags: read-only
- A step that uses it is safe: yes

### `codespaces_publish_for_authenticated_user(codespace_name: str, body: dict[str, typing.Any]) -> Any`

Create a repository from an unpublished codespace.

`POST /user/codespaces/{codespace_name}/publish`

- Flags: neither
- A step that uses it is safe: no

### `codespaces_start_for_authenticated_user(codespace_name: str) -> Any`

Start a codespace for the authenticated user.

`POST /user/codespaces/{codespace_name}/start`

- Flags: neither
- A step that uses it is safe: no

### `codespaces_stop_for_authenticated_user(codespace_name: str) -> Any`

Stop a codespace for the authenticated user.

`POST /user/codespaces/{codespace_name}/stop`

- Flags: neither
- A step that uses it is safe: no
