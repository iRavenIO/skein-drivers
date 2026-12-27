# Driver `github`: dependabot

[All groups](driver-github.md)

## Capabilities

### `dependabot_list_alerts_for_enterprise(enterprise: str, classification: str | None = None, state: str | None = None, severity: str | None = None, ecosystem: str | None = None, package: str | None = None, epss_percentage: str | None = None, has: str | list[str] | None = None, assignee: str | None = None, scope: str | None = None, relationship: str | None = None, sort: str | None = None, direction: str | None = None, before: str | None = None, after: str | None = None, per_page: int | None = None) -> Any`

List Dependabot alerts for an enterprise.

`GET /enterprises/{enterprise}/dependabot/alerts`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_repository_access_for_enterprise(enterprise: str, page: int | None = None, per_page: int | None = None) -> Any`

Lists the repositories Dependabot can access in an enterprise.

`GET /enterprises/{enterprise}/dependabot/repository-access`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_update_repository_access_for_enterprise(enterprise: str, body: dict[str, typing.Any]) -> Any`

Updates Dependabot's repository access list for an enterprise.

`PATCH /enterprises/{enterprise}/dependabot/repository-access`

- Flags: neither
- A step that uses it is safe: no

### `dependabot_set_repository_access_default_level_for_enterprise(enterprise: str, body: dict[str, typing.Any]) -> Any`

Set the default repository access level for Dependabot in an enterprise.

`PUT /enterprises/{enterprise}/dependabot/repository-access/default-level`

- Flags: idempotent
- A step that uses it is safe: yes

### `dependabot_list_alerts_for_org(org: str, classification: str | None = None, state: str | None = None, severity: str | None = None, ecosystem: str | None = None, package: str | None = None, epss_percentage: str | None = None, artifact_registry_url: str | None = None, artifact_registry: str | None = None, has: str | list[str] | None = None, assignee: str | None = None, runtime_risk: str | None = None, scope: str | None = None, relationship: str | None = None, sort: str | None = None, direction: str | None = None, before: str | None = None, after: str | None = None, per_page: int | None = None) -> Any`

List Dependabot alerts for an organization.

`GET /orgs/{org}/dependabot/alerts`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_repository_access_for_org(org: str, page: int | None = None, per_page: int | None = None) -> Any`

Lists the repositories Dependabot can access in an organization.

`GET /orgs/{org}/dependabot/repository-access`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_update_repository_access_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Updates Dependabot's repository access list for an organization.

`PATCH /orgs/{org}/dependabot/repository-access`

- Flags: neither
- A step that uses it is safe: no

### `dependabot_set_repository_access_default_level(org: str, body: dict[str, typing.Any]) -> Any`

Set the default repository access level for Dependabot.

`PUT /orgs/{org}/dependabot/repository-access/default-level`

- Flags: idempotent
- A step that uses it is safe: yes

### `dependabot_list_org_secrets(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List organization secrets.

`GET /orgs/{org}/dependabot/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_get_org_public_key(org: str) -> Any`

Get an organization public key.

`GET /orgs/{org}/dependabot/secrets/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_get_org_secret(org: str, secret_name: str) -> Any`

Get an organization secret.

`GET /orgs/{org}/dependabot/secrets/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_create_or_update_org_secret(org: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Create or update an organization secret.

`PUT /orgs/{org}/dependabot/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `dependabot_delete_org_secret(org: str, secret_name: str) -> Any`

Delete an organization secret.

`DELETE /orgs/{org}/dependabot/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `dependabot_list_selected_repos_for_org_secret(org: str, secret_name: str, page: int | None = None, per_page: int | None = None) -> Any`

List selected repositories for an organization secret.

`GET /orgs/{org}/dependabot/secrets/{secret_name}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_set_selected_repos_for_org_secret(org: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Set selected repositories for an organization secret.

`PUT /orgs/{org}/dependabot/secrets/{secret_name}/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `dependabot_add_selected_repo_to_org_secret(org: str, secret_name: str, repository_id: int) -> Any`

Add selected repository to an organization secret.

`PUT /orgs/{org}/dependabot/secrets/{secret_name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `dependabot_remove_selected_repo_from_org_secret(org: str, secret_name: str, repository_id: int) -> Any`

Remove selected repository from an organization secret.

`DELETE /orgs/{org}/dependabot/secrets/{secret_name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `dependabot_list_alerts_for_repo(owner: str, repo: str, classification: str | None = None, state: str | None = None, severity: str | None = None, ecosystem: str | None = None, package: str | None = None, manifest: str | None = None, epss_percentage: str | None = None, has: str | list[str] | None = None, assignee: str | None = None, scope: str | None = None, relationship: str | None = None, sort: str | None = None, direction: str | None = None, before: str | None = None, after: str | None = None, per_page: int | None = None) -> Any`

List Dependabot alerts for a repository.

`GET /repos/{owner}/{repo}/dependabot/alerts`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_get_alert(owner: str, repo: str, alert_number: int) -> Any`

Get a Dependabot alert.

`GET /repos/{owner}/{repo}/dependabot/alerts/{alert_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_update_alert(owner: str, repo: str, alert_number: int, body: dict[str, typing.Any]) -> Any`

Update a Dependabot alert.

`PATCH /repos/{owner}/{repo}/dependabot/alerts/{alert_number}`

- Flags: neither
- A step that uses it is safe: no

### `dependabot_get_repository_runner_settings(owner: str, repo: str) -> Any`

Get repository Dependabot runner settings.

`GET /repos/{owner}/{repo}/dependabot/runner-settings`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_set_repository_runner_settings(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set repository Dependabot runner settings.

`PUT /repos/{owner}/{repo}/dependabot/runner-settings`

- Flags: idempotent
- A step that uses it is safe: yes

### `dependabot_list_repo_secrets(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository secrets.

`GET /repos/{owner}/{repo}/dependabot/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_get_repo_public_key(owner: str, repo: str) -> Any`

Get a repository public key.

`GET /repos/{owner}/{repo}/dependabot/secrets/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_get_repo_secret(owner: str, repo: str, secret_name: str) -> Any`

Get a repository secret.

`GET /repos/{owner}/{repo}/dependabot/secrets/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `dependabot_create_or_update_repo_secret(owner: str, repo: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Create or update a repository secret.

`PUT /repos/{owner}/{repo}/dependabot/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `dependabot_delete_repo_secret(owner: str, repo: str, secret_name: str) -> Any`

Delete a repository secret.

`DELETE /repos/{owner}/{repo}/dependabot/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `dependabot_trigger_version_update(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Trigger a Dependabot version update.

`POST /repos/{owner}/{repo}/dependabot/updates`

- Flags: neither
- A step that uses it is safe: no

### `dependabot_trigger_multi_ecosystem_group_update(owner: str, repo: str, group_name: str) -> Any`

Trigger Dependabot version updates for a multi-ecosystem group.

`POST /repos/{owner}/{repo}/dependabot/updates/multi-ecosystem-groups/{group_name}`

- Flags: neither
- A step that uses it is safe: no

### `dependabot_get_update_job(owner: str, repo: str, update_job_id: int) -> Any`

Get a Dependabot version update job.

`GET /repos/{owner}/{repo}/dependabot/updates/{update_job_id}`

- Flags: read-only
- A step that uses it is safe: yes
