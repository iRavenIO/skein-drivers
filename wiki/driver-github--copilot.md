# Driver `github`: copilot

[All groups](driver-github.md)

## Capabilities

### `copilot_copilot_enterprise_one_day_usage_metrics(enterprise: str, day: str) -> Any`

Get Copilot enterprise usage metrics for a specific day.

`GET /enterprises/{enterprise}/copilot/metrics/reports/enterprise-1-day`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_copilot_enterprise_usage_metrics(enterprise: str) -> Any`

Get Copilot enterprise usage metrics.

`GET /enterprises/{enterprise}/copilot/metrics/reports/enterprise-28-day/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_copilot_enterprise_repos_one_day_report(enterprise: str, day: str) -> Any`

Get Copilot enterprise repository report for a specific day.

`GET /enterprises/{enterprise}/copilot/metrics/reports/repos-1-day`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_copilot_enterprise_user_teams_one_day_report(enterprise: str, day: str) -> Any`

Get Copilot enterprise user-teams report for a specific day.

`GET /enterprises/{enterprise}/copilot/metrics/reports/user-teams-1-day`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_copilot_users_one_day_usage_metrics(enterprise: str, day: str) -> Any`

Get Copilot users usage metrics for a specific day.

`GET /enterprises/{enterprise}/copilot/metrics/reports/users-1-day`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_copilot_users_usage_metrics(enterprise: str) -> Any`

Get Copilot users usage metrics.

`GET /enterprises/{enterprise}/copilot/metrics/reports/users-28-day/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_get_enterprise_code_review_policy(enterprise: str) -> Any`

Get the Copilot code review policy for an enterprise.

`GET /enterprises/{enterprise}/copilot/policies/code-review`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_set_enterprise_code_review_policy(enterprise: str, body: dict[str, typing.Any]) -> Any`

Set the Copilot code review policy for an enterprise.

`PUT /enterprises/{enterprise}/copilot/policies/code-review`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_set_enterprise_coding_agent_policy(enterprise: str, body: dict[str, typing.Any]) -> Any`

Set the coding agent policy for an enterprise.

`PUT /enterprises/{enterprise}/copilot/policies/coding_agent`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_add_organizations_to_enterprise_coding_agent_policy(enterprise: str, body: dict[str, typing.Any]) -> Any`

Add organizations to the enterprise coding agent policy.

`POST /enterprises/{enterprise}/copilot/policies/coding_agent/organizations`

- Flags: neither
- A step that uses it is safe: no

### `copilot_remove_organizations_from_enterprise_coding_agent_policy(enterprise: str, body: dict[str, typing.Any]) -> Any`

Remove organizations from the enterprise coding agent policy.

`DELETE /enterprises/{enterprise}/copilot/policies/coding_agent/organizations`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_set_enterprise_copilot_in_the_cloud_policy(enterprise: str, body: dict[str, typing.Any]) -> Any`

Set the Copilot in the cloud policy for an enterprise.

`PUT /enterprises/{enterprise}/copilot/policies/copilot_in_the_cloud`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_add_organizations_to_enterprise_copilot_in_the_cloud_policy(enterprise: str, body: dict[str, typing.Any]) -> Any`

Add organizations to the enterprise Copilot in the cloud policy.

`POST /enterprises/{enterprise}/copilot/policies/copilot_in_the_cloud/organizations`

- Flags: neither
- A step that uses it is safe: no

### `copilot_remove_organizations_from_enterprise_copilot_in_the_cloud_policy(enterprise: str, body: dict[str, typing.Any]) -> Any`

Remove organizations from the enterprise Copilot in the cloud policy.

`DELETE /enterprises/{enterprise}/copilot/policies/copilot_in_the_cloud/organizations`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_get_copilot_organization_details(org: str) -> Any`

Get Copilot seat information and settings for an organization.

`GET /orgs/{org}/copilot/billing`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_list_copilot_seats(org: str, page: int | None = None, per_page: int | None = None) -> Any`

List all Copilot seat assignments for an organization.

`GET /orgs/{org}/copilot/billing/seats`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_add_copilot_seats_for_teams(org: str, body: dict[str, typing.Any]) -> Any`

Add teams to the Copilot subscription for an organization.

`POST /orgs/{org}/copilot/billing/selected_teams`

- Flags: neither
- A step that uses it is safe: no

### `copilot_cancel_copilot_seat_assignment_for_teams(org: str, body: dict[str, typing.Any]) -> Any`

Remove teams from the Copilot subscription for an organization.

`DELETE /orgs/{org}/copilot/billing/selected_teams`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_add_copilot_seats_for_users(org: str, body: dict[str, typing.Any]) -> Any`

Add users to the Copilot subscription for an organization.

`POST /orgs/{org}/copilot/billing/selected_users`

- Flags: neither
- A step that uses it is safe: no

### `copilot_cancel_copilot_seat_assignment_for_users(org: str, body: dict[str, typing.Any]) -> Any`

Remove users from the Copilot subscription for an organization.

`DELETE /orgs/{org}/copilot/billing/selected_users`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_get_organization_code_review_runner(org: str) -> Any`

Get the Copilot code review runner configuration for an organization.

`GET /orgs/{org}/copilot/code-review/runner`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_set_organization_code_review_runner(org: str, body: dict[str, typing.Any]) -> Any`

Set the Copilot code review runner configuration for an organization.

`PUT /orgs/{org}/copilot/code-review/runner`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_get_organization_code_review_settings(org: str) -> Any`

Get Copilot code review settings for an organization.

`GET /orgs/{org}/copilot/code-review/settings`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_update_organization_code_review_settings(org: str, body: dict[str, typing.Any]) -> Any`

Update Copilot code review settings for an organization.

`PATCH /orgs/{org}/copilot/code-review/settings`

- Flags: neither
- A step that uses it is safe: no

### `copilot_get_copilot_coding_agent_permissions_organization(org: str) -> Any`

Get Copilot cloud agent permissions for an organization.

`GET /orgs/{org}/copilot/coding-agent/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_set_copilot_coding_agent_permissions_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set Copilot cloud agent permissions for an organization.

`PUT /orgs/{org}/copilot/coding-agent/permissions`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_list_copilot_coding_agent_selected_repositories_for_organization(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List repositories enabled for Copilot cloud agent in an organization.

`GET /orgs/{org}/copilot/coding-agent/permissions/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_set_copilot_coding_agent_selected_repositories_for_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set selected repositories for Copilot cloud agent in an organization.

`PUT /orgs/{org}/copilot/coding-agent/permissions/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_enable_copilot_coding_agent_for_repository_in_organization(org: str, repository_id: int) -> Any`

Enable a repository for Copilot cloud agent in an organization.

`PUT /orgs/{org}/copilot/coding-agent/permissions/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_disable_copilot_coding_agent_for_repository_in_organization(org: str, repository_id: int) -> Any`

Disable a repository for Copilot cloud agent in an organization.

`DELETE /orgs/{org}/copilot/coding-agent/permissions/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_copilot_content_exclusion_for_organization(org: str) -> Any`

Get Copilot content exclusion rules for an organization.

`GET /orgs/{org}/copilot/content_exclusion`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_set_copilot_content_exclusion_for_organization(org: str, body: dict[str, typing.Any]) -> Any`

Set Copilot content exclusion rules for an organization.

`PUT /orgs/{org}/copilot/content_exclusion`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_copilot_organization_one_day_usage_metrics(org: str, day: str) -> Any`

Get Copilot organization usage metrics for a specific day.

`GET /orgs/{org}/copilot/metrics/reports/organization-1-day`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_copilot_organization_usage_metrics(org: str) -> Any`

Get Copilot organization usage metrics.

`GET /orgs/{org}/copilot/metrics/reports/organization-28-day/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_copilot_organization_repos_one_day_report(org: str, day: str) -> Any`

Get Copilot organization repository report for a specific day.

`GET /orgs/{org}/copilot/metrics/reports/repos-1-day`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_copilot_organization_user_teams_one_day_report(org: str, day: str) -> Any`

Get Copilot organization user-teams report for a specific day.

`GET /orgs/{org}/copilot/metrics/reports/user-teams-1-day`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_copilot_organization_users_one_day_usage_metrics(org: str, day: str) -> Any`

Get Copilot organization users usage metrics for a specific day.

`GET /orgs/{org}/copilot/metrics/reports/users-1-day`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_copilot_organization_users_usage_metrics(org: str) -> Any`

Get Copilot organization users usage metrics.

`GET /orgs/{org}/copilot/metrics/reports/users-28-day/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_get_organization_code_review_policy(org: str) -> Any`

Get the Copilot code review policy for an organization.

`GET /orgs/{org}/copilot/policies/code-review`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_set_organization_code_review_policy(org: str, body: dict[str, typing.Any]) -> Any`

Set the Copilot code review policy for an organization.

`PUT /orgs/{org}/copilot/policies/code-review`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_get_copilot_seat_details_for_user(org: str, username: str) -> Any`

Get Copilot seat assignment details for a user.

`GET /orgs/{org}/members/{username}/copilot`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_get_copilot_team_customizations(org: str, team_slug: str) -> Any`

Get Copilot customizations for a team.

`GET /orgs/{org}/teams/{team_slug}/copilot/customizations`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_set_copilot_team_customizations(org: str, team_slug: str, body: dict[str, typing.Any]) -> Any`

Set Copilot customizations for a team.

`PUT /orgs/{org}/teams/{team_slug}/copilot/customizations`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_delete_copilot_team_customizations(org: str, team_slug: str) -> Any`

Delete Copilot customizations for a team.

`DELETE /orgs/{org}/teams/{team_slug}/copilot/customizations`

- Flags: idempotent
- A step that uses it is safe: yes

### `copilot_get_copilot_cloud_agent_configuration(owner: str, repo: str) -> Any`

Get Copilot cloud agent configuration for a repository.

`GET /repos/{owner}/{repo}/copilot/cloud-agent/configuration`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_get_repository_code_review_settings(owner: str, repo: str) -> Any`

Get Copilot code review settings for a repository.

`GET /repos/{owner}/{repo}/copilot/code-review/settings`

- Flags: read-only
- A step that uses it is safe: yes

### `copilot_update_repository_code_review_settings(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Update Copilot code review settings for a repository.

`PATCH /repos/{owner}/{repo}/copilot/code-review/settings`

- Flags: neither
- A step that uses it is safe: no
