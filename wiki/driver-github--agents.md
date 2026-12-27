# Driver `github`: agents

[All groups](driver-github.md)

## Capabilities

### `agents_list_org_secrets(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List organization secrets.

`GET /orgs/{org}/agents/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_get_org_public_key(org: str) -> Any`

Get an organization public key.

`GET /orgs/{org}/agents/secrets/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_get_org_secret(org: str, secret_name: str) -> Any`

Get an organization secret.

`GET /orgs/{org}/agents/secrets/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_create_or_update_org_secret(org: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Create or update an organization secret.

`PUT /orgs/{org}/agents/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_delete_org_secret(org: str, secret_name: str) -> Any`

Delete an organization secret.

`DELETE /orgs/{org}/agents/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_list_selected_repos_for_org_secret(org: str, secret_name: str, page: int | None = None, per_page: int | None = None) -> Any`

List selected repositories for an organization secret.

`GET /orgs/{org}/agents/secrets/{secret_name}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_set_selected_repos_for_org_secret(org: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Set selected repositories for an organization secret.

`PUT /orgs/{org}/agents/secrets/{secret_name}/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_add_selected_repo_to_org_secret(org: str, secret_name: str, repository_id: int) -> Any`

Add selected repository to an organization secret.

`PUT /orgs/{org}/agents/secrets/{secret_name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_remove_selected_repo_from_org_secret(org: str, secret_name: str, repository_id: int) -> Any`

Remove selected repository from an organization secret.

`DELETE /orgs/{org}/agents/secrets/{secret_name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_list_org_variables(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List organization variables.

`GET /orgs/{org}/agents/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_create_org_variable(org: str, body: dict[str, typing.Any]) -> Any`

Create an organization variable.

`POST /orgs/{org}/agents/variables`

- Flags: neither
- A step that uses it is safe: no

### `agents_get_org_variable(org: str, name: str) -> Any`

Get an organization variable.

`GET /orgs/{org}/agents/variables/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_update_org_variable(org: str, name: str, body: dict[str, typing.Any]) -> Any`

Update an organization variable.

`PATCH /orgs/{org}/agents/variables/{name}`

- Flags: neither
- A step that uses it is safe: no

### `agents_delete_org_variable(org: str, name: str) -> Any`

Delete an organization variable.

`DELETE /orgs/{org}/agents/variables/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_list_selected_repos_for_org_variable(org: str, name: str, page: int | None = None, per_page: int | None = None) -> Any`

List selected repositories for an organization variable.

`GET /orgs/{org}/agents/variables/{name}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_set_selected_repos_for_org_variable(org: str, name: str, body: dict[str, typing.Any]) -> Any`

Set selected repositories for an organization variable.

`PUT /orgs/{org}/agents/variables/{name}/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_add_selected_repo_to_org_variable(org: str, name: str, repository_id: int) -> Any`

Add selected repository to an organization variable.

`PUT /orgs/{org}/agents/variables/{name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_remove_selected_repo_from_org_variable(org: str, name: str, repository_id: int) -> Any`

Remove selected repository from an organization variable.

`DELETE /orgs/{org}/agents/variables/{name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_list_repo_organization_secrets(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository organization secrets.

`GET /repos/{owner}/{repo}/agents/organization-secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_list_repo_organization_variables(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository organization variables.

`GET /repos/{owner}/{repo}/agents/organization-variables`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_list_repo_secrets(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository secrets.

`GET /repos/{owner}/{repo}/agents/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_get_repo_public_key(owner: str, repo: str) -> Any`

Get a repository public key.

`GET /repos/{owner}/{repo}/agents/secrets/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_get_repo_secret(owner: str, repo: str, secret_name: str) -> Any`

Get a repository secret.

`GET /repos/{owner}/{repo}/agents/secrets/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_create_or_update_repo_secret(owner: str, repo: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Create or update a repository secret.

`PUT /repos/{owner}/{repo}/agents/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_delete_repo_secret(owner: str, repo: str, secret_name: str) -> Any`

Delete a repository secret.

`DELETE /repos/{owner}/{repo}/agents/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agents_list_repo_variables(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository variables.

`GET /repos/{owner}/{repo}/agents/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_create_repo_variable(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a repository variable.

`POST /repos/{owner}/{repo}/agents/variables`

- Flags: neither
- A step that uses it is safe: no

### `agents_get_repo_variable(owner: str, repo: str, name: str) -> Any`

Get a repository variable.

`GET /repos/{owner}/{repo}/agents/variables/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `agents_update_repo_variable(owner: str, repo: str, name: str, body: dict[str, typing.Any]) -> Any`

Update a repository variable.

`PATCH /repos/{owner}/{repo}/agents/variables/{name}`

- Flags: neither
- A step that uses it is safe: no

### `agents_delete_repo_variable(owner: str, repo: str, name: str) -> Any`

Delete a repository variable.

`DELETE /repos/{owner}/{repo}/agents/variables/{name}`

- Flags: idempotent
- A step that uses it is safe: yes
