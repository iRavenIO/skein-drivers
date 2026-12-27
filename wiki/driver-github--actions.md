# Driver `github`: actions

[All groups](driver-github.md)

## Capabilities

### `actions_get_actions_cache_retention_limit_for_enterprise(enterprise: str) -> Any`

Get GitHub Actions cache retention limit for an enterprise.

`GET /enterprises/{enterprise}/actions/cache/retention-limit`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_actions_cache_retention_limit_for_enterprise(enterprise: str, body: dict[str, typing.Any]) -> Any`

Set GitHub Actions cache retention limit for an enterprise.

`PUT /enterprises/{enterprise}/actions/cache/retention-limit`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_actions_cache_storage_limit_for_enterprise(enterprise: str) -> Any`

Get GitHub Actions cache storage limit for an enterprise.

`GET /enterprises/{enterprise}/actions/cache/storage-limit`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_actions_cache_storage_limit_for_enterprise(enterprise: str, body: dict[str, typing.Any]) -> Any`

Set GitHub Actions cache storage limit for an enterprise.

`PUT /enterprises/{enterprise}/actions/cache/storage-limit`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_actions_cache_retention_limit_for_organization(org: str) -> Any`

Get GitHub Actions cache retention limit for an organization.

`GET /organizations/{org}/actions/cache/retention-limit`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_actions_cache_retention_limit_for_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set GitHub Actions cache retention limit for an organization.

`PUT /organizations/{org}/actions/cache/retention-limit`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_actions_cache_storage_limit_for_organization(org: str) -> Any`

Get GitHub Actions cache storage limit for an organization.

`GET /organizations/{org}/actions/cache/storage-limit`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_actions_cache_storage_limit_for_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set GitHub Actions cache storage limit for an organization.

`PUT /organizations/{org}/actions/cache/storage-limit`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_actions_cache_usage_for_org(org: str) -> Any`

Get GitHub Actions cache usage for an organization.

`GET /orgs/{org}/actions/cache/usage`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_actions_cache_usage_by_repo_for_org(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List repositories with GitHub Actions cache usage for an organization.

`GET /orgs/{org}/actions/cache/usage-by-repository`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_list_hosted_runners_for_org(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List GitHub-hosted runners for an organization.

`GET /orgs/{org}/actions/hosted-runners`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_create_hosted_runner_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Create a GitHub-hosted runner for an organization.

`POST /orgs/{org}/actions/hosted-runners`

- Flags: neither
- A step that uses it is safe: no

### `actions_list_custom_images_for_org(org: str) -> Any`

List custom images for an organization.

`GET /orgs/{org}/actions/hosted-runners/images/custom`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_custom_image_for_org(org: str, image_definition_id: int) -> Any`

Get a custom image definition for GitHub Actions Hosted Runners.

`GET /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_delete_custom_image_from_org(org: str, image_definition_id: int) -> Any`

Delete a custom image from the organization.

`DELETE /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_custom_image_versions_for_org(org: str, image_definition_id: int) -> Any`

List image versions of a custom image for an organization.

`GET /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_custom_image_version_for_org(org: str, image_definition_id: int, version: str) -> Any`

Get an image version of a custom image for GitHub Actions Hosted Runners.

`GET /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions/{version}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_delete_custom_image_version_from_org(org: str, image_definition_id: int, version: str) -> Any`

Delete an image version of custom image from the organization.

`DELETE /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions/{version}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_hosted_runners_github_owned_images_for_org(org: str) -> Any`

Get GitHub-owned images for GitHub-hosted runners in an organization.

`GET /orgs/{org}/actions/hosted-runners/images/github-owned`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_hosted_runners_partner_images_for_org(org: str) -> Any`

Get partner images for GitHub-hosted runners in an organization.

`GET /orgs/{org}/actions/hosted-runners/images/partner`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_hosted_runners_limits_for_org(org: str) -> Any`

Get limits on GitHub-hosted runners for an organization.

`GET /orgs/{org}/actions/hosted-runners/limits`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_hosted_runners_machine_specs_for_org(org: str) -> Any`

Get GitHub-hosted runners machine specs for an organization.

`GET /orgs/{org}/actions/hosted-runners/machine-sizes`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_hosted_runners_platforms_for_org(org: str) -> Any`

Get platforms for GitHub-hosted runners in an organization.

`GET /orgs/{org}/actions/hosted-runners/platforms`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_hosted_runner_for_org(org: str, hosted_runner_id: int) -> Any`

Get a GitHub-hosted runner for an organization.

`GET /orgs/{org}/actions/hosted-runners/{hosted_runner_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_update_hosted_runner_for_org(org: str, hosted_runner_id: int, body: dict[str, typing.Any]) -> Any`

Update a GitHub-hosted runner for an organization.

`PATCH /orgs/{org}/actions/hosted-runners/{hosted_runner_id}`

- Flags: neither
- A step that uses it is safe: no

### `actions_delete_hosted_runner_for_org(org: str, hosted_runner_id: int) -> Any`

Delete a GitHub-hosted runner for an organization.

`DELETE /orgs/{org}/actions/hosted-runners/{hosted_runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_github_actions_permissions_organization(org: str) -> Any`

Get GitHub Actions permissions for an organization.

`GET /orgs/{org}/actions/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_github_actions_permissions_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set GitHub Actions permissions for an organization.

`PUT /orgs/{org}/actions/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_artifact_and_log_retention_settings_organization(org: str) -> Any`

Get artifact and log retention settings for an organization.

`GET /orgs/{org}/actions/permissions/artifact-and-log-retention`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_artifact_and_log_retention_settings_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set artifact and log retention settings for an organization.

`PUT /orgs/{org}/actions/permissions/artifact-and-log-retention`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_fork_pr_contributor_approval_permissions_organization(org: str) -> Any`

Get fork PR contributor approval permissions for an organization.

`GET /orgs/{org}/actions/permissions/fork-pr-contributor-approval`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_fork_pr_contributor_approval_permissions_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set fork PR contributor approval permissions for an organization.

`PUT /orgs/{org}/actions/permissions/fork-pr-contributor-approval`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_private_repo_fork_pr_workflows_settings_organization(org: str) -> Any`

Get private repo fork PR workflow settings for an organization.

`GET /orgs/{org}/actions/permissions/fork-pr-workflows-private-repos`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_private_repo_fork_pr_workflows_settings_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set private repo fork PR workflow settings for an organization.

`PUT /orgs/{org}/actions/permissions/fork-pr-workflows-private-repos`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_selected_repositories_enabled_github_actions_organization(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List selected repositories enabled for GitHub Actions in an organization.

`GET /orgs/{org}/actions/permissions/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_selected_repositories_enabled_github_actions_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set selected repositories enabled for GitHub Actions in an organization.

`PUT /orgs/{org}/actions/permissions/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_enable_selected_repository_github_actions_organization(org: str, repository_id: int) -> Any`

Enable a selected repository for GitHub Actions in an organization.

`PUT /orgs/{org}/actions/permissions/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_disable_selected_repository_github_actions_organization(org: str, repository_id: int) -> Any`

Disable a selected repository for GitHub Actions in an organization.

`DELETE /orgs/{org}/actions/permissions/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_allowed_actions_organization(org: str) -> Any`

Get allowed actions and reusable workflows for an organization.

`GET /orgs/{org}/actions/permissions/selected-actions`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_allowed_actions_organization(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Set allowed actions and reusable workflows for an organization.

`PUT /orgs/{org}/actions/permissions/selected-actions`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_self_hosted_runners_permissions_organization(org: str) -> Any`

Get self-hosted runners settings for an organization.

`GET /orgs/{org}/actions/permissions/self-hosted-runners`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_self_hosted_runners_permissions_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set self-hosted runners settings for an organization.

`PUT /orgs/{org}/actions/permissions/self-hosted-runners`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_selected_repositories_self_hosted_runners_organization(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List repositories allowed to use self-hosted runners in an organization.

`GET /orgs/{org}/actions/permissions/self-hosted-runners/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_selected_repositories_self_hosted_runners_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set repositories allowed to use self-hosted runners in an organization.

`PUT /orgs/{org}/actions/permissions/self-hosted-runners/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_enable_selected_repository_self_hosted_runners_organization(org: str, repository_id: int) -> Any`

Add a repository to the list of repositories allowed to use self-hosted runners in an organization.

`PUT /orgs/{org}/actions/permissions/self-hosted-runners/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_disable_selected_repository_self_hosted_runners_organization(org: str, repository_id: int) -> Any`

Remove a repository from the list of repositories allowed to use self-hosted runners in an organization.

`DELETE /orgs/{org}/actions/permissions/self-hosted-runners/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_github_actions_default_workflow_permissions_organization(org: str) -> Any`

Get default workflow permissions for an organization.

`GET /orgs/{org}/actions/permissions/workflow`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_github_actions_default_workflow_permissions_organization(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Set default workflow permissions for an organization.

`PUT /orgs/{org}/actions/permissions/workflow`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_org_actions_policies(org: str, per_page: int | None = None, page: int | None = None, has_parents: bool | None = None) -> Any`

List organization Actions policies.

`GET /orgs/{org}/actions/policies`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_create_org_actions_policy(org: str, body: dict[str, typing.Any]) -> Any`

Create an organization Actions policy.

`POST /orgs/{org}/actions/policies`

- Flags: neither
- A step that uses it is safe: no

### `actions_get_org_actions_policy(org: str, policy_id: int) -> Any`

Get an organization Actions policy.

`GET /orgs/{org}/actions/policies/{policy_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_update_org_actions_policy(org: str, policy_id: int, body: dict[str, typing.Any]) -> Any`

Update an organization Actions policy.

`PUT /orgs/{org}/actions/policies/{policy_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_delete_org_actions_policy(org: str, policy_id: int) -> Any`

Delete an organization Actions policy.

`DELETE /orgs/{org}/actions/policies/{policy_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_self_hosted_runner_groups_for_org(org: str, per_page: int | None = None, page: int | None = None, visible_to_repository: str | None = None) -> Any`

List self-hosted runner groups for an organization.

`GET /orgs/{org}/actions/runner-groups`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_create_self_hosted_runner_group_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Create a self-hosted runner group for an organization.

`POST /orgs/{org}/actions/runner-groups`

- Flags: neither
- A step that uses it is safe: no

### `actions_get_self_hosted_runner_group_for_org(org: str, runner_group_id: int) -> Any`

Get a self-hosted runner group for an organization.

`GET /orgs/{org}/actions/runner-groups/{runner_group_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_update_self_hosted_runner_group_for_org(org: str, runner_group_id: int, body: dict[str, typing.Any]) -> Any`

Update a self-hosted runner group for an organization.

`PATCH /orgs/{org}/actions/runner-groups/{runner_group_id}`

- Flags: neither
- A step that uses it is safe: no

### `actions_delete_self_hosted_runner_group_from_org(org: str, runner_group_id: int) -> Any`

Delete a self-hosted runner group from an organization.

`DELETE /orgs/{org}/actions/runner-groups/{runner_group_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_github_hosted_runners_in_group_for_org(org: str, runner_group_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List GitHub-hosted runners in a group for an organization.

`GET /orgs/{org}/actions/runner-groups/{runner_group_id}/hosted-runners`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_list_repo_access_to_self_hosted_runner_group_in_org(org: str, runner_group_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List repository access to a self-hosted runner group in an organization.

`GET /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_repo_access_to_self_hosted_runner_group_in_org(org: str, runner_group_id: int, body: dict[str, typing.Any]) -> Any`

Set repository access for a self-hosted runner group in an organization.

`PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_add_repo_access_to_self_hosted_runner_group_in_org(org: str, runner_group_id: int, repository_id: int) -> Any`

Add repository access to a self-hosted runner group in an organization.

`PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_remove_repo_access_to_self_hosted_runner_group_in_org(org: str, runner_group_id: int, repository_id: int) -> Any`

Remove repository access to a self-hosted runner group in an organization.

`DELETE /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_self_hosted_runners_in_group_for_org(org: str, runner_group_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List self-hosted runners in a group for an organization.

`GET /orgs/{org}/actions/runner-groups/{runner_group_id}/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_self_hosted_runners_in_group_for_org(org: str, runner_group_id: int, body: dict[str, typing.Any]) -> Any`

Set self-hosted runners in a group for an organization.

`PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/runners`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_add_self_hosted_runner_to_group_for_org(org: str, runner_group_id: int, runner_id: int) -> Any`

Add a self-hosted runner to a group for an organization.

`PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/runners/{runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_remove_self_hosted_runner_from_group_for_org(org: str, runner_group_id: int, runner_id: int) -> Any`

Remove a self-hosted runner from a group for an organization.

`DELETE /orgs/{org}/actions/runner-groups/{runner_group_id}/runners/{runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_self_hosted_runners_for_org(org: str, name: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List self-hosted runners for an organization.

`GET /orgs/{org}/actions/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_runner_version_deprecation_for_org(org: str, version: str) -> Any`

Get runner version end-of-life schedule for an organization.

`GET /orgs/{org}/actions/runners/deprecations/{version}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_list_runner_applications_for_org(org: str) -> Any`

List runner applications for an organization.

`GET /orgs/{org}/actions/runners/downloads`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_generate_runner_jitconfig_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Create configuration for a just-in-time runner for an organization.

`POST /orgs/{org}/actions/runners/generate-jitconfig`

- Flags: neither
- A step that uses it is safe: no

### `actions_create_registration_token_for_org(org: str) -> Any`

Create a registration token for an organization.

`POST /orgs/{org}/actions/runners/registration-token`

- Flags: neither
- A step that uses it is safe: no

### `actions_create_remove_token_for_org(org: str) -> Any`

Create a remove token for an organization.

`POST /orgs/{org}/actions/runners/remove-token`

- Flags: neither
- A step that uses it is safe: no

### `actions_get_self_hosted_runner_for_org(org: str, runner_id: int) -> Any`

Get a self-hosted runner for an organization.

`GET /orgs/{org}/actions/runners/{runner_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_delete_self_hosted_runner_from_org(org: str, runner_id: int) -> Any`

Delete a self-hosted runner from an organization.

`DELETE /orgs/{org}/actions/runners/{runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_labels_for_self_hosted_runner_for_org(org: str, runner_id: int) -> Any`

List labels for a self-hosted runner for an organization.

`GET /orgs/{org}/actions/runners/{runner_id}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_add_custom_labels_to_self_hosted_runner_for_org(org: str, runner_id: int, body: dict[str, typing.Any]) -> Any`

Add custom labels to a self-hosted runner for an organization.

`POST /orgs/{org}/actions/runners/{runner_id}/labels`

- Flags: neither
- A step that uses it is safe: no

### `actions_set_custom_labels_for_self_hosted_runner_for_org(org: str, runner_id: int, body: dict[str, typing.Any]) -> Any`

Set custom labels for a self-hosted runner for an organization.

`PUT /orgs/{org}/actions/runners/{runner_id}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_remove_all_custom_labels_from_self_hosted_runner_for_org(org: str, runner_id: int) -> Any`

Remove all custom labels from a self-hosted runner for an organization.

`DELETE /orgs/{org}/actions/runners/{runner_id}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_remove_custom_label_from_self_hosted_runner_for_org(org: str, runner_id: int, name: str) -> Any`

Remove a custom label from a self-hosted runner for an organization.

`DELETE /orgs/{org}/actions/runners/{runner_id}/labels/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_org_secrets(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List organization secrets.

`GET /orgs/{org}/actions/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_org_public_key(org: str) -> Any`

Get an organization public key.

`GET /orgs/{org}/actions/secrets/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_org_secret(org: str, secret_name: str) -> Any`

Get an organization secret.

`GET /orgs/{org}/actions/secrets/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_create_or_update_org_secret(org: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Create or update an organization secret.

`PUT /orgs/{org}/actions/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_delete_org_secret(org: str, secret_name: str) -> Any`

Delete an organization secret.

`DELETE /orgs/{org}/actions/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_selected_repos_for_org_secret(org: str, secret_name: str, page: int | None = None, per_page: int | None = None) -> Any`

List selected repositories for an organization secret.

`GET /orgs/{org}/actions/secrets/{secret_name}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_selected_repos_for_org_secret(org: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Set selected repositories for an organization secret.

`PUT /orgs/{org}/actions/secrets/{secret_name}/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_add_selected_repo_to_org_secret(org: str, secret_name: str, repository_id: int) -> Any`

Add selected repository to an organization secret.

`PUT /orgs/{org}/actions/secrets/{secret_name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_remove_selected_repo_from_org_secret(org: str, secret_name: str, repository_id: int) -> Any`

Remove selected repository from an organization secret.

`DELETE /orgs/{org}/actions/secrets/{secret_name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_org_variables(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List organization variables.

`GET /orgs/{org}/actions/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_create_org_variable(org: str, body: dict[str, typing.Any]) -> Any`

Create an organization variable.

`POST /orgs/{org}/actions/variables`

- Flags: neither
- A step that uses it is safe: no

### `actions_get_org_variable(org: str, name: str) -> Any`

Get an organization variable.

`GET /orgs/{org}/actions/variables/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_update_org_variable(org: str, name: str, body: dict[str, typing.Any]) -> Any`

Update an organization variable.

`PATCH /orgs/{org}/actions/variables/{name}`

- Flags: neither
- A step that uses it is safe: no

### `actions_delete_org_variable(org: str, name: str) -> Any`

Delete an organization variable.

`DELETE /orgs/{org}/actions/variables/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_selected_repos_for_org_variable(org: str, name: str, page: int | None = None, per_page: int | None = None) -> Any`

List selected repositories for an organization variable.

`GET /orgs/{org}/actions/variables/{name}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_selected_repos_for_org_variable(org: str, name: str, body: dict[str, typing.Any]) -> Any`

Set selected repositories for an organization variable.

`PUT /orgs/{org}/actions/variables/{name}/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_add_selected_repo_to_org_variable(org: str, name: str, repository_id: int) -> Any`

Add selected repository to an organization variable.

`PUT /orgs/{org}/actions/variables/{name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_remove_selected_repo_from_org_variable(org: str, name: str, repository_id: int) -> Any`

Remove selected repository from an organization variable.

`DELETE /orgs/{org}/actions/variables/{name}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_artifacts_for_repo(owner: str, repo: str, per_page: int | None = None, page: int | None = None, name: str | None = None) -> Any`

List artifacts for a repository.

`GET /repos/{owner}/{repo}/actions/artifacts`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_artifact(owner: str, repo: str, artifact_id: int) -> Any`

Get an artifact.

`GET /repos/{owner}/{repo}/actions/artifacts/{artifact_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_delete_artifact(owner: str, repo: str, artifact_id: int) -> Any`

Delete an artifact.

`DELETE /repos/{owner}/{repo}/actions/artifacts/{artifact_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_download_artifact(owner: str, repo: str, artifact_id: int, archive_format: str) -> Any`

Download an artifact.

`GET /repos/{owner}/{repo}/actions/artifacts/{artifact_id}/{archive_format}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_actions_cache_retention_limit_for_repository(owner: str, repo: str) -> Any`

Get GitHub Actions cache retention limit for a repository.

`GET /repos/{owner}/{repo}/actions/cache/retention-limit`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_actions_cache_retention_limit_for_repository(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set GitHub Actions cache retention limit for a repository.

`PUT /repos/{owner}/{repo}/actions/cache/retention-limit`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_actions_cache_storage_limit_for_repository(owner: str, repo: str) -> Any`

Get GitHub Actions cache storage limit for a repository.

`GET /repos/{owner}/{repo}/actions/cache/storage-limit`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_actions_cache_storage_limit_for_repository(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set GitHub Actions cache storage limit for a repository.

`PUT /repos/{owner}/{repo}/actions/cache/storage-limit`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_actions_cache_usage(owner: str, repo: str) -> Any`

Get GitHub Actions cache usage for a repository.

`GET /repos/{owner}/{repo}/actions/cache/usage`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_actions_cache_list(owner: str, repo: str, per_page: int | None = None, page: int | None = None, ref: str | None = None, key: str | None = None, sort: str | None = None, direction: str | None = None) -> Any`

List GitHub Actions caches for a repository.

`GET /repos/{owner}/{repo}/actions/caches`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_delete_actions_cache_by_key(owner: str, repo: str, key: str, ref: str | None = None) -> Any`

Delete GitHub Actions caches for a repository (using a cache key).

`DELETE /repos/{owner}/{repo}/actions/caches`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_delete_actions_cache_by_id(owner: str, repo: str, cache_id: int) -> Any`

Delete a GitHub Actions cache for a repository (using a cache ID).

`DELETE /repos/{owner}/{repo}/actions/caches/{cache_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_concurrency_groups_for_repository(owner: str, repo: str, per_page: int | None = None, after: str | None = None) -> Any`

List concurrency groups for a repository.

`GET /repos/{owner}/{repo}/actions/concurrency_groups`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_concurrency_group_for_repository(owner: str, repo: str, concurrency_group_name: str, ahead_of_run: int | None = None, ahead_of_job: int | None = None) -> Any`

Get a concurrency group for a repository.

`GET /repos/{owner}/{repo}/actions/concurrency_groups/{concurrency_group_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_job_for_workflow_run(owner: str, repo: str, job_id: int) -> Any`

Get a job for a workflow run.

`GET /repos/{owner}/{repo}/actions/jobs/{job_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_download_job_logs_for_workflow_run(owner: str, repo: str, job_id: int) -> Any`

Download job logs for a workflow run.

`GET /repos/{owner}/{repo}/actions/jobs/{job_id}/logs`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_re_run_job_for_workflow_run(owner: str, repo: str, job_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Re-run a job from a workflow run.

`POST /repos/{owner}/{repo}/actions/jobs/{job_id}/rerun`

- Flags: neither
- A step that uses it is safe: no

### `actions_download_step_logs_for_workflow_run_job(owner: str, repo: str, job_id: int, step_number: int) -> Any`

Download step logs for a workflow run job.

`GET /repos/{owner}/{repo}/actions/jobs/{job_id}/steps/{step_number}/logs`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_custom_oidc_sub_claim_for_repo(owner: str, repo: str) -> Any`

Get the customization template for an OIDC subject claim for a repository.

`GET /repos/{owner}/{repo}/actions/oidc/customization/sub`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_custom_oidc_sub_claim_for_repo(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set the customization template for an OIDC subject claim for a repository.

`PUT /repos/{owner}/{repo}/actions/oidc/customization/sub`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_repo_organization_secrets(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository organization secrets.

`GET /repos/{owner}/{repo}/actions/organization-secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_list_repo_organization_variables(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository organization variables.

`GET /repos/{owner}/{repo}/actions/organization-variables`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_github_actions_permissions_repository(owner: str, repo: str) -> Any`

Get GitHub Actions permissions for a repository.

`GET /repos/{owner}/{repo}/actions/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_github_actions_permissions_repository(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set GitHub Actions permissions for a repository.

`PUT /repos/{owner}/{repo}/actions/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_workflow_access_to_repository(owner: str, repo: str) -> Any`

Get the level of access for workflows outside of the repository.

`GET /repos/{owner}/{repo}/actions/permissions/access`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_workflow_access_to_repository(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set the level of access for workflows outside of the repository.

`PUT /repos/{owner}/{repo}/actions/permissions/access`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_artifact_and_log_retention_settings_repository(owner: str, repo: str) -> Any`

Get artifact and log retention settings for a repository.

`GET /repos/{owner}/{repo}/actions/permissions/artifact-and-log-retention`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_artifact_and_log_retention_settings_repository(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set artifact and log retention settings for a repository.

`PUT /repos/{owner}/{repo}/actions/permissions/artifact-and-log-retention`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_fork_pr_contributor_approval_permissions_repository(owner: str, repo: str) -> Any`

Get fork PR contributor approval permissions for a repository.

`GET /repos/{owner}/{repo}/actions/permissions/fork-pr-contributor-approval`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_fork_pr_contributor_approval_permissions_repository(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set fork PR contributor approval permissions for a repository.

`PUT /repos/{owner}/{repo}/actions/permissions/fork-pr-contributor-approval`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_private_repo_fork_pr_workflows_settings_repository(owner: str, repo: str) -> Any`

Get private repo fork PR workflow settings for a repository.

`GET /repos/{owner}/{repo}/actions/permissions/fork-pr-workflows-private-repos`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_private_repo_fork_pr_workflows_settings_repository(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set private repo fork PR workflow settings for a repository.

`PUT /repos/{owner}/{repo}/actions/permissions/fork-pr-workflows-private-repos`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_allowed_actions_repository(owner: str, repo: str) -> Any`

Get allowed actions and reusable workflows for a repository.

`GET /repos/{owner}/{repo}/actions/permissions/selected-actions`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_allowed_actions_repository(owner: str, repo: str, body: dict[str, typing.Any] | None = None) -> Any`

Set allowed actions and reusable workflows for a repository.

`PUT /repos/{owner}/{repo}/actions/permissions/selected-actions`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_github_actions_default_workflow_permissions_repository(owner: str, repo: str) -> Any`

Get default workflow permissions for a repository.

`GET /repos/{owner}/{repo}/actions/permissions/workflow`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_set_github_actions_default_workflow_permissions_repository(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set default workflow permissions for a repository.

`PUT /repos/{owner}/{repo}/actions/permissions/workflow`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_repo_actions_policies(owner: str, repo: str, per_page: int | None = None, page: int | None = None, has_parents: bool | None = None) -> Any`

List repository Actions policies.

`GET /repos/{owner}/{repo}/actions/policies`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_create_repo_actions_policy(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a repository Actions policy.

`POST /repos/{owner}/{repo}/actions/policies`

- Flags: neither
- A step that uses it is safe: no

### `actions_get_repo_actions_policy(owner: str, repo: str, policy_id: int) -> Any`

Get a repository Actions policy.

`GET /repos/{owner}/{repo}/actions/policies/{policy_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_update_repo_actions_policy(owner: str, repo: str, policy_id: int, body: dict[str, typing.Any]) -> Any`

Update a repository Actions policy.

`PUT /repos/{owner}/{repo}/actions/policies/{policy_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_delete_repo_actions_policy(owner: str, repo: str, policy_id: int) -> Any`

Delete a repository Actions policy.

`DELETE /repos/{owner}/{repo}/actions/policies/{policy_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_self_hosted_runners_for_repo(owner: str, repo: str, name: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List self-hosted runners for a repository.

`GET /repos/{owner}/{repo}/actions/runners`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_runner_version_deprecation_for_repo(owner: str, repo: str, version: str) -> Any`

Get runner version end-of-life schedule for a repository.

`GET /repos/{owner}/{repo}/actions/runners/deprecations/{version}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_list_runner_applications_for_repo(owner: str, repo: str) -> Any`

List runner applications for a repository.

`GET /repos/{owner}/{repo}/actions/runners/downloads`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_generate_runner_jitconfig_for_repo(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create configuration for a just-in-time runner for a repository.

`POST /repos/{owner}/{repo}/actions/runners/generate-jitconfig`

- Flags: neither
- A step that uses it is safe: no

### `actions_create_registration_token_for_repo(owner: str, repo: str) -> Any`

Create a registration token for a repository.

`POST /repos/{owner}/{repo}/actions/runners/registration-token`

- Flags: neither
- A step that uses it is safe: no

### `actions_create_remove_token_for_repo(owner: str, repo: str) -> Any`

Create a remove token for a repository.

`POST /repos/{owner}/{repo}/actions/runners/remove-token`

- Flags: neither
- A step that uses it is safe: no

### `actions_get_self_hosted_runner_for_repo(owner: str, repo: str, runner_id: int) -> Any`

Get a self-hosted runner for a repository.

`GET /repos/{owner}/{repo}/actions/runners/{runner_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_delete_self_hosted_runner_from_repo(owner: str, repo: str, runner_id: int) -> Any`

Delete a self-hosted runner from a repository.

`DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_labels_for_self_hosted_runner_for_repo(owner: str, repo: str, runner_id: int) -> Any`

List labels for a self-hosted runner for a repository.

`GET /repos/{owner}/{repo}/actions/runners/{runner_id}/labels`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_add_custom_labels_to_self_hosted_runner_for_repo(owner: str, repo: str, runner_id: int, body: dict[str, typing.Any]) -> Any`

Add custom labels to a self-hosted runner for a repository.

`POST /repos/{owner}/{repo}/actions/runners/{runner_id}/labels`

- Flags: neither
- A step that uses it is safe: no

### `actions_set_custom_labels_for_self_hosted_runner_for_repo(owner: str, repo: str, runner_id: int, body: dict[str, typing.Any]) -> Any`

Set custom labels for a self-hosted runner for a repository.

`PUT /repos/{owner}/{repo}/actions/runners/{runner_id}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_remove_all_custom_labels_from_self_hosted_runner_for_repo(owner: str, repo: str, runner_id: int) -> Any`

Remove all custom labels from a self-hosted runner for a repository.

`DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}/labels`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_remove_custom_label_from_self_hosted_runner_for_repo(owner: str, repo: str, runner_id: int, name: str) -> Any`

Remove a custom label from a self-hosted runner for a repository.

`DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}/labels/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_workflow_runs_for_repo(owner: str, repo: str, actor: str | None = None, branch: str | None = None, event: str | None = None, status: str | None = None, per_page: int | None = None, page: int | None = None, created: str | None = None, exclude_pull_requests: bool | None = None, check_suite_id: int | None = None, head_sha: str | None = None) -> Any`

List workflow runs for a repository.

`GET /repos/{owner}/{repo}/actions/runs`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_workflow_run(owner: str, repo: str, run_id: int, exclude_pull_requests: bool | None = None) -> Any`

Get a workflow run.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_delete_workflow_run(owner: str, repo: str, run_id: int) -> Any`

Delete a workflow run.

`DELETE /repos/{owner}/{repo}/actions/runs/{run_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_reviews_for_run(owner: str, repo: str, run_id: int) -> Any`

Get the review history for a workflow run.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}/approvals`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_approve_workflow_run(owner: str, repo: str, run_id: int) -> Any`

Approve a workflow run for a fork pull request.

`POST /repos/{owner}/{repo}/actions/runs/{run_id}/approve`

- Flags: neither
- A step that uses it is safe: no

### `actions_list_workflow_run_artifacts(owner: str, repo: str, run_id: int, per_page: int | None = None, page: int | None = None, name: str | None = None, direction: str | None = None) -> Any`

List workflow run artifacts.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}/artifacts`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_workflow_run_attempt(owner: str, repo: str, run_id: int, attempt_number: int, exclude_pull_requests: bool | None = None) -> Any`

Get a workflow run attempt.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_list_jobs_for_workflow_run_attempt(owner: str, repo: str, run_id: int, attempt_number: int, per_page: int | None = None, page: int | None = None) -> Any`

List jobs for a workflow run attempt.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_download_workflow_run_attempt_logs(owner: str, repo: str, run_id: int, attempt_number: int) -> Any`

Download workflow run attempt logs.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}/logs`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_cancel_workflow_run(owner: str, repo: str, run_id: int) -> Any`

Cancel a workflow run.

`POST /repos/{owner}/{repo}/actions/runs/{run_id}/cancel`

- Flags: neither
- A step that uses it is safe: no

### `actions_list_concurrency_groups_for_workflow_run(owner: str, repo: str, run_id: int, per_page: int | None = None, before: str | None = None, after: str | None = None) -> Any`

List concurrency groups for a workflow run.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}/concurrency_groups`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_review_custom_gates_for_run(owner: str, repo: str, run_id: int, body: dict[str, typing.Any]) -> Any`

Review custom deployment protection rules for a workflow run.

`POST /repos/{owner}/{repo}/actions/runs/{run_id}/deployment_protection_rule`

- Flags: neither
- A step that uses it is safe: no

### `actions_force_cancel_workflow_run(owner: str, repo: str, run_id: int) -> Any`

Force cancel a workflow run.

`POST /repos/{owner}/{repo}/actions/runs/{run_id}/force-cancel`

- Flags: neither
- A step that uses it is safe: no

### `actions_list_jobs_for_workflow_run(owner: str, repo: str, run_id: int, filter: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List jobs for a workflow run.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}/jobs`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_download_workflow_run_logs(owner: str, repo: str, run_id: int) -> Any`

Download workflow run logs.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}/logs`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_delete_workflow_run_logs(owner: str, repo: str, run_id: int) -> Any`

Delete workflow run logs.

`DELETE /repos/{owner}/{repo}/actions/runs/{run_id}/logs`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_get_pending_deployments_for_run(owner: str, repo: str, run_id: int) -> Any`

Get pending deployments for a workflow run.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}/pending_deployments`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_review_pending_deployments_for_run(owner: str, repo: str, run_id: int, body: dict[str, typing.Any]) -> Any`

Review pending deployments for a workflow run.

`POST /repos/{owner}/{repo}/actions/runs/{run_id}/pending_deployments`

- Flags: neither
- A step that uses it is safe: no

### `actions_re_run_workflow(owner: str, repo: str, run_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Re-run a workflow.

`POST /repos/{owner}/{repo}/actions/runs/{run_id}/rerun`

- Flags: neither
- A step that uses it is safe: no

### `actions_re_run_workflow_failed_jobs(owner: str, repo: str, run_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Re-run failed jobs from a workflow run.

`POST /repos/{owner}/{repo}/actions/runs/{run_id}/rerun-failed-jobs`

- Flags: neither
- A step that uses it is safe: no

### `actions_get_workflow_run_usage(owner: str, repo: str, run_id: int) -> Any`

Get workflow run usage.

`GET /repos/{owner}/{repo}/actions/runs/{run_id}/timing`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_list_repo_secrets(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository secrets.

`GET /repos/{owner}/{repo}/actions/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_repo_public_key(owner: str, repo: str) -> Any`

Get a repository public key.

`GET /repos/{owner}/{repo}/actions/secrets/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_repo_secret(owner: str, repo: str, secret_name: str) -> Any`

Get a repository secret.

`GET /repos/{owner}/{repo}/actions/secrets/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_create_or_update_repo_secret(owner: str, repo: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Create or update a repository secret.

`PUT /repos/{owner}/{repo}/actions/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_delete_repo_secret(owner: str, repo: str, secret_name: str) -> Any`

Delete a repository secret.

`DELETE /repos/{owner}/{repo}/actions/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_repo_variables(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository variables.

`GET /repos/{owner}/{repo}/actions/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_create_repo_variable(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a repository variable.

`POST /repos/{owner}/{repo}/actions/variables`

- Flags: neither
- A step that uses it is safe: no

### `actions_get_repo_variable(owner: str, repo: str, name: str) -> Any`

Get a repository variable.

`GET /repos/{owner}/{repo}/actions/variables/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_update_repo_variable(owner: str, repo: str, name: str, body: dict[str, typing.Any]) -> Any`

Update a repository variable.

`PATCH /repos/{owner}/{repo}/actions/variables/{name}`

- Flags: neither
- A step that uses it is safe: no

### `actions_delete_repo_variable(owner: str, repo: str, name: str) -> Any`

Delete a repository variable.

`DELETE /repos/{owner}/{repo}/actions/variables/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_repo_workflows(owner: str, repo: str, per_page: int | None = None, page: int | None = None) -> Any`

List repository workflows.

`GET /repos/{owner}/{repo}/actions/workflows`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_workflow(owner: str, repo: str, workflow_id: int | str) -> Any`

Get a workflow.

`GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_disable_workflow(owner: str, repo: str, workflow_id: int | str) -> Any`

Disable a workflow.

`PUT /repos/{owner}/{repo}/actions/workflows/{workflow_id}/disable`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_create_workflow_dispatch(owner: str, repo: str, workflow_id: int | str, body: dict[str, typing.Any]) -> Any`

Create a workflow dispatch event.

`POST /repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches`

- Flags: neither
- A step that uses it is safe: no

### `actions_enable_workflow(owner: str, repo: str, workflow_id: int | str) -> Any`

Enable a workflow.

`PUT /repos/{owner}/{repo}/actions/workflows/{workflow_id}/enable`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_workflow_runs(owner: str, repo: str, workflow_id: int | str, actor: str | None = None, branch: str | None = None, event: str | None = None, status: str | None = None, per_page: int | None = None, page: int | None = None, created: str | None = None, exclude_pull_requests: bool | None = None, check_suite_id: int | None = None, head_sha: str | None = None) -> Any`

List workflow runs for a workflow.

`GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}/runs`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_workflow_usage(owner: str, repo: str, workflow_id: int | str) -> Any`

Get workflow usage.

`GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}/timing`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_list_environment_secrets(owner: str, repo: str, environment_name: str, per_page: int | None = None, page: int | None = None) -> Any`

List environment secrets.

`GET /repos/{owner}/{repo}/environments/{environment_name}/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_environment_public_key(owner: str, repo: str, environment_name: str) -> Any`

Get an environment public key.

`GET /repos/{owner}/{repo}/environments/{environment_name}/secrets/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_get_environment_secret(owner: str, repo: str, environment_name: str, secret_name: str) -> Any`

Get an environment secret.

`GET /repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_create_or_update_environment_secret(owner: str, repo: str, environment_name: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Create or update an environment secret.

`PUT /repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_delete_environment_secret(owner: str, repo: str, environment_name: str, secret_name: str) -> Any`

Delete an environment secret.

`DELETE /repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `actions_list_environment_variables(owner: str, repo: str, environment_name: str, per_page: int | None = None, page: int | None = None) -> Any`

List environment variables.

`GET /repos/{owner}/{repo}/environments/{environment_name}/variables`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_create_environment_variable(owner: str, repo: str, environment_name: str, body: dict[str, typing.Any]) -> Any`

Create an environment variable.

`POST /repos/{owner}/{repo}/environments/{environment_name}/variables`

- Flags: neither
- A step that uses it is safe: no

### `actions_get_environment_variable(owner: str, repo: str, environment_name: str, name: str) -> Any`

Get an environment variable.

`GET /repos/{owner}/{repo}/environments/{environment_name}/variables/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `actions_update_environment_variable(owner: str, repo: str, environment_name: str, name: str, body: dict[str, typing.Any]) -> Any`

Update an environment variable.

`PATCH /repos/{owner}/{repo}/environments/{environment_name}/variables/{name}`

- Flags: neither
- A step that uses it is safe: no

### `actions_delete_environment_variable(owner: str, repo: str, environment_name: str, name: str) -> Any`

Delete an environment variable.

`DELETE /repos/{owner}/{repo}/environments/{environment_name}/variables/{name}`

- Flags: idempotent
- A step that uses it is safe: yes
