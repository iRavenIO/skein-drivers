# Driver `github`: orgs

[All groups](driver-github.md)

## Capabilities

### `orgs_list(since: int | None = None, per_page: int | None = None) -> Any`

List organizations.

`GET /organizations`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_get(org: str) -> Any`

Get an organization.

`GET /orgs/{org}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_update(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an organization.

`PATCH /orgs/{org}`

- Flags: neither
- A step that uses it is safe: no

### `orgs_delete(org: str) -> Any`

Delete an organization.

`DELETE /orgs/{org}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_create_artifact_deployment_record(org: str, body: dict[str, typing.Any]) -> Any`

Create an artifact deployment record.

`POST /orgs/{org}/artifacts/metadata/deployment-record`

- Flags: neither
- A step that uses it is safe: no

### `orgs_set_cluster_deployment_records(org: str, cluster: str, body: dict[str, typing.Any]) -> Any`

Set cluster deployment records.

`POST /orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}`

- Flags: neither
- A step that uses it is safe: no

### `orgs_create_cluster_deployment_records_job(org: str, cluster: str, body: dict[str, typing.Any]) -> Any`

Create a cluster deployment records job.

`POST /orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}/jobs`

- Flags: neither
- A step that uses it is safe: no

### `orgs_get_cluster_deployment_records_job(org: str, cluster: str, job_id: int) -> Any`

Get cluster deployment records job status.

`GET /orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}/jobs/{job_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_create_artifact_storage_record(org: str, body: dict[str, typing.Any]) -> Any`

Create artifact metadata storage record.

`POST /orgs/{org}/artifacts/metadata/storage-record`

- Flags: neither
- A step that uses it is safe: no

### `orgs_list_artifact_deployment_records(org: str, subject_digest: str) -> Any`

List artifact deployment records.

`GET /orgs/{org}/artifacts/{subject_digest}/metadata/deployment-records`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_artifact_storage_records(org: str, subject_digest: str) -> Any`

List artifact storage records.

`GET /orgs/{org}/artifacts/{subject_digest}/metadata/storage-records`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_attestations_bulk(org: str, body: dict[str, typing.Any], per_page: int | None = None, before: str | None = None, after: str | None = None) -> Any`

List attestations by bulk subject digests.

`POST /orgs/{org}/attestations/bulk-list`

- Flags: neither
- A step that uses it is safe: no

### `orgs_delete_attestations_bulk(org: str, body: dict[str, typing.Any]) -> Any`

Delete attestations in bulk.

`POST /orgs/{org}/attestations/delete-request`

- Flags: neither
- A step that uses it is safe: no

### `orgs_delete_attestations_by_subject_digest(org: str, subject_digest: str) -> Any`

Delete attestations by subject digest.

`DELETE /orgs/{org}/attestations/digest/{subject_digest}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_list_attestation_repositories(org: str, per_page: int | None = None, before: str | None = None, after: str | None = None, predicate_type: str | None = None) -> Any`

List attestation repositories.

`GET /orgs/{org}/attestations/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_delete_attestations_by_id(org: str, attestation_id: int) -> Any`

Delete attestations by ID.

`DELETE /orgs/{org}/attestations/{attestation_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_list_attestations(org: str, subject_digest: str, per_page: int | None = None, before: str | None = None, after: str | None = None, predicate_type: str | None = None) -> Any`

List attestations.

`GET /orgs/{org}/attestations/{subject_digest}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_blocked_users(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List users blocked by an organization.

`GET /orgs/{org}/blocks`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_check_blocked_user(org: str, username: str) -> Any`

Check if a user is blocked by an organization.

`GET /orgs/{org}/blocks/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_block_user(org: str, username: str) -> Any`

Block a user from an organization.

`PUT /orgs/{org}/blocks/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_unblock_user(org: str, username: str) -> Any`

Unblock a user from an organization.

`DELETE /orgs/{org}/blocks/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_list_failed_invitations(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List failed organization invitations.

`GET /orgs/{org}/failed_invitations`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_webhooks(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List organization webhooks.

`GET /orgs/{org}/hooks`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_create_webhook(org: str, body: dict[str, typing.Any]) -> Any`

Create an organization webhook.

`POST /orgs/{org}/hooks`

- Flags: neither
- A step that uses it is safe: no

### `orgs_get_webhook(org: str, hook_id: int) -> Any`

Get an organization webhook.

`GET /orgs/{org}/hooks/{hook_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_update_webhook(org: str, hook_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update an organization webhook.

`PATCH /orgs/{org}/hooks/{hook_id}`

- Flags: neither
- A step that uses it is safe: no

### `orgs_delete_webhook(org: str, hook_id: int) -> Any`

Delete an organization webhook.

`DELETE /orgs/{org}/hooks/{hook_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_get_webhook_config_for_org(org: str, hook_id: int) -> Any`

Get a webhook configuration for an organization.

`GET /orgs/{org}/hooks/{hook_id}/config`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_update_webhook_config_for_org(org: str, hook_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a webhook configuration for an organization.

`PATCH /orgs/{org}/hooks/{hook_id}/config`

- Flags: neither
- A step that uses it is safe: no

### `orgs_list_webhook_deliveries(org: str, hook_id: int, per_page: int | None = None, cursor: str | None = None, status: str | None = None) -> Any`

List deliveries for an organization webhook.

`GET /orgs/{org}/hooks/{hook_id}/deliveries`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_get_webhook_delivery(org: str, hook_id: int, delivery_id: int) -> Any`

Get a webhook delivery for an organization webhook.

`GET /orgs/{org}/hooks/{hook_id}/deliveries/{delivery_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_redeliver_webhook_delivery(org: str, hook_id: int, delivery_id: int) -> Any`

Redeliver a delivery for an organization webhook.

`POST /orgs/{org}/hooks/{hook_id}/deliveries/{delivery_id}/attempts`

- Flags: neither
- A step that uses it is safe: no

### `orgs_ping_webhook(org: str, hook_id: int) -> Any`

Ping an organization webhook.

`POST /orgs/{org}/hooks/{hook_id}/pings`

- Flags: neither
- A step that uses it is safe: no

### `api_insights_get_route_stats_by_actor(org: str, actor_type: str, actor_id: int, min_timestamp: str, max_timestamp: str | None = None, page: int | None = None, per_page: int | None = None, direction: str | None = None, sort: list[str] | None = None, api_route_substring: str | None = None) -> Any`

Get route stats by actor.

`GET /orgs/{org}/insights/api/route-stats/{actor_type}/{actor_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `api_insights_get_subject_stats(org: str, min_timestamp: str, max_timestamp: str | None = None, page: int | None = None, per_page: int | None = None, direction: str | None = None, sort: list[str] | None = None, subject_name_substring: str | None = None) -> Any`

Get subject stats.

`GET /orgs/{org}/insights/api/subject-stats`

- Flags: read-only
- A step that uses it is safe: yes

### `api_insights_get_summary_stats(org: str, min_timestamp: str, max_timestamp: str | None = None) -> Any`

Get summary stats.

`GET /orgs/{org}/insights/api/summary-stats`

- Flags: read-only
- A step that uses it is safe: yes

### `api_insights_get_summary_stats_by_user(org: str, user_id: str, min_timestamp: str, max_timestamp: str | None = None) -> Any`

Get summary stats by user.

`GET /orgs/{org}/insights/api/summary-stats/users/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `api_insights_get_summary_stats_by_actor(org: str, actor_type: str, actor_id: int, min_timestamp: str, max_timestamp: str | None = None) -> Any`

Get summary stats by actor.

`GET /orgs/{org}/insights/api/summary-stats/{actor_type}/{actor_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `api_insights_get_time_stats(org: str, min_timestamp: str, timestamp_increment: str, max_timestamp: str | None = None) -> Any`

Get time stats.

`GET /orgs/{org}/insights/api/time-stats`

- Flags: read-only
- A step that uses it is safe: yes

### `api_insights_get_time_stats_by_user(org: str, user_id: str, min_timestamp: str, timestamp_increment: str, max_timestamp: str | None = None) -> Any`

Get time stats by user.

`GET /orgs/{org}/insights/api/time-stats/users/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `api_insights_get_time_stats_by_actor(org: str, actor_type: str, actor_id: int, min_timestamp: str, timestamp_increment: str, max_timestamp: str | None = None) -> Any`

Get time stats by actor.

`GET /orgs/{org}/insights/api/time-stats/{actor_type}/{actor_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `api_insights_get_user_stats(org: str, user_id: str, min_timestamp: str, max_timestamp: str | None = None, page: int | None = None, per_page: int | None = None, direction: str | None = None, sort: list[str] | None = None, actor_name_substring: str | None = None) -> Any`

Get user stats.

`GET /orgs/{org}/insights/api/user-stats/{user_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_app_installations(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List app installations for an organization.

`GET /orgs/{org}/installations`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_pending_invitations(org: str, per_page: int | None = None, page: int | None = None, role: str | None = None, invitation_source: str | None = None) -> Any`

List pending organization invitations.

`GET /orgs/{org}/invitations`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_create_invitation(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Create an organization invitation.

`POST /orgs/{org}/invitations`

- Flags: neither
- A step that uses it is safe: no

### `orgs_cancel_invitation(org: str, invitation_id: int) -> Any`

Cancel an organization invitation.

`DELETE /orgs/{org}/invitations/{invitation_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_list_invitation_teams(org: str, invitation_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List organization invitation teams.

`GET /orgs/{org}/invitations/{invitation_id}/teams`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_issue_fields(org: str) -> Any`

List issue fields for an organization.

`GET /orgs/{org}/issue-fields`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_create_issue_field(org: str, body: dict[str, typing.Any]) -> Any`

Create issue field for an organization.

`POST /orgs/{org}/issue-fields`

- Flags: neither
- A step that uses it is safe: no

### `orgs_update_issue_field(org: str, issue_field_id: int, body: dict[str, typing.Any]) -> Any`

Update issue field for an organization.

`PATCH /orgs/{org}/issue-fields/{issue_field_id}`

- Flags: neither
- A step that uses it is safe: no

### `orgs_delete_issue_field(org: str, issue_field_id: int) -> Any`

Delete issue field for an organization.

`DELETE /orgs/{org}/issue-fields/{issue_field_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_list_issue_types(org: str) -> Any`

List issue types for an organization.

`GET /orgs/{org}/issue-types`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_create_issue_type(org: str, body: dict[str, typing.Any]) -> Any`

Create issue type for an organization.

`POST /orgs/{org}/issue-types`

- Flags: neither
- A step that uses it is safe: no

### `orgs_update_issue_type(org: str, issue_type_id: int, body: dict[str, typing.Any]) -> Any`

Update issue type for an organization.

`PUT /orgs/{org}/issue-types/{issue_type_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_delete_issue_type(org: str, issue_type_id: int) -> Any`

Delete issue type for an organization.

`DELETE /orgs/{org}/issue-types/{issue_type_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_list_members(org: str, filter: str | None = None, role: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List organization members.

`GET /orgs/{org}/members`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_check_membership_for_user(org: str, username: str) -> Any`

Check organization membership for a user.

`GET /orgs/{org}/members/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_remove_member(org: str, username: str) -> Any`

Remove an organization member.

`DELETE /orgs/{org}/members/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_get_membership_for_user(org: str, username: str) -> Any`

Get organization membership for a user.

`GET /orgs/{org}/memberships/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_set_membership_for_user(org: str, username: str, body: dict[str, typing.Any] | None = None) -> Any`

Set organization membership for a user.

`PUT /orgs/{org}/memberships/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_remove_membership_for_user(org: str, username: str) -> Any`

Remove organization membership for a user.

`DELETE /orgs/{org}/memberships/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_list_org_roles(org: str) -> Any`

Get all organization roles for an organization.

`GET /orgs/{org}/organization-roles`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_revoke_all_org_roles_team(org: str, team_slug: str) -> Any`

Remove all organization roles for a team.

`DELETE /orgs/{org}/organization-roles/teams/{team_slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_assign_team_to_org_role(org: str, team_slug: str, role_id: int) -> Any`

Assign an organization role to a team.

`PUT /orgs/{org}/organization-roles/teams/{team_slug}/{role_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_revoke_org_role_team(org: str, team_slug: str, role_id: int) -> Any`

Remove an organization role from a team.

`DELETE /orgs/{org}/organization-roles/teams/{team_slug}/{role_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_revoke_all_org_roles_user(org: str, username: str) -> Any`

Remove all organization roles for a user.

`DELETE /orgs/{org}/organization-roles/users/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_assign_user_to_org_role(org: str, username: str, role_id: int) -> Any`

Assign an organization role to a user.

`PUT /orgs/{org}/organization-roles/users/{username}/{role_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_revoke_org_role_user(org: str, username: str, role_id: int) -> Any`

Remove an organization role from a user.

`DELETE /orgs/{org}/organization-roles/users/{username}/{role_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_get_org_role(org: str, role_id: int) -> Any`

Get an organization role.

`GET /orgs/{org}/organization-roles/{role_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_org_role_teams(org: str, role_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List teams that are assigned to an organization role.

`GET /orgs/{org}/organization-roles/{role_id}/teams`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_org_role_users(org: str, role_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List users that are assigned to an organization role.

`GET /orgs/{org}/organization-roles/{role_id}/users`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_outside_collaborators(org: str, filter: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List outside collaborators for an organization.

`GET /orgs/{org}/outside_collaborators`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_convert_member_to_outside_collaborator(org: str, username: str, body: dict[str, typing.Any] | None = None) -> Any`

Convert an organization member to outside collaborator.

`PUT /orgs/{org}/outside_collaborators/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_remove_outside_collaborator(org: str, username: str) -> Any`

Remove outside collaborator from an organization.

`DELETE /orgs/{org}/outside_collaborators/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_list_pat_grant_requests(org: str, per_page: int | None = None, page: int | None = None, sort: str | None = None, direction: str | None = None, owner: list[str] | None = None, repository: str | None = None, permission: str | None = None, last_used_before: str | None = None, last_used_after: str | None = None, token_id: list[str] | None = None) -> Any`

List requests to access organization resources with fine-grained personal access tokens.

`GET /orgs/{org}/personal-access-token-requests`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_review_pat_grant_requests_in_bulk(org: str, body: dict[str, typing.Any]) -> Any`

Review requests to access organization resources with fine-grained personal access tokens.

`POST /orgs/{org}/personal-access-token-requests`

- Flags: neither
- A step that uses it is safe: no

### `orgs_review_pat_grant_request(org: str, pat_request_id: int, body: dict[str, typing.Any]) -> Any`

Review a request to access organization resources with a fine-grained personal access token.

`POST /orgs/{org}/personal-access-token-requests/{pat_request_id}`

- Flags: neither
- A step that uses it is safe: no

### `orgs_list_pat_grant_request_repositories(org: str, pat_request_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List repositories requested to be accessed by a fine-grained personal access token.

`GET /orgs/{org}/personal-access-token-requests/{pat_request_id}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_pat_grants(org: str, per_page: int | None = None, page: int | None = None, sort: str | None = None, direction: str | None = None, owner: list[str] | None = None, repository: str | None = None, permission: str | None = None, last_used_before: str | None = None, last_used_after: str | None = None, token_id: list[str] | None = None) -> Any`

List fine-grained personal access tokens with access to organization resources.

`GET /orgs/{org}/personal-access-tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_update_pat_accesses(org: str, body: dict[str, typing.Any]) -> Any`

Update the access to organization resources via fine-grained personal access tokens.

`POST /orgs/{org}/personal-access-tokens`

- Flags: neither
- A step that uses it is safe: no

### `orgs_update_pat_access(org: str, pat_id: int, body: dict[str, typing.Any]) -> Any`

Update the access a fine-grained personal access token has to organization resources.

`POST /orgs/{org}/personal-access-tokens/{pat_id}`

- Flags: neither
- A step that uses it is safe: no

### `orgs_list_pat_grant_repositories(org: str, pat_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List repositories a fine-grained personal access token has access to.

`GET /orgs/{org}/personal-access-tokens/{pat_id}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_external_properties_for_repos_get_organization_app_installations(org: str) -> Any`

Get registered app installations for external custom properties.

`GET /orgs/{org}/properties/installations`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_external_properties_for_repos_register_organization_app_installation(org: str, body: dict[str, typing.Any]) -> Any`

Register an app installation for external custom properties.

`POST /orgs/{org}/properties/installations`

- Flags: neither
- A step that uses it is safe: no

### `orgs_external_properties_for_repos_get_organization_definitions(org: str) -> Any`

Get all external custom properties for a GitHub App installation in an organization.

`GET /orgs/{org}/properties/installations/schema`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_external_properties_for_repos_create_or_update_organization_values(org: str, body: dict[str, typing.Any]) -> Any`

Create or update external custom property values for organization repositories.

`PATCH /orgs/{org}/properties/installations/values`

- Flags: neither
- A step that uses it is safe: no

### `orgs_external_properties_for_repos_create_or_update_values_for_organization_property(org: str, property_name: str, body: dict[str, typing.Any]) -> Any`

Create or update external custom property values for a property across organization repositories.

`PATCH /orgs/{org}/properties/installations/values/{property_name}`

- Flags: neither
- A step that uses it is safe: no

### `orgs_external_properties_for_repos_delete_organization_values(org: str, property_name: str) -> Any`

Remove all external custom property values for a property across all organization repositories.

`DELETE /orgs/{org}/properties/installations/values/{property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_custom_properties_for_repos_get_organization_definitions(org: str) -> Any`

Get all custom properties for an organization.

`GET /orgs/{org}/properties/schema`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_custom_properties_for_repos_create_or_update_organization_definitions(org: str, body: dict[str, typing.Any]) -> Any`

Create or update custom properties for an organization.

`PATCH /orgs/{org}/properties/schema`

- Flags: neither
- A step that uses it is safe: no

### `orgs_custom_properties_for_repos_get_organization_definition(org: str, custom_property_name: str) -> Any`

Get a custom property for an organization.

`GET /orgs/{org}/properties/schema/{custom_property_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_custom_properties_for_repos_create_or_update_organization_definition(org: str, custom_property_name: str, body: dict[str, typing.Any]) -> Any`

Create or update a custom property for an organization.

`PUT /orgs/{org}/properties/schema/{custom_property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_custom_properties_for_repos_delete_organization_definition(org: str, custom_property_name: str) -> Any`

Remove a custom property for an organization.

`DELETE /orgs/{org}/properties/schema/{custom_property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_custom_properties_for_repos_get_organization_values(org: str, per_page: int | None = None, page: int | None = None, repository_query: str | None = None) -> Any`

List custom property values for organization repositories.

`GET /orgs/{org}/properties/values`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_custom_properties_for_repos_create_or_update_organization_values(org: str, body: dict[str, typing.Any]) -> Any`

Create or update custom property values for organization repositories.

`PATCH /orgs/{org}/properties/values`

- Flags: neither
- A step that uses it is safe: no

### `orgs_list_public_members(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List public organization members.

`GET /orgs/{org}/public_members`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_check_public_membership_for_user(org: str, username: str) -> Any`

Check public organization membership for a user.

`GET /orgs/{org}/public_members/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_set_public_membership_for_authenticated_user(org: str, username: str) -> Any`

Set public organization membership for the authenticated user.

`PUT /orgs/{org}/public_members/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_remove_public_membership_for_authenticated_user(org: str, username: str) -> Any`

Remove public organization membership for the authenticated user.

`DELETE /orgs/{org}/public_members/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_get_org_ruleset_history(org: str, ruleset_id: int, per_page: int | None = None, page: int | None = None) -> Any`

Get organization ruleset history.

`GET /orgs/{org}/rulesets/{ruleset_id}/history`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_get_org_ruleset_version(org: str, ruleset_id: int, version_id: int) -> Any`

Get organization ruleset version.

`GET /orgs/{org}/rulesets/{ruleset_id}/history/{version_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_security_manager_teams(org: str) -> Any`

List security manager teams. Deprecated.

`GET /orgs/{org}/security-managers`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_add_security_manager_team(org: str, team_slug: str) -> Any`

Add a security manager team. Deprecated.

`PUT /orgs/{org}/security-managers/teams/{team_slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_remove_security_manager_team(org: str, team_slug: str) -> Any`

Remove a security manager team. Deprecated.

`DELETE /orgs/{org}/security-managers/teams/{team_slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_get_immutable_releases_settings(org: str) -> Any`

Get immutable releases settings for an organization.

`GET /orgs/{org}/settings/immutable-releases`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_set_immutable_releases_settings(org: str, body: dict[str, typing.Any]) -> Any`

Set immutable releases settings for an organization.

`PUT /orgs/{org}/settings/immutable-releases`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_get_immutable_releases_settings_repositories(org: str, page: int | None = None, per_page: int | None = None) -> Any`

List selected repositories for immutable releases enforcement.

`GET /orgs/{org}/settings/immutable-releases/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_set_immutable_releases_settings_repositories(org: str, body: dict[str, typing.Any]) -> Any`

Set selected repositories for immutable releases enforcement.

`PUT /orgs/{org}/settings/immutable-releases/repositories`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_enable_selected_repository_immutable_releases_organization(org: str, repository_id: int) -> Any`

Enable a selected repository for immutable releases in an organization.

`PUT /orgs/{org}/settings/immutable-releases/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_disable_selected_repository_immutable_releases_organization(org: str, repository_id: int) -> Any`

Disable a selected repository for immutable releases in an organization.

`DELETE /orgs/{org}/settings/immutable-releases/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `orgs_enable_or_disable_security_product_on_all_org_repos(org: str, security_product: str, enablement: str, body: dict[str, typing.Any] | None = None) -> Any`

Enable or disable a security feature for an organization. Deprecated.

`POST /orgs/{org}/{security_product}/{enablement}`

- Flags: neither
- A step that uses it is safe: no

### `orgs_list_memberships_for_authenticated_user(state: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List organization memberships for the authenticated user.

`GET /user/memberships/orgs`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_get_membership_for_authenticated_user(org: str) -> Any`

Get an organization membership for the authenticated user.

`GET /user/memberships/orgs/{org}`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_update_membership_for_authenticated_user(org: str, body: dict[str, typing.Any]) -> Any`

Update an organization membership for the authenticated user.

`PATCH /user/memberships/orgs/{org}`

- Flags: neither
- A step that uses it is safe: no

### `orgs_list_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List organizations for the authenticated user.

`GET /user/orgs`

- Flags: read-only
- A step that uses it is safe: yes

### `orgs_list_for_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List organizations for a user.

`GET /users/{username}/orgs`

- Flags: read-only
- A step that uses it is safe: yes
