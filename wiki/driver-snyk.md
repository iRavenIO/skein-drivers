# Driver `snyk`

Snyk API.

Package `skein-drivers-snyk` · interface 1

## About

310 operations, by tag, and a raw call for each method:

- Custom Base Images: get_custom_base_images, create_custom_base_image,
  delete_custom_base_image, get_custom_base_image, update_custom_base_image
- Groups: list_groups, list_group_memberships, create_group_membership,
  delete_group_membership, update_group_user_membership,
  list_group_user_org_memberships, list_group_sso_connections,
  list_group_sso_connection_users, delete_user
- Group: get_group
- Apps: get_app_installs_for_group, create_group_app_install,
  delete_group_app_install_by_id, update_group_app_install_secret, get_app_bots,
  delete_app_bot, get_apps, create_app, get_org_apps, create_org_app, delete_app_by_id,
  get_app_by_id, update_app_creation_by_id, manage_app_creation_secret,
  get_app_installs_for_org, create_org_app_install, delete_app_org_install_by_id,
  update_org_app_install_secret, delete_app, get_app, update_app, manage_secrets,
  get_user_installed_apps, get_app_installs_for_user, delete_user_app_install_by_id,
  revoke_user_installed_app, get_user_app_sessions, revoke_user_app_session,
  get_app_installs_for_tenant, create_tenant_app_install,
  delete_tenant_app_install_by_id, update_tenant_app_install_secret
- Asset: delete_aliases_in_group, list_repository_aliases_in_group,
  create_alias_in_group, list_assets, get_asset, update_asset, list_related_assets,
  list_asset_projects, delete_aliases_in_org, list_repository_aliases_in_org,
  create_alias_in_org
- Audit Logs: list_group_audit_logs, list_org_audit_logs
- Export: create_group_export, get_group_export, get_group_export_job_status,
  create_export, get_export, get_export_job_status
- Inventory Assets: list_assets_group, update_assets_bulk_group,
  get_filter_fields_group, get_filter_values_group, get_group_fields_group,
  get_group_values_group, get_asset_id_by_key_group, get_asset_by_key_group,
  create_asset_search_group, get_asset_search_results_group, get_asset_group,
  update_asset_group, list_asset_projects_group, list_asset_targets_group,
  list_assets_org, update_assets_bulk_org, get_filter_fields_org, get_filter_values_org,
  get_group_fields_org, get_group_values_org, get_asset_id_by_key_org,
  get_asset_by_key_org, create_asset_search_org, get_asset_search_results_org,
  get_asset_org, update_asset_org, list_asset_projects_org, list_asset_targets_org,
  list_assets_tenant, update_assets_bulk_tenant, get_filter_fields_tenant,
  get_filter_values_tenant, get_group_fields_tenant, get_group_values_tenant,
  get_asset_id_by_key_tenant, get_asset_by_key_tenant, create_asset_search_tenant,
  get_asset_search_results_tenant, get_asset_tenant, update_asset_tenant,
  list_asset_projects_tenant, list_asset_targets_tenant
- Issues: list_group_issues, get_group_issue_by_issue_id, list_org_issues,
  get_org_issue_by_issue_id, list_issues_for_many_purls, get_issues_per_purl
- Orgs: list_orgs_in_group, list_orgs, get_org, update_org, list_org_memberships,
  create_org_membership, delete_org_membership, update_org_membership
- Policies: list_group_policies, create_group_policy, delete_group_policy,
  update_group_policy, get_org_policies, create_org_policy, delete_org_policy,
  get_org_policy, update_org_policy, get_org_policy_events
- Assignments: delete_assignments, list_assignments, create_assignments
- SastRuleExtensions: list_sast_rule_extensions_by_group, create_sast_rule_extension,
  create_sast_impact_test, get_sast_impact_test_status, get_sast_impact_test_result,
  delete_sast_rule_extension, get_sast_rule_extension, update_sast_rule_extension
- SecretsRuleExtensions: list_secrets_rule_extensions, create_secrets_rule_extension,
  delete_secrets_rule_extension, get_secrets_rule_extension,
  update_secrets_rule_extension
- ServiceAccounts: get_many_group_service_account, create_group_service_account,
  delete_one_group_service_account, get_one_group_service_account,
  update_group_service_account, update_service_account_secret,
  get_many_org_service_accounts, create_org_service_account, delete_service_account,
  get_one_org_service_account, update_org_service_account,
  update_org_service_account_secret
- IacSettings: get_iac_settings_for_group, update_iac_settings_for_group,
  get_iac_settings_for_org, update_iac_settings_for_org
- OpensourceSettings: delete_opensource_broker_setting_for_group,
  get_opensource_broker_setting_for_group, enable_opensource_broker_for_group,
  delete_opensource_broker_setting_for_org, get_opensource_broker_setting,
  enable_opensource_broker_for_org, get_opensource_broker_ecosystem_settings_for_org,
  update_opensource_broker_ecosystem_settings_for_org,
  get_opensource_private_registry_ecosystem_settings_for_org,
  update_opensource_private_registry_ecosystem_settings_for_org
- Pull Request Templates: delete_pull_request_template, get_pull_request_template,
  create_or_update_pull_request_template
- Users: update_user, get_user, get_self
- Catalog Resource: list_learn_catalog
- OpenAPI: list_api_versions, get_api_version
- AiBom: get_ai_bom_job, create_ai_bom, create_and_upload_ai_bom, get_ai_bom
- BrokerConnections: list_broker_connections_for_org,
  get_broker_connection_integrations, create_broker_connection_integration,
  delete_broker_connection_integration, delete_broker_connections,
  list_broker_connections, create_broker_connection, delete_broker_connection,
  get_broker_connection, update_broker_connection, list_broker_orgs_for_bulk_migration,
  create_broker_orgs_for_bulk_migration
- Cloud: list_environments, create_environment, delete_environment, update_environment,
  get_permissions, list_resources, list_scan, create_scan, get_scan
- Collection: get_collections, create_collection, delete_collection, get_collection,
  update_collection, delete_projects_collection, get_projects_of_collection,
  update_collection_with_projects
- ContainerImage: list_container_image, get_container_image, list_image_target_refs
- ContainerRegistryImportPolicy: delete_container_registry_import_policy,
  get_container_registry_import_policy, update_container_registry_import_policy,
  create_container_registry_import_policy,
  create_container_registry_import_policy_dry_run, get_dry_run_job
- Findings: get_findings_document_job, get_document, create_test_findings_doc,
  list_component_findings, list_findings
- Package: get_package
- Package Version: get_package_version
- Invites: list_org_invitation, create_org_invitation, delete_org_invitation
- Learn assignment: delete_org_assignments, list_org_assignments,
  update_org_assignments, create_org_assignments, delete_org_assignments_bulk
- Learn progress: get_catalog_progress, get_users_progress
- Projects: list_org_projects, delete_org_projects, delete_org_project, get_org_project,
  update_org_project
- SBOM: get_sbom, create_sbom_test_run, get_sbom_test_status, get_sbom_test_result
- LanguagesSettings: get_org_languages_settings, update_org_languages_settings
- OpenSourceSettings: get_open_source_settings_for_org
- SastSettings: get_sast_settings, update_org_sast_settings
- SecretsSettings: get_secrets_settings, update_org_secrets_settings
- SlackSettings: delete_slack_default_notification_settings,
  get_slack_default_notification_settings, create_slack_default_notification_settings,
  get_slack_project_notification_settings_collection,
  delete_slack_project_notification_settings,
  update_slack_project_notification_settings, create_slack_project_notification_settings
- Slack: list_channels, get_channel_name_by_id
- Targets: get_orgs_targets, delete_orgs_target, get_orgs_target
- Tests: get_job, create_test, get_test
- Upload Revision: create_upload_revision, update_upload_revision,
  create_upload_revision_files
- AccessRequests: get_access_requests
- PersonalAccessToken: list_personal_access_token, delete_personal_access_token
- Tenants: list_tenants, get_tenant, update_tenant, get_tenant_memberships,
  delete_tenant_membership, update_tenant_membership
- BrokerDeployments: list_broker_deployments_for_tenant, list_broker_deployments,
  create_broker_deployment, delete_broker_deployment, update_broker_deployment
- BrokerContexts: list_connection_contexts, delete_broker_context,
  get_connection_context, update_broker_context, update_broker_context_integration,
  delete_broker_context_integration, list_deployment_contexts, create_broker_context
- DeploymentCredentials: list_deployment_credentials, create_deployment_credential,
  delete_deployment_credential, get_deployment_credential, update_deployment_credential
- Model: list_models, get_model
- TenantRole: list_tenant_roles, create_tenant_role, delete_tenant_role,
  get_tenant_role, update_tenant_role

## Capabilities

### `get_custom_base_images(starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, project_id: str | None = None, org_id: str | None = None, group_id: str | None = None, repository: str | None = None, tag: str | None = None, include_in_recommendations: bool | None = None, sort_by: str | None = None, sort_direction: str | None = None) -> Any`

Get a custom base image collection.

`GET /custom_base_images`

- Flags: read-only
- A step that uses it is safe: yes

### `create_custom_base_image(body: dict[str, typing.Any] | None = None) -> Any`

Create a Custom Base Image from an existing container project.

`POST /custom_base_images`

- Flags: neither
- A step that uses it is safe: no

### `delete_custom_base_image(custombaseimage_id: str) -> Any`

Delete a custom base image.

`DELETE /custom_base_images/{custombaseimage_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_custom_base_image(custombaseimage_id: str) -> Any`

Get a custom base image.

`GET /custom_base_images/{custombaseimage_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_custom_base_image(custombaseimage_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a custom base image.

`PATCH /custom_base_images/{custombaseimage_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_groups(starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get all groups (Early Access).

`GET /groups`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group(group_id: str) -> Any`

Get Group (Early Access).

`GET /groups/{group_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_app_installs_for_group(group_id: str, expand: list[str] | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of Snyk Apps installed for a Group.

`GET /groups/{group_id}/apps/installs`

- Flags: read-only
- A step that uses it is safe: yes

### `create_group_app_install(group_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Install a Snyk App for a Group.

`POST /groups/{group_id}/apps/installs`

- Flags: neither
- A step that uses it is safe: no

### `delete_group_app_install_by_id(group_id: str, install_id: str) -> Any`

Revoke app authorization for a Snyk group with install ID.

`DELETE /groups/{group_id}/apps/installs/{install_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_group_app_install_secret(group_id: str, install_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Manage client secret for non-interactive Snyk App installations.

`POST /groups/{group_id}/apps/installs/{install_id}/secrets`

- Flags: neither
- A step that uses it is safe: no

### `delete_aliases_in_group(group_id: str, body: dict[str, typing.Any]) -> Any`

Bulk remove aliases from repository assets in group (Early Access).

`DELETE /groups/{group_id}/assets/repository/aliases`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_repository_aliases_in_group(group_id: str, url: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

List repository aliases in group (Early Access).

`GET /groups/{group_id}/assets/repository/aliases`

- Flags: read-only
- A step that uses it is safe: yes

### `create_alias_in_group(group_id: str, body: dict[str, typing.Any]) -> Any`

Add alias for a repository asset in group (Early Access).

`POST /groups/{group_id}/assets/repository/aliases`

- Flags: neither
- A step that uses it is safe: no

### `list_assets(group_id: str, body: dict[str, typing.Any] | None = None) -> Any`

List Assets with filters (Early Access).

`POST /groups/{group_id}/assets/search`

- Flags: neither
- A step that uses it is safe: no

### `get_asset(group_id: str, asset_id: str) -> Any`

Get an Asset by its ID (Early Access).

`GET /groups/{group_id}/assets/{asset_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_asset(group_id: str, asset_id: str, body: dict[str, typing.Any]) -> Any`

Update asset attributes (Early Access).

`PATCH /groups/{group_id}/assets/{asset_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_related_assets(group_id: str, asset_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: float | None = None, type: str | None = None) -> Any`

List related assets with pagination (Early Access).

`GET /groups/{group_id}/assets/{asset_id}/relationships/assets`

- Flags: read-only
- A step that uses it is safe: yes

### `list_asset_projects(group_id: str, asset_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: float | None = None) -> Any`

List asset projects with pagination (Early Access).

`GET /groups/{group_id}/assets/{asset_id}/relationships/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `list_group_audit_logs(group_id: str, cursor: str | None = None, from_: str | None = None, to: str | None = None, size: int | None = None, sort_order: str | None = None, user_id: str | None = None, project_id: str | None = None, events: list[str] | None = None, exclude_events: list[str] | None = None) -> Any`

Search Group audit logs.

`GET /groups/{group_id}/audit_logs/search`

- Flags: read-only
- A step that uses it is safe: yes

### `create_group_export(group_id: str, include_deleted: str | None = None, include_deactivated: str | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Start an export.

`POST /groups/{group_id}/export`

- Flags: neither
- A step that uses it is safe: no

### `get_group_export(group_id: str, export_id: str) -> Any`

Get export results.

`GET /groups/{group_id}/export/{export_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_assets_group(group_id: str, filter: str | None = None, sort: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, fields: dict[str, typing.Any] | None = None, meta_count: str | None = None) -> Any`

List or search all assets (synchronous) - Group scope (Early Access).

`GET /groups/{group_id}/inventory/assets`

- Flags: read-only
- A step that uses it is safe: yes

### `update_assets_bulk_group(group_id: str, body: dict[str, typing.Any]) -> Any`

Bulk update asset attributes - Group scope (Early Access).

`PATCH /groups/{group_id}/inventory/assets`

- Flags: neither
- A step that uses it is safe: no

### `get_filter_fields_group(group_id: str, asset_types: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

Get available filter fields - Group scope (Early Access).

`GET /groups/{group_id}/inventory/assets/filters`

- Flags: read-only
- A step that uses it is safe: yes

### `get_filter_values_group(group_id: str, filter_id: str, q: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, keys_only: bool | None = None, key: str | None = None) -> Any`

Get filter value suggestions (autocomplete) - Group scope (Early Access).

`GET /groups/{group_id}/inventory/assets/filters/{filter_id}/values`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_fields_group(group_id: str, asset_types: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

Get available group fields - Group scope (Early Access).

`GET /groups/{group_id}/inventory/assets/groups`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_values_group(group_id: str, group_field_id: str, asset_types: str | None = None, filter: str | None = None, sort: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, meta_fields: list[str] | None = None, aggregate: dict[str, typing.Any] | None = None) -> Any`

Get group value aggregation - Group scope (Early Access).

`GET /groups/{group_id}/inventory/assets/groups/{group_field_id}/values`

- Flags: read-only
- A step that uses it is safe: yes

### `get_asset_id_by_key_group(group_id: str, type: str, key: str, subtype: str | None = None) -> Any`

Get an asset id by natural key or alias - Group scope (Early Access).

`GET /groups/{group_id}/inventory/assets/id`

- Flags: read-only
- A step that uses it is safe: yes

### `get_asset_by_key_group(group_id: str, type: str, key: str, subtype: str | None = None, fields: dict[str, typing.Any] | None = None) -> Any`

Look up an asset by natural key or alias - Group scope (Early Access).

`GET /groups/{group_id}/inventory/assets/lookup`

- Flags: read-only
- A step that uses it is safe: yes

### `create_asset_search_group(group_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create an asset search (asynchronous) - Group scope (Early Access).

`POST /groups/{group_id}/inventory/assets/searches`

- Flags: neither
- A step that uses it is safe: no

### `get_asset_search_results_group(group_id: str, search_id: str, sort: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, fields: dict[str, typing.Any] | None = None) -> Any`

Retrieve asset search results (asynchronous) - Group scope (Early Access).

`GET /groups/{group_id}/inventory/assets/searches/{search_id}/results`

- Flags: read-only
- A step that uses it is safe: yes

### `get_asset_group(group_id: str, asset_id: str, fields: dict[str, typing.Any] | None = None) -> Any`

Get a single asset by ID - Group scope (Early Access).

`GET /groups/{group_id}/inventory/assets/{asset_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_asset_group(group_id: str, asset_id: str, body: dict[str, typing.Any]) -> Any`

Update asset attributes - Group scope (Early Access).

`PATCH /groups/{group_id}/inventory/assets/{asset_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_asset_projects_group(group_id: str, asset_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, canonical: str | None = None, target_id: str | None = None, sort: str | None = None) -> Any`

List projects for an asset (group scope) (Early Access).

`GET /groups/{group_id}/inventory/assets/{asset_id}/relationships/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `list_asset_targets_group(group_id: str, asset_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List targets for an asset (group scope) (Early Access).

`GET /groups/{group_id}/inventory/assets/{asset_id}/relationships/targets`

- Flags: read-only
- A step that uses it is safe: yes

### `list_group_issues(group_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, scan_item_id: str | None = None, scan_item_type: str | None = None, type: str | None = None, updated_before: str | None = None, updated_after: str | None = None, created_before: str | None = None, created_after: str | None = None, source_types: list[str] | None = None, project_status: str | None = None, effective_severity_level: list[str] | None = None, status: list[str] | None = None, ignored: bool | None = None, include_code_flows: bool | None = None) -> Any`

Get issues by group ID.

`GET /groups/{group_id}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_issue_by_issue_id(group_id: str, issue_id: str, include_code_flows: bool | None = None) -> Any`

Get an issue.

`GET /groups/{group_id}/issues/{issue_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_export_job_status(group_id: str, export_id: str) -> Any`

Get export status.

`GET /groups/{group_id}/jobs/export/{export_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_group_memberships(group_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, sort_by: str | None = None, sort_order: str | None = None, email: str | None = None, user_id: str | None = None, username: str | None = None, role_name: str | None = None, include_group_membership_count: bool | None = None) -> Any`

Get all memberships of the group.

`GET /groups/{group_id}/memberships`

- Flags: read-only
- A step that uses it is safe: yes

### `create_group_membership(group_id: str, body: dict[str, typing.Any]) -> Any`

Create a group membership for a user with role.

`POST /groups/{group_id}/memberships`

- Flags: neither
- A step that uses it is safe: no

### `delete_group_membership(group_id: str, membership_id: str, cascade: bool | None = None) -> Any`

Delete a membership from a group.

`DELETE /groups/{group_id}/memberships/{membership_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_group_user_membership(group_id: str, membership_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a role from a group membership.

`PATCH /groups/{group_id}/memberships/{membership_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_group_user_org_memberships(group_id: str, user_id: str, org_name: str | None = None, role_name: str | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get list of org memberships of a group user.

`GET /groups/{group_id}/org_memberships`

- Flags: read-only
- A step that uses it is safe: yes

### `list_orgs_in_group(group_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, name: str | None = None, slug: str | None = None, expand: str | None = None) -> Any`

List all organizations in group.

`GET /groups/{group_id}/orgs`

- Flags: read-only
- A step that uses it is safe: yes

### `list_group_policies(group_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get group level policies (Early Access).

`GET /groups/{group_id}/policies`

- Flags: read-only
- A step that uses it is safe: yes

### `create_group_policy(group_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a new group level policy (Early Access).

`POST /groups/{group_id}/policies`

- Flags: neither
- A step that uses it is safe: no

### `delete_group_policy(group_id: str, policy_id: str) -> Any`

Delete an group-level policy (Early Access).

`DELETE /groups/{group_id}/policies/{policy_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_group_policy(group_id: str, policy_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a group-level policy (Early Access).

`PATCH /groups/{group_id}/policies/{policy_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_assignments(group_id: str, id: list[str] | None = None, rule_extension_id: str | None = None) -> Any`

Delete assignments for Rule Extensions.

`DELETE /groups/{group_id}/rule_extensions/assignments`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_assignments(group_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, rule_extension_id: list[str] | None = None, org_id: str | None = None, group_id_query: str | None = None) -> Any`

List all assignments for a group.

`GET /groups/{group_id}/rule_extensions/assignments`

- Flags: read-only
- A step that uses it is safe: yes

### `create_assignments(group_id: str, body: dict[str, typing.Any]) -> Any`

Create bulk assignments for Rule Extensions.

`POST /groups/{group_id}/rule_extensions/assignments`

- Flags: neither
- A step that uses it is safe: no

### `list_sast_rule_extensions_by_group(group_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of all the SAST Rule Extensions for the requested Group.

`GET /groups/{group_id}/sast/rule_extensions`

- Flags: read-only
- A step that uses it is safe: yes

### `create_sast_rule_extension(group_id: str, body: dict[str, typing.Any]) -> Any`

Create a SAST Rule Extension.

`POST /groups/{group_id}/sast/rule_extensions`

- Flags: neither
- A step that uses it is safe: no

### `create_sast_impact_test(group_id: str, body: dict[str, typing.Any]) -> Any`

Trigger a SAST Rule Extension impact test.

`POST /groups/{group_id}/sast/rule_extensions/tests`

- Flags: neither
- A step that uses it is safe: no

### `get_sast_impact_test_status(group_id: str, test_id: str) -> Any`

Retrieve the SAST Rule Extension impact test status.

`GET /groups/{group_id}/sast/rule_extensions/tests/{test_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_sast_impact_test_result(group_id: str, test_id: str) -> Any`

Retrieve the impact test result for a SAST Rule Extension.

`GET /groups/{group_id}/sast/rule_extensions/tests/{test_id}/results`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_sast_rule_extension(group_id: str, rule_extension_id: str) -> Any`

Delete a SAST Rule Extension by SAST Rule Extension ID.

`DELETE /groups/{group_id}/sast/rule_extensions/{rule_extension_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_sast_rule_extension(group_id: str, rule_extension_id: str) -> Any`

Get a SAST Rule Extension by SAST Rule Extension ID.

`GET /groups/{group_id}/sast/rule_extensions/{rule_extension_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_sast_rule_extension(group_id: str, rule_extension_id: str, body: dict[str, typing.Any]) -> Any`

Update a SAST Rule Extension by SAST Rule Extension ID.

`PATCH /groups/{group_id}/sast/rule_extensions/{rule_extension_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_secrets_rule_extensions(group_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of all Secrets Rule Extensions for the requested Group.

`GET /groups/{group_id}/secrets/rule_extensions`

- Flags: read-only
- A step that uses it is safe: yes

### `create_secrets_rule_extension(group_id: str, body: dict[str, typing.Any]) -> Any`

Create a Secrets Rule Extension.

`POST /groups/{group_id}/secrets/rule_extensions`

- Flags: neither
- A step that uses it is safe: no

### `delete_secrets_rule_extension(group_id: str, rule_extension_id: str) -> Any`

Delete a Secrets Rule Extension by Rule Extension ID.

`DELETE /groups/{group_id}/secrets/rule_extensions/{rule_extension_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_secrets_rule_extension(group_id: str, rule_extension_id: str) -> Any`

Get a Secrets Rule Extension by Rule Extension ID.

`GET /groups/{group_id}/secrets/rule_extensions/{rule_extension_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_secrets_rule_extension(group_id: str, rule_extension_id: str, body: dict[str, typing.Any]) -> Any`

Update a Secrets Rule Extension by Rule Extension ID.

`PATCH /groups/{group_id}/secrets/rule_extensions/{rule_extension_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_many_group_service_account(group_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of group service accounts.

`GET /groups/{group_id}/service_accounts`

- Flags: read-only
- A step that uses it is safe: yes

### `create_group_service_account(group_id: str, body: dict[str, typing.Any]) -> Any`

Create a service account for a group.

`POST /groups/{group_id}/service_accounts`

- Flags: neither
- A step that uses it is safe: no

### `delete_one_group_service_account(group_id: str, serviceaccount_id: str) -> Any`

Delete a group service account.

`DELETE /groups/{group_id}/service_accounts/{serviceaccount_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_one_group_service_account(group_id: str, serviceaccount_id: str) -> Any`

Get a group service account.

`GET /groups/{group_id}/service_accounts/{serviceaccount_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_group_service_account(group_id: str, serviceaccount_id: str, body: dict[str, typing.Any]) -> Any`

Update a group service account.

`PATCH /groups/{group_id}/service_accounts/{serviceaccount_id}`

- Flags: neither
- A step that uses it is safe: no

### `update_service_account_secret(group_id: str, serviceaccount_id: str, body: dict[str, typing.Any]) -> Any`

Manage a group service account's client secret.

`POST /groups/{group_id}/service_accounts/{serviceaccount_id}/secrets`

- Flags: neither
- A step that uses it is safe: no

### `get_iac_settings_for_group(group_id: str) -> Any`

Get the Infrastructure as Code Settings for a group.

`GET /groups/{group_id}/settings/iac`

- Flags: read-only
- A step that uses it is safe: yes

### `update_iac_settings_for_group(group_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update the Infrastructure as Code Settings for a group.

`PATCH /groups/{group_id}/settings/iac`

- Flags: neither
- A step that uses it is safe: no

### `delete_opensource_broker_setting_for_group(group_id: str) -> Any`

Delete opensource broker setting for group.

`DELETE /groups/{group_id}/settings/opensource/broker`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_opensource_broker_setting_for_group(group_id: str) -> Any`

Get opensource broker setting for group.

`GET /groups/{group_id}/settings/opensource/broker`

- Flags: read-only
- A step that uses it is safe: yes

### `enable_opensource_broker_for_group(group_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Enable opensource broker for group.

`POST /groups/{group_id}/settings/opensource/broker`

- Flags: neither
- A step that uses it is safe: no

### `delete_pull_request_template(group_id: str) -> Any`

Delete pull request template for group.

`DELETE /groups/{group_id}/settings/pull_request_template`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_pull_request_template(group_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get pull request template for group.

`GET /groups/{group_id}/settings/pull_request_template`

- Flags: read-only
- A step that uses it is safe: yes

### `create_or_update_pull_request_template(group_id: str, body: dict[str, typing.Any]) -> Any`

Create or update pull request template for group.

`POST /groups/{group_id}/settings/pull_request_template`

- Flags: neither
- A step that uses it is safe: no

### `list_group_sso_connections(group_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get all SSO connections for a group (Early Access).

`GET /groups/{group_id}/sso_connections`

- Flags: read-only
- A step that uses it is safe: yes

### `list_group_sso_connection_users(group_id: str, sso_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get all users using a given SSO connection (Early Access).

`GET /groups/{group_id}/sso_connections/{sso_id}/users`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_user(group_id: str, sso_id: str, user_id: str) -> Any`

Delete a user from a Group SSO connection (Early Access).

`DELETE /groups/{group_id}/sso_connections/{sso_id}/users/{user_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_user(group_id: str, id: str, body: dict[str, typing.Any]) -> Any`

Update a user's role in a group (Early Access).

`PATCH /groups/{group_id}/users/{id}`

- Flags: neither
- A step that uses it is safe: no

### `list_learn_catalog(content_source: str | None = None, source: str | None = None, cwes: list[str] | None = None, cves: list[str] | None = None, rules: list[str] | None = None, ecosystem: str | None = None, best_match: bool | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

List and filter Snyk Learn catalog resources (Early Access). Deprecated.

`GET /learn/catalog`

- Flags: read-only
- A step that uses it is safe: yes

### `list_api_versions() -> Any`

List api versions.

`GET /openapi`

- Flags: read-only
- A step that uses it is safe: yes

### `get_api_version(version: str) -> Any`

Get api version.

`GET /openapi/{version}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_orgs(starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, group_id: str | None = None, is_personal: bool | None = None, slug: str | None = None, name: str | None = None, expand: list[str] | None = None) -> Any`

List accessible organizations.

`GET /orgs`

- Flags: read-only
- A step that uses it is safe: yes

### `get_org(org_id: str, expand: list[str] | None = None) -> Any`

Get organization.

`GET /orgs/{org_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_org(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update organization.

`PATCH /orgs/{org_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_bom_job(org_id: str, job_id: str) -> Any`

Get an AI-BOM job status (Early Access).

`GET /orgs/{org_id}/ai_bom_jobs/{job_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `create_ai_bom(org_id: str, enriched: bool | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Create a new AI-BOM (Early Access).

`POST /orgs/{org_id}/ai_boms`

- Flags: neither
- A step that uses it is safe: no

### `create_and_upload_ai_bom(org_id: str, enriched: bool | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Create and upload an AI-BOM (Early Access).

`POST /orgs/{org_id}/ai_boms/upload`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_bom(org_id: str, ai_bom_id: str) -> Any`

Get an AI-BOM. (Early Access).

`GET /orgs/{org_id}/ai_boms/{ai_bom_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_app_bots(org_id: str, expand: list[str] | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of app bots authorized to an organization. Deprecated.

`GET /orgs/{org_id}/app_bots`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_app_bot(org_id: str, bot_id: str) -> Any`

Revoke app bot authorization. Deprecated.

`DELETE /orgs/{org_id}/app_bots/{bot_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_apps(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of Snyk Apps created by an Organization. Deprecated.

`GET /orgs/{org_id}/apps`

- Flags: read-only
- A step that uses it is safe: yes

### `create_app(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a new app for an organization. Deprecated.

`POST /orgs/{org_id}/apps`

- Flags: neither
- A step that uses it is safe: no

### `get_org_apps(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of Snyk Apps created by an Organization.

`GET /orgs/{org_id}/apps/creations`

- Flags: read-only
- A step that uses it is safe: yes

### `create_org_app(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a new Snyk App for an organization.

`POST /orgs/{org_id}/apps/creations`

- Flags: neither
- A step that uses it is safe: no

### `delete_app_by_id(org_id: str, app_id: str) -> Any`

Delete a Snyk App by app ID.

`DELETE /orgs/{org_id}/apps/creations/{app_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_app_by_id(org_id: str, app_id: str) -> Any`

Get a Snyk App by app ID.

`GET /orgs/{org_id}/apps/creations/{app_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_app_creation_by_id(org_id: str, app_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update app creation attributes such as name, redirect URIs, and access token time to live using the App ID.

`PATCH /orgs/{org_id}/apps/creations/{app_id}`

- Flags: neither
- A step that uses it is safe: no

### `manage_app_creation_secret(org_id: str, app_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Manage client secret for a Snyk App.

`POST /orgs/{org_id}/apps/creations/{app_id}/secrets`

- Flags: neither
- A step that uses it is safe: no

### `get_app_installs_for_org(org_id: str, expand: list[str] | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of Snyk Apps installed for an Organization.

`GET /orgs/{org_id}/apps/installs`

- Flags: read-only
- A step that uses it is safe: yes

### `create_org_app_install(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Install a Snyk App for an Organization.

`POST /orgs/{org_id}/apps/installs`

- Flags: neither
- A step that uses it is safe: no

### `delete_app_org_install_by_id(org_id: str, install_id: str) -> Any`

Revoke app authorization for a Snyk organization with install ID.

`DELETE /orgs/{org_id}/apps/installs/{install_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_org_app_install_secret(org_id: str, install_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Manage client secret for non-interactive Snyk App installations.

`POST /orgs/{org_id}/apps/installs/{install_id}/secrets`

- Flags: neither
- A step that uses it is safe: no

### `delete_app(org_id: str, client_id: str) -> Any`

Delete an app. Deprecated.

`DELETE /orgs/{org_id}/apps/{client_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_app(org_id: str, client_id: str) -> Any`

Get an app by client id. Deprecated.

`GET /orgs/{org_id}/apps/{client_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_app(org_id: str, client_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update app attributes that are name, redirect URIs, and access token time to live. Deprecated.

`PATCH /orgs/{org_id}/apps/{client_id}`

- Flags: neither
- A step that uses it is safe: no

### `manage_secrets(org_id: str, client_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Manage client secrets for an app. Deprecated.

`POST /orgs/{org_id}/apps/{client_id}/secrets`

- Flags: neither
- A step that uses it is safe: no

### `delete_aliases_in_org(org_id: str, body: dict[str, typing.Any]) -> Any`

Bulk remove aliases from repository assets in org (Early Access).

`DELETE /orgs/{org_id}/assets/repository/aliases`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_repository_aliases_in_org(org_id: str, url: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

List repository aliases in org (Early Access).

`GET /orgs/{org_id}/assets/repository/aliases`

- Flags: read-only
- A step that uses it is safe: yes

### `create_alias_in_org(org_id: str, body: dict[str, typing.Any]) -> Any`

Add alias for a repository asset in org (Early Access).

`POST /orgs/{org_id}/assets/repository/aliases`

- Flags: neither
- A step that uses it is safe: no

### `list_org_audit_logs(org_id: str, cursor: str | None = None, from_: str | None = None, to: str | None = None, size: int | None = None, sort_order: str | None = None, user_id: str | None = None, project_id: str | None = None, events: list[str] | None = None, exclude_events: list[str] | None = None) -> Any`

Search Organization audit logs.

`GET /orgs/{org_id}/audit_logs/search`

- Flags: read-only
- A step that uses it is safe: yes

### `list_broker_connections_for_org(org_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

List Broker connections for a given organization.

`GET /orgs/{org_id}/brokers/connections`

- Flags: read-only
- A step that uses it is safe: yes

### `list_environments(org_id: str, created_after: str | None = None, created_before: str | None = None, updated_after: str | None = None, updated_before: str | None = None, name: str | None = None, kind: str | None = None, status: str | None = None, id: str | None = None, project_id: str | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List Environments (Early Access).

`GET /orgs/{org_id}/cloud/environments`

- Flags: read-only
- A step that uses it is safe: yes

### `create_environment(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create New Environment (Early Access).

`POST /orgs/{org_id}/cloud/environments`

- Flags: neither
- A step that uses it is safe: no

### `delete_environment(org_id: str, environment_id: str) -> Any`

Delete Environment (Early Access).

`DELETE /orgs/{org_id}/cloud/environments/{environment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_environment(org_id: str, environment_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update Environment (Early Access).

`PATCH /orgs/{org_id}/cloud/environments/{environment_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_permissions(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Generate Cloud Provider Permissions (Early Access).

`POST /orgs/{org_id}/cloud/permissions`

- Flags: neither
- A step that uses it is safe: no

### `list_resources(org_id: str, environment_id: str | None = None, resource_type: str | None = None, resource_id: str | None = None, native_id: str | None = None, id: str | None = None, platform: str | None = None, name: str | None = None, kind: str | None = None, location: str | None = None, removed: bool | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List Resources (Early Access).

`GET /orgs/{org_id}/cloud/resources`

- Flags: read-only
- A step that uses it is safe: yes

### `list_scan(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List Scans (Early Access).

`GET /orgs/{org_id}/cloud/scans`

- Flags: read-only
- A step that uses it is safe: yes

### `create_scan(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create Scan (Early Access).

`POST /orgs/{org_id}/cloud/scans`

- Flags: neither
- A step that uses it is safe: no

### `get_scan(org_id: str, scan_id: str) -> Any`

Get scan (Early Access).

`GET /orgs/{org_id}/cloud/scans/{scan_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_collections(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, sort: str | None = None, direction: str | None = None, name: str | None = None, is_generated: bool | None = None) -> Any`

Get collections.

`GET /orgs/{org_id}/collections`

- Flags: read-only
- A step that uses it is safe: yes

### `create_collection(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a collection.

`POST /orgs/{org_id}/collections`

- Flags: neither
- A step that uses it is safe: no

### `delete_collection(org_id: str, collection_id: str) -> Any`

Delete a collection.

`DELETE /orgs/{org_id}/collections/{collection_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_collection(org_id: str, collection_id: str) -> Any`

Get a collection.

`GET /orgs/{org_id}/collections/{collection_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_collection(org_id: str, collection_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Edit a collection.

`PATCH /orgs/{org_id}/collections/{collection_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_collection(org_id: str, collection_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Remove projects from a collection.

`DELETE /orgs/{org_id}/collections/{collection_id}/relationships/projects`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_of_collection(org_id: str, collection_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, sort: str | None = None, direction: str | None = None, target_id: list[str] | None = None, show: list[str] | None = None, integration: list[str] | None = None) -> Any`

Get projects from the specified collection.

`GET /orgs/{org_id}/collections/{collection_id}/relationships/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `update_collection_with_projects(org_id: str, collection_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Add projects to a collection.

`POST /orgs/{org_id}/collections/{collection_id}/relationships/projects`

- Flags: neither
- A step that uses it is safe: no

### `list_container_image(org_id: str, image_ids: list[str] | None = None, platform: str | None = None, names: list[str] | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

List instances of container image.

`GET /orgs/{org_id}/container_images`

- Flags: read-only
- A step that uses it is safe: yes

### `get_container_image(org_id: str, image_id: str) -> Any`

Get instance of container image.

`GET /orgs/{org_id}/container_images/{image_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_image_target_refs(org_id: str, image_id: str, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

List instances of image target references for a container image.

`GET /orgs/{org_id}/container_images/{image_id}/relationships/image_target_refs`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_container_registry_import_policy(org_id: str, integration_id: str) -> Any`

Delete a container registry import policy.

`DELETE /orgs/{org_id}/container_import/{integration_id}/policy`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_container_registry_import_policy(org_id: str, integration_id: str) -> Any`

Get a container registry import policy.

`GET /orgs/{org_id}/container_import/{integration_id}/policy`

- Flags: read-only
- A step that uses it is safe: yes

### `update_container_registry_import_policy(org_id: str, integration_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a container registry import policy.

`PATCH /orgs/{org_id}/container_import/{integration_id}/policy`

- Flags: neither
- A step that uses it is safe: no

### `create_container_registry_import_policy(org_id: str, integration_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a container registry import policy.

`POST /orgs/{org_id}/container_import/{integration_id}/policy`

- Flags: neither
- A step that uses it is safe: no

### `create_container_registry_import_policy_dry_run(org_id: str, integration_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a dry run job for a container registry import policy.

`POST /orgs/{org_id}/container_import/{integration_id}/policy/dry_run`

- Flags: neither
- A step that uses it is safe: no

### `get_dry_run_job(org_id: str, integration_id: str, job_id: str) -> Any`

Get a dry run job.

`GET /orgs/{org_id}/container_import/{integration_id}/policy/dry_run/{job_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_findings_document_job(org_id: str, job_id: str, snyk_request_id: str | None = None, snyk_interaction_id: str | None = None) -> Any`

Get a findings-document job. (Early Access).

`GET /orgs/{org_id}/document_jobs/{job_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_document(org_id: str, document_id: str, snyk_request_id: str | None = None, snyk_interaction_id: str | None = None) -> Any`

Get a completed findings document. (Early Access).

`GET /orgs/{org_id}/documents/{document_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_package(org_id: str, ecosystem: str, package_name: str) -> Any`

Get a package (Early Access).

`GET /orgs/{org_id}/ecosystems/{ecosystem}/packages/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_package_version(org_id: str, ecosystem: str, package_name: str, package_version: str) -> Any`

Get a package version (Early Access).

`GET /orgs/{org_id}/ecosystems/{ecosystem}/packages/{package_name}/versions/{package_version}`

- Flags: read-only
- A step that uses it is safe: yes

### `create_export(org_id: str, include_deleted: str | None = None, include_deactivated: str | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Start an export.

`POST /orgs/{org_id}/export`

- Flags: neither
- A step that uses it is safe: no

### `get_export(org_id: str, export_id: str) -> Any`

Get export results.

`GET /orgs/{org_id}/export/{export_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `create_test_findings_doc(org_id: str, body: dict[str, typing.Any], snyk_request_id: str | None = None, snyk_interaction_id: str | None = None) -> Any`

Create a new findings document. (Early Access).

`POST /orgs/{org_id}/findings/documents`

- Flags: neither
- A step that uses it is safe: no

### `list_assets_org(org_id: str, filter: str | None = None, sort: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, fields: dict[str, typing.Any] | None = None, meta_count: str | None = None) -> Any`

List or search all assets (synchronous) - Org scope (Early Access).

`GET /orgs/{org_id}/inventory/assets`

- Flags: read-only
- A step that uses it is safe: yes

### `update_assets_bulk_org(org_id: str, body: dict[str, typing.Any]) -> Any`

Bulk update asset attributes - Org scope (Early Access).

`PATCH /orgs/{org_id}/inventory/assets`

- Flags: neither
- A step that uses it is safe: no

### `get_filter_fields_org(org_id: str, asset_types: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

Get available filter fields - Org scope (Early Access).

`GET /orgs/{org_id}/inventory/assets/filters`

- Flags: read-only
- A step that uses it is safe: yes

### `get_filter_values_org(org_id: str, filter_id: str, q: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, keys_only: bool | None = None, key: str | None = None) -> Any`

Get filter value suggestions (autocomplete) - Org scope (Early Access).

`GET /orgs/{org_id}/inventory/assets/filters/{filter_id}/values`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_fields_org(org_id: str, asset_types: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

Get available group fields - Org scope (Early Access).

`GET /orgs/{org_id}/inventory/assets/groups`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_values_org(org_id: str, group_field_id: str, asset_types: str | None = None, filter: str | None = None, sort: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, meta_fields: list[str] | None = None, aggregate: dict[str, typing.Any] | None = None) -> Any`

Get group value aggregation - Org scope (Early Access).

`GET /orgs/{org_id}/inventory/assets/groups/{group_field_id}/values`

- Flags: read-only
- A step that uses it is safe: yes

### `get_asset_id_by_key_org(org_id: str, type: str, key: str, subtype: str | None = None) -> Any`

Get an asset id by natural key or alias - Org scope (Early Access).

`GET /orgs/{org_id}/inventory/assets/id`

- Flags: read-only
- A step that uses it is safe: yes

### `get_asset_by_key_org(org_id: str, type: str, key: str, subtype: str | None = None, fields: dict[str, typing.Any] | None = None) -> Any`

Look up an asset by natural key or alias - Org scope (Early Access).

`GET /orgs/{org_id}/inventory/assets/lookup`

- Flags: read-only
- A step that uses it is safe: yes

### `create_asset_search_org(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create an asset search (asynchronous) - Org scope (Early Access).

`POST /orgs/{org_id}/inventory/assets/searches`

- Flags: neither
- A step that uses it is safe: no

### `get_asset_search_results_org(org_id: str, search_id: str, sort: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, fields: dict[str, typing.Any] | None = None) -> Any`

Retrieve asset search results (asynchronous) - Org scope (Early Access).

`GET /orgs/{org_id}/inventory/assets/searches/{search_id}/results`

- Flags: read-only
- A step that uses it is safe: yes

### `get_asset_org(org_id: str, asset_id: str, fields: dict[str, typing.Any] | None = None) -> Any`

Get a single asset by ID - Org scope (Early Access).

`GET /orgs/{org_id}/inventory/assets/{asset_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_asset_org(org_id: str, asset_id: str, body: dict[str, typing.Any]) -> Any`

Update asset attributes - Org scope (Early Access).

`PATCH /orgs/{org_id}/inventory/assets/{asset_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_asset_projects_org(org_id: str, asset_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, canonical: str | None = None, target_id: str | None = None, sort: str | None = None) -> Any`

List projects for an asset (org scope) (Early Access).

`GET /orgs/{org_id}/inventory/assets/{asset_id}/relationships/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `list_asset_targets_org(org_id: str, asset_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List targets for an asset (org scope) (Early Access).

`GET /orgs/{org_id}/inventory/assets/{asset_id}/relationships/targets`

- Flags: read-only
- A step that uses it is safe: yes

### `list_org_invitation(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List pending user invitations to an organization.

`GET /orgs/{org_id}/invites`

- Flags: read-only
- A step that uses it is safe: yes

### `create_org_invitation(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Invite a user to an organization.

`POST /orgs/{org_id}/invites`

- Flags: neither
- A step that uses it is safe: no

### `delete_org_invitation(org_id: str, invite_id: str) -> Any`

Cancel a pending user invitations to an organization.

`DELETE /orgs/{org_id}/invites/{invite_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_org_issues(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, scan_item_id: str | None = None, scan_item_type: str | None = None, type: str | None = None, updated_before: str | None = None, updated_after: str | None = None, created_before: str | None = None, created_after: str | None = None, source_types: list[str] | None = None, project_status: str | None = None, effective_severity_level: list[str] | None = None, status: list[str] | None = None, ignored: bool | None = None, include_code_flows: bool | None = None) -> Any`

Get issues by org ID.

`GET /orgs/{org_id}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `get_org_issue_by_issue_id(org_id: str, issue_id: str, include_code_flows: bool | None = None) -> Any`

Get an issue.

`GET /orgs/{org_id}/issues/{issue_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_export_job_status(org_id: str, export_id: str) -> Any`

Get export status.

`GET /orgs/{org_id}/jobs/export/{export_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_org_assignments(org_id: str, body: dict[str, typing.Any]) -> Any`

Bulk deletion of assignments in an organization (Early Access). Deprecated.

`DELETE /orgs/{org_id}/learn/assignments`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_org_assignments(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Retrieve a list of assignments for an organization (Early Access). Deprecated.

`GET /orgs/{org_id}/learn/assignments`

- Flags: read-only
- A step that uses it is safe: yes

### `update_org_assignments(org_id: str, body: dict[str, typing.Any]) -> Any`

Update due date for assignments in an organization. (Early Access). Deprecated.

`PATCH /orgs/{org_id}/learn/assignments`

- Flags: neither
- A step that uses it is safe: no

### `create_org_assignments(org_id: str, body: dict[str, typing.Any]) -> Any`

Bulk creation of assignments for users in an organization. (Early Access). Deprecated.

`POST /orgs/{org_id}/learn/assignments`

- Flags: neither
- A step that uses it is safe: no

### `delete_org_assignments_bulk(org_id: str, body: dict[str, typing.Any]) -> Any`

Bulk deletion of assignments in an organization (Early Access). Deprecated.

`POST /orgs/{org_id}/learn/assignments/bulk_delete`

- Flags: neither
- A step that uses it is safe: no

### `get_catalog_progress(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, type: str | None = None, title: str | None = None, cwes: list[str] | None = None, cves: list[str] | None = None) -> Any`

Get collective learning progress (Early Access). Deprecated.

`GET /orgs/{org_id}/learn/progress/catalog`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_progress(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, type: str | None = None, title: str | None = None, titles: list[str] | None = None, status: str | None = None, emails: list[str] | None = None, completion_interval: str | None = None) -> Any`

Get individual user learning progress (Early Access). Deprecated.

`GET /orgs/{org_id}/learn/progress/users`

- Flags: read-only
- A step that uses it is safe: yes

### `list_org_memberships(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, sort_by: str | None = None, sort_order: str | None = None, email: str | None = None, user_id: str | None = None, username: str | None = None, role_name: str | None = None) -> Any`

Get all memberships of the org.

`GET /orgs/{org_id}/memberships`

- Flags: read-only
- A step that uses it is safe: yes

### `create_org_membership(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a org membership for a user with role.

`POST /orgs/{org_id}/memberships`

- Flags: neither
- A step that uses it is safe: no

### `delete_org_membership(org_id: str, membership_id: str) -> Any`

Remove user's org membership.

`DELETE /orgs/{org_id}/memberships/{membership_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_org_membership(org_id: str, membership_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a org membership for a user with role.

`PATCH /orgs/{org_id}/memberships/{membership_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_issues_for_many_purls(org_id: str, body: dict[str, typing.Any], ignore_case: bool | None = None) -> Any`

List issues for a given set of packages (Currently not available to all customers).

`POST /orgs/{org_id}/packages/issues`

- Flags: neither
- A step that uses it is safe: no

### `get_issues_per_purl(org_id: str, purl: str, offset: int | None = None, limit: int | None = None, ignore_case: bool | None = None) -> Any`

List issues for a package.

`GET /orgs/{org_id}/packages/{purl}/issues`

- Flags: read-only
- A step that uses it is safe: yes

### `get_org_policies(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, search: str | None = None, order_by: str | None = None, order_direction: str | None = None, review: list[str] | None = None, expires_before: str | None = None, expires_after: str | None = None, expires_never: bool | None = None) -> Any`

Get org-level policies.

`GET /orgs/{org_id}/policies`

- Flags: read-only
- A step that uses it is safe: yes

### `create_org_policy(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a new org-level policy.

`POST /orgs/{org_id}/policies`

- Flags: neither
- A step that uses it is safe: no

### `delete_org_policy(org_id: str, policy_id: str) -> Any`

Delete an org-level policy.

`DELETE /orgs/{org_id}/policies/{policy_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_org_policy(org_id: str, policy_id: str) -> Any`

Get an org-level policy.

`GET /orgs/{org_id}/policies/{policy_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_org_policy(org_id: str, policy_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an org-level policy.

`PATCH /orgs/{org_id}/policies/{policy_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_org_policy_events(org_id: str, policy_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List org policy events (Early Access).

`GET /orgs/{org_id}/policies/{policy_id}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `list_org_projects(org_id: str, target_id: list[str] | None = None, target_reference: str | None = None, target_file: str | None = None, target_runtime: str | None = None, meta_count: str | None = None, ids: list[str] | None = None, names: list[str] | None = None, names_start_with: list[str] | None = None, origins: list[str] | None = None, types: list[str] | None = None, expand: list[str] | None = None, meta_latest_issue_counts: bool | None = None, meta_latest_dependency_total: bool | None = None, cli_monitored_before: str | None = None, cli_monitored_after: str | None = None, importing_user_public_id: list[str] | None = None, tags: list[str] | None = None, business_criticality: list[str] | None = None, environment: list[str] | None = None, lifecycle: list[str] | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List all Projects for an Org with the given Org ID.

`GET /orgs/{org_id}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_org_projects(org_id: str, body: dict[str, typing.Any]) -> Any`

Delete several projects in one request.

`POST /orgs/{org_id}/projects/bulk-delete`

- Flags: neither
- A step that uses it is safe: no

### `delete_org_project(org_id: str, project_id: str) -> Any`

Delete project by project ID.

`DELETE /orgs/{org_id}/projects/{project_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_org_project(org_id: str, project_id: str, expand: list[str] | None = None, meta_latest_issue_counts: bool | None = None, meta_latest_dependency_total: bool | None = None) -> Any`

Get project by project ID.

`GET /orgs/{org_id}/projects/{project_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_org_project(org_id: str, project_id: str, expand: list[str] | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Updates project by project ID.

`PATCH /orgs/{org_id}/projects/{project_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_sbom(org_id: str, project_id: str, format: str | None = None, exclude: list[str] | None = None, go_module_level: bool | None = None) -> Any`

Get a project’s SBOM document.

`GET /orgs/{org_id}/projects/{project_id}/sbom`

- Flags: read-only
- A step that uses it is safe: yes

### `create_sbom_test_run(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create an SBOM test run (Early Access).

`POST /orgs/{org_id}/sbom_tests`

- Flags: neither
- A step that uses it is safe: no

### `get_sbom_test_status(org_id: str, job_id: str) -> Any`

Gets an SBOM test run status (Early Access).

`GET /orgs/{org_id}/sbom_tests/{job_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_sbom_test_result(org_id: str, job_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Gets an SBOM test run result (Early Access).

`GET /orgs/{org_id}/sbom_tests/{job_id}/results`

- Flags: read-only
- A step that uses it is safe: yes

### `get_many_org_service_accounts(org_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of organization service accounts.

`GET /orgs/{org_id}/service_accounts`

- Flags: read-only
- A step that uses it is safe: yes

### `create_org_service_account(org_id: str, body: dict[str, typing.Any]) -> Any`

Create a service account for an organization.

`POST /orgs/{org_id}/service_accounts`

- Flags: neither
- A step that uses it is safe: no

### `delete_service_account(org_id: str, serviceaccount_id: str) -> Any`

Delete a service account in an organization.

`DELETE /orgs/{org_id}/service_accounts/{serviceaccount_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_one_org_service_account(org_id: str, serviceaccount_id: str) -> Any`

Get an organization service account.

`GET /orgs/{org_id}/service_accounts/{serviceaccount_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_org_service_account(org_id: str, serviceaccount_id: str, body: dict[str, typing.Any]) -> Any`

Update an organization service account.

`PATCH /orgs/{org_id}/service_accounts/{serviceaccount_id}`

- Flags: neither
- A step that uses it is safe: no

### `update_org_service_account_secret(org_id: str, serviceaccount_id: str, body: dict[str, typing.Any]) -> Any`

Manage an organization service account's client secret.

`POST /orgs/{org_id}/service_accounts/{serviceaccount_id}/secrets`

- Flags: neither
- A step that uses it is safe: no

### `get_iac_settings_for_org(org_id: str) -> Any`

Get the Infrastructure as Code Settings for an org.

`GET /orgs/{org_id}/settings/iac`

- Flags: read-only
- A step that uses it is safe: yes

### `update_iac_settings_for_org(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update the Infrastructure as Code Settings for an org.

`PATCH /orgs/{org_id}/settings/iac`

- Flags: neither
- A step that uses it is safe: no

### `get_org_languages_settings(org_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

Get language settings for an organization (Early Access).

`GET /orgs/{org_id}/settings/open_source/languages`

- Flags: read-only
- A step that uses it is safe: yes

### `update_org_languages_settings(org_id: str, language: str, body: dict[str, typing.Any]) -> Any`

Update language settings for an organization (Early Access).

`PATCH /orgs/{org_id}/settings/open_source/languages/{language}`

- Flags: neither
- A step that uses it is safe: no

### `get_open_source_settings_for_org(org_id: str) -> Any`

Get the Open Source Settings for an Org. (Early Access).

`GET /orgs/{org_id}/settings/opensource`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_opensource_broker_setting_for_org(org_id: str) -> Any`

Delete opensource broker setting for organization.

`DELETE /orgs/{org_id}/settings/opensource/broker`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_opensource_broker_setting(org_id: str) -> Any`

Get opensource broker setting for organization.

`GET /orgs/{org_id}/settings/opensource/broker`

- Flags: read-only
- A step that uses it is safe: yes

### `enable_opensource_broker_for_org(org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Enable opensource broker for organization.

`POST /orgs/{org_id}/settings/opensource/broker`

- Flags: neither
- A step that uses it is safe: no

### `get_opensource_broker_ecosystem_settings_for_org(org_id: str, ecosystem: str) -> Any`

Get opensource broker settings of ecosystem for organization.

`GET /orgs/{org_id}/settings/opensource/{ecosystem}/broker`

- Flags: read-only
- A step that uses it is safe: yes

### `update_opensource_broker_ecosystem_settings_for_org(org_id: str, ecosystem: str, body: dict[str, typing.Any]) -> Any`

Update opensource broker settings of ecosystem for organization.

`PATCH /orgs/{org_id}/settings/opensource/{ecosystem}/broker`

- Flags: neither
- A step that uses it is safe: no

### `get_opensource_private_registry_ecosystem_settings_for_org(org_id: str, ecosystem: str) -> Any`

Get opensource private registry settings of ecosystem for organization.

`GET /orgs/{org_id}/settings/opensource/{ecosystem}/private-registries`

- Flags: read-only
- A step that uses it is safe: yes

### `update_opensource_private_registry_ecosystem_settings_for_org(org_id: str, ecosystem: str, body: dict[str, typing.Any]) -> Any`

Update opensource private registry settings of ecosystem for organization.

`PATCH /orgs/{org_id}/settings/opensource/{ecosystem}/private-registries`

- Flags: neither
- A step that uses it is safe: no

### `get_sast_settings(org_id: str) -> Any`

Retrieves the SAST settings for an org.

`GET /orgs/{org_id}/settings/sast`

- Flags: read-only
- A step that uses it is safe: yes

### `update_org_sast_settings(org_id: str, body: dict[str, typing.Any]) -> Any`

Enable/Disable the Snyk Code settings for an org.

`PATCH /orgs/{org_id}/settings/sast`

- Flags: neither
- A step that uses it is safe: no

### `get_secrets_settings(org_id: str) -> Any`

Retrieves the Secrets settings for an org (Early Access).

`GET /orgs/{org_id}/settings/secrets`

- Flags: read-only
- A step that uses it is safe: yes

### `update_org_secrets_settings(org_id: str, body: dict[str, typing.Any]) -> Any`

Update the Secrets settings for an org (Early Access).

`PATCH /orgs/{org_id}/settings/secrets`

- Flags: neither
- A step that uses it is safe: no

### `delete_slack_default_notification_settings(org_id: str, bot_id: str) -> Any`

Remove the given Slack App integration.

`DELETE /orgs/{org_id}/slack_app/{bot_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_slack_default_notification_settings(org_id: str, bot_id: str) -> Any`

Get Slack integration default notification settings.

`GET /orgs/{org_id}/slack_app/{bot_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `create_slack_default_notification_settings(org_id: str, bot_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create new Slack notification default settings.

`POST /orgs/{org_id}/slack_app/{bot_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_slack_project_notification_settings_collection(org_id: str, bot_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Slack notification settings overrides for projects.

`GET /orgs/{org_id}/slack_app/{bot_id}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_slack_project_notification_settings(org_id: str, bot_id: str, project_id: str) -> Any`

Remove Slack settings override for a project.

`DELETE /orgs/{org_id}/slack_app/{bot_id}/projects/{project_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_slack_project_notification_settings(org_id: str, bot_id: str, project_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update Slack notification settings for a project.

`PATCH /orgs/{org_id}/slack_app/{bot_id}/projects/{project_id}`

- Flags: neither
- A step that uses it is safe: no

### `create_slack_project_notification_settings(org_id: str, bot_id: str, project_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a new Slack settings override for a given project.

`POST /orgs/{org_id}/slack_app/{bot_id}/projects/{project_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_channels(org_id: str, tenant_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of Slack channels.

`GET /orgs/{org_id}/slack_app/{tenant_id}/channels`

- Flags: read-only
- A step that uses it is safe: yes

### `get_channel_name_by_id(org_id: str, tenant_id: str, channel_id: str) -> Any`

Get Slack Channel name by Slack Channel ID.

`GET /orgs/{org_id}/slack_app/{tenant_id}/channels/{channel_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_orgs_targets(org_id: str, starting_after: str | None = None, ending_before: str | None = None, count: bool | None = None, limit: int | None = None, is_private: bool | None = None, exclude_empty: bool | None = None, url: str | None = None, source_types: list[str] | None = None, display_name: str | None = None, created_gte: str | None = None) -> Any`

Get targets by org ID.

`GET /orgs/{org_id}/targets`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_orgs_target(org_id: str, target_id: str) -> Any`

Delete target by target ID.

`DELETE /orgs/{org_id}/targets/{target_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_orgs_target(org_id: str, target_id: str) -> Any`

Get target by target ID.

`GET /orgs/{org_id}/targets/{target_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_job(org_id: str, job_id: str, snyk_request_id: str | None = None, snyk_interaction_id: str | None = None) -> Any`

Get a test job. (Early Access).

`GET /orgs/{org_id}/test_jobs/{job_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `create_test(org_id: str, body: dict[str, typing.Any], snyk_request_id: str | None = None, snyk_interaction_id: str | None = None) -> Any`

Create a new test. (Early Access).

`POST /orgs/{org_id}/tests`

- Flags: neither
- A step that uses it is safe: no

### `get_test(org_id: str, test_id: str, snyk_request_id: str | None = None, snyk_interaction_id: str | None = None) -> Any`

Get a test. (Early Access).

`GET /orgs/{org_id}/tests/{test_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_component_findings(org_id: str, test_id: str, component_id: str, snyk_request_id: str | None = None, snyk_interaction_id: str | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List findings for a component. (Early Access).

`GET /orgs/{org_id}/tests/{test_id}/components/{component_id}/findings`

- Flags: read-only
- A step that uses it is safe: yes

### `list_findings(org_id: str, test_id: str, snyk_request_id: str | None = None, snyk_interaction_id: str | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List findings for a test. (Early Access).

`GET /orgs/{org_id}/tests/{test_id}/findings`

- Flags: read-only
- A step that uses it is safe: yes

### `create_upload_revision(org_id: str, user_agent: str, snyk_request_id: str | None = None, content_encoding: str | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Create a new upload revision.

`POST /orgs/{org_id}/upload_revisions`

- Flags: neither
- A step that uses it is safe: no

### `update_upload_revision(org_id: str, upload_revision_id: str, user_agent: str, snyk_request_id: str | None = None, content_encoding: str | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Update an upload revision.

`PATCH /orgs/{org_id}/upload_revisions/{upload_revision_id}`

- Flags: neither
- A step that uses it is safe: no

### `create_upload_revision_files(org_id: str, upload_revision_id: str, user_agent: str, snyk_request_id: str | None = None, content_encoding: str | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Populate an upload revision.

`POST /orgs/{org_id}/upload_revisions/{upload_revision_id}/files`

- Flags: neither
- A step that uses it is safe: no

### `get_user(org_id: str, id: str) -> Any`

Get user by ID (Early Access).

`GET /orgs/{org_id}/users/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_self() -> Any`

My User Details.

`GET /self`

- Flags: read-only
- A step that uses it is safe: yes

### `get_access_requests(starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, org_id: list[str] | None = None) -> Any`

Get access requests (Early Access).

`GET /self/access_requests`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_installed_apps(starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of Snyk Apps that can act on your behalf.

`GET /self/apps`

- Flags: read-only
- A step that uses it is safe: yes

### `get_app_installs_for_user(expand: list[str] | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of Snyk Apps installed for a user.

`GET /self/apps/installs`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_user_app_install_by_id(install_id: str) -> Any`

Revoke a Snyk App by install ID.

`DELETE /self/apps/installs/{install_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `revoke_user_installed_app(app_id: str) -> Any`

Revoke a Snyk App by app ID.

`DELETE /self/apps/{app_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_user_app_sessions(app_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of active OAuth sessions by app ID.

`GET /self/apps/{app_id}/sessions`

- Flags: read-only
- A step that uses it is safe: yes

### `revoke_user_app_session(app_id: str, session_id: str) -> Any`

Revoke the Snyk App session of an active user.

`DELETE /self/apps/{app_id}/sessions/{session_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_personal_access_token(ending_before: str | None = None, limit: int | None = None, starting_after: str | None = None) -> Any`

List personal access tokens.

`GET /self/personal_access_tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_personal_access_token(personal_access_token_id: str) -> Any`

Deletes a personal access token.

`DELETE /self/personal_access_tokens/{personal_access_token_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_tenants(starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, name: str | None = None) -> Any`

Get a list of all accessible Tenants.

`GET /tenants`

- Flags: read-only
- A step that uses it is safe: yes

### `get_tenant(tenant_id: str) -> Any`

Get a single Tenant by ID.

`GET /tenants/{tenant_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_tenant(tenant_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update tenant.

`PATCH /tenants/{tenant_id}`

- Flags: neither
- A step that uses it is safe: no

### `get_app_installs_for_tenant(tenant_id: str, expand: list[str] | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

Get a list of Snyk Apps installed for a Tenant (Early Access).

`GET /tenants/{tenant_id}/apps/installs`

- Flags: read-only
- A step that uses it is safe: yes

### `create_tenant_app_install(tenant_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Install a Snyk App for a Tenant (Early Access).

`POST /tenants/{tenant_id}/apps/installs`

- Flags: neither
- A step that uses it is safe: no

### `delete_tenant_app_install_by_id(tenant_id: str, install_id: str) -> Any`

Revoke app authorization for a Snyk tenant with install ID (Early Access).

`DELETE /tenants/{tenant_id}/apps/installs/{install_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_tenant_app_install_secret(tenant_id: str, install_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Manage client secret for non-interactive Snyk App installations (Early Access).

`POST /tenants/{tenant_id}/apps/installs/{install_id}/secrets`

- Flags: neither
- A step that uses it is safe: no

### `get_broker_connection_integrations(tenant_id: str, connection_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

Get Integrations using the current Broker connection.

`GET /tenants/{tenant_id}/brokers/connections/{connection_id}/integrations`

- Flags: read-only
- A step that uses it is safe: yes

### `create_broker_connection_integration(tenant_id: str, connection_id: str, org_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Creates Broker connection Integration Configuration.

`POST /tenants/{tenant_id}/brokers/connections/{connection_id}/orgs/{org_id}/integration`

- Flags: neither
- A step that uses it is safe: no

### `delete_broker_connection_integration(tenant_id: str, connection_id: str, org_id: str, integration_id: str) -> Any`

Deletes an Integration for a Broker connection.

`DELETE /tenants/{tenant_id}/brokers/connections/{connection_id}/orgs/{org_id}/integrations/{integration_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_broker_deployments_for_tenant(tenant_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

List Broker deployments for tenant.

`GET /tenants/{tenant_id}/brokers/deployments`

- Flags: read-only
- A step that uses it is safe: yes

### `list_connection_contexts(tenant_id: str, install_id: str, connection_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

List Connection contexts.

`GET /tenants/{tenant_id}/brokers/installs/{install_id}/connections/{connection_id}/contexts`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_broker_context(tenant_id: str, install_id: str, context_id: str) -> Any`

Deletes broker context.

`DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_connection_context(tenant_id: str, install_id: str, context_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

List Connection context.

`GET /tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_broker_context(tenant_id: str, install_id: str, context_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Updates Broker Context.

`PATCH /tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}`

- Flags: neither
- A step that uses it is safe: no

### `update_broker_context_integration(tenant_id: str, install_id: str, context_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Updates an integration to be associated with a Broker context.

`PATCH /tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}/integration`

- Flags: neither
- A step that uses it is safe: no

### `delete_broker_context_integration(tenant_id: str, install_id: str, context_id: str, integration_id: str) -> Any`

Deletes the Broker context association with an Integration.

`DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}/integrations/{integration_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_broker_deployments(tenant_id: str, install_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

List Broker deployments.

`GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments`

- Flags: read-only
- A step that uses it is safe: yes

### `create_broker_deployment(tenant_id: str, install_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Creates Broker Deployment.

`POST /tenants/{tenant_id}/brokers/installs/{install_id}/deployments`

- Flags: neither
- A step that uses it is safe: no

### `delete_broker_deployment(tenant_id: str, install_id: str, deployment_id: str) -> Any`

Deletes Broker deployment.

`DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_broker_deployment(tenant_id: str, install_id: str, deployment_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Updates Broker deployment.

`PATCH /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_broker_connections(tenant_id: str, install_id: str, deployment_id: str) -> Any`

Deletes Broker connections.

`DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_broker_connections(tenant_id: str, install_id: str, deployment_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

List Broker connections.

`GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections`

- Flags: read-only
- A step that uses it is safe: yes

### `create_broker_connection(tenant_id: str, install_id: str, deployment_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Creates Broker connection.

`POST /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections`

- Flags: neither
- A step that uses it is safe: no

### `delete_broker_connection(tenant_id: str, install_id: str, deployment_id: str, connection_id: str) -> Any`

Deletes Broker connection.

`DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_broker_connection(tenant_id: str, install_id: str, deployment_id: str, connection_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

Get Broker connection.

`GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_broker_connection(tenant_id: str, install_id: str, deployment_id: str, connection_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Updates Broker connection.

`PATCH /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_broker_orgs_for_bulk_migration(tenant_id: str, install_id: str, deployment_id: str, connection_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

List organizations for bulk migration.

`GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}/bulk_migration`

- Flags: read-only
- A step that uses it is safe: yes

### `create_broker_orgs_for_bulk_migration(tenant_id: str, install_id: str, deployment_id: str, connection_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Performs bulk migration integrations to universal broker.

`POST /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}/bulk_migration`

- Flags: neither
- A step that uses it is safe: no

### `list_deployment_contexts(tenant_id: str, install_id: str, deployment_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

List Deployment contexts.

`GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/contexts`

- Flags: read-only
- A step that uses it is safe: yes

### `create_broker_context(tenant_id: str, install_id: str, deployment_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create broker Context.

`POST /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/contexts`

- Flags: neither
- A step that uses it is safe: no

### `list_deployment_credentials(tenant_id: str, install_id: str, deployment_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

List Deployment credentials.

`GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials`

- Flags: read-only
- A step that uses it is safe: yes

### `create_deployment_credential(tenant_id: str, install_id: str, deployment_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create deployment credential.

`POST /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials`

- Flags: neither
- A step that uses it is safe: no

### `delete_deployment_credential(tenant_id: str, install_id: str, deployment_id: str, credential_id: str) -> Any`

Deletes Deployment credential.

`DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials/{credential_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_deployment_credential(tenant_id: str, install_id: str, deployment_id: str, credential_id: str, ending_before: str | None = None, starting_after: str | None = None, limit: int | None = None) -> Any`

Get Deployment credential.

`GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials/{credential_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_deployment_credential(tenant_id: str, install_id: str, deployment_id: str, credential_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Updates Deployment credential.

`PATCH /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials/{credential_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_assets_tenant(tenant_id: str, filter: str | None = None, sort: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, fields: dict[str, typing.Any] | None = None, meta_count: str | None = None) -> Any`

List or search all assets (synchronous) (Early Access).

`GET /tenants/{tenant_id}/inventory/assets`

- Flags: read-only
- A step that uses it is safe: yes

### `update_assets_bulk_tenant(tenant_id: str, body: dict[str, typing.Any]) -> Any`

Bulk update asset attributes (Early Access).

`PATCH /tenants/{tenant_id}/inventory/assets`

- Flags: neither
- A step that uses it is safe: no

### `get_filter_fields_tenant(tenant_id: str, asset_types: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

Get available filter fields (Early Access).

`GET /tenants/{tenant_id}/inventory/assets/filters`

- Flags: read-only
- A step that uses it is safe: yes

### `get_filter_values_tenant(tenant_id: str, filter_id: str, q: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, keys_only: bool | None = None, key: str | None = None) -> Any`

Get filter value suggestions (autocomplete) (Early Access).

`GET /tenants/{tenant_id}/inventory/assets/filters/{filter_id}/values`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_fields_tenant(tenant_id: str, asset_types: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None) -> Any`

Get available group fields (Early Access).

`GET /tenants/{tenant_id}/inventory/assets/groups`

- Flags: read-only
- A step that uses it is safe: yes

### `get_group_values_tenant(tenant_id: str, group_field_id: str, asset_types: str | None = None, filter: str | None = None, sort: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, meta_fields: list[str] | None = None, aggregate: dict[str, typing.Any] | None = None) -> Any`

Get group value aggregation (Early Access).

`GET /tenants/{tenant_id}/inventory/assets/groups/{group_field_id}/values`

- Flags: read-only
- A step that uses it is safe: yes

### `get_asset_id_by_key_tenant(tenant_id: str, type: str, key: str, subtype: str | None = None) -> Any`

Get an asset id by natural key or alias (Early Access).

`GET /tenants/{tenant_id}/inventory/assets/id`

- Flags: read-only
- A step that uses it is safe: yes

### `get_asset_by_key_tenant(tenant_id: str, type: str, key: str, subtype: str | None = None, fields: dict[str, typing.Any] | None = None) -> Any`

Look up an asset by natural key or alias (Early Access).

`GET /tenants/{tenant_id}/inventory/assets/lookup`

- Flags: read-only
- A step that uses it is safe: yes

### `create_asset_search_tenant(tenant_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create an asset search (asynchronous) (Early Access).

`POST /tenants/{tenant_id}/inventory/assets/searches`

- Flags: neither
- A step that uses it is safe: no

### `get_asset_search_results_tenant(tenant_id: str, search_id: str, sort: str | None = None, limit: int | None = None, starting_after: str | None = None, ending_before: str | None = None, fields: dict[str, typing.Any] | None = None) -> Any`

Retrieve asset search results (asynchronous) (Early Access).

`GET /tenants/{tenant_id}/inventory/assets/searches/{search_id}/results`

- Flags: read-only
- A step that uses it is safe: yes

### `get_asset_tenant(tenant_id: str, asset_id: str, fields: dict[str, typing.Any] | None = None) -> Any`

Get a single asset by ID (Early Access).

`GET /tenants/{tenant_id}/inventory/assets/{asset_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_asset_tenant(tenant_id: str, asset_id: str, body: dict[str, typing.Any]) -> Any`

Update asset attributes (Early Access).

`PATCH /tenants/{tenant_id}/inventory/assets/{asset_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_asset_projects_tenant(tenant_id: str, asset_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, canonical: str | None = None, target_id: str | None = None, sort: str | None = None) -> Any`

List projects for an asset (Early Access).

`GET /tenants/{tenant_id}/inventory/assets/{asset_id}/relationships/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `list_asset_targets_tenant(tenant_id: str, asset_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List targets for an asset (Early Access).

`GET /tenants/{tenant_id}/inventory/assets/{asset_id}/relationships/targets`

- Flags: read-only
- A step that uses it is safe: yes

### `get_tenant_memberships(tenant_id: str, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, sort_by: str | None = None, sort_order: str | None = None, email: str | None = None, user_id: str | None = None, name: str | None = None, username: str | None = None, connection_type: str | None = None, role_name: str | None = None, account_type: str | None = None) -> Any`

Get all memberships of the tenant (Early Access).

`GET /tenants/{tenant_id}/memberships`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_tenant_membership(tenant_id: str, membership_id: str) -> Any`

Delete an individual tenant membership for a single user. (Early Access).

`DELETE /tenants/{tenant_id}/memberships/{membership_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_tenant_membership(tenant_id: str, membership_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update tenant membership (Early Access).

`PATCH /tenants/{tenant_id}/memberships/{membership_id}`

- Flags: neither
- A step that uses it is safe: no

### `list_models(tenant_id: str, provider: list[str] | None = None, has_risk_assessment: bool | None = None, risk_assessment_complete: bool | None = None, last_updated_after: str | None = None, model_name: str | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None, meta_count: str | None = None) -> Any`

List models (Early Access).

`GET /tenants/{tenant_id}/risk_db/models`

- Flags: read-only
- A step that uses it is safe: yes

### `get_model(tenant_id: str, model_id: str) -> Any`

Get a model (Early Access).

`GET /tenants/{tenant_id}/risk_db/models/{model_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `list_tenant_roles(tenant_id: str, name: str | None = None, custom: bool | None = None, assignable_by_me: bool | None = None, expand_permissions: bool | None = None, starting_after: str | None = None, ending_before: str | None = None, limit: int | None = None) -> Any`

List all available roles for a given tenant (Early Access).

`GET /tenants/{tenant_id}/roles`

- Flags: read-only
- A step that uses it is safe: yes

### `create_tenant_role(tenant_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a custom tenant role for a given tenant (Early Access).

`POST /tenants/{tenant_id}/roles`

- Flags: neither
- A step that uses it is safe: no

### `delete_tenant_role(tenant_id: str, role_id: str) -> Any`

Delete a specific tenant role by its id and its tenant id. (Early Access).

`DELETE /tenants/{tenant_id}/roles/{role_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_tenant_role(tenant_id: str, role_id: str, has_users_assigned: bool | None = None) -> Any`

Return a specific role by its id and its tenant id. (Early Access).

`GET /tenants/{tenant_id}/roles/{role_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_tenant_role(tenant_id: str, role_id: str, force: bool | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Update a specific tenant role by its id and its tenant id. (Early Access).

`PATCH /tenants/{tenant_id}/roles/{role_id}`

- Flags: neither
- A step that uses it is safe: no

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Send one `GET` request to any path.

- Flags: read-only
- A step that uses it is safe: yes

### `api_head(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Send one `HEAD` request to any path.

- Flags: read-only
- A step that uses it is safe: yes

### `api_put(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `PUT` request to any path.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_delete(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `DELETE` request to any path.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `POST` request to any path.

- Flags: neither
- A step that uses it is safe: no

### `api_patch(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `PATCH` request to any path.

- Flags: neither
- A step that uses it is safe: no

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

## Implementations

### `ScriptedSnyk`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.snyk]
use = "skein_drivers_snyk.driver:ScriptedSnyk"
```

Install: `uv add "skein-drivers-snyk @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/snyk"`

No settings.

### `SnykApi`

Calls Snyk.

```toml
[drivers.snyk]
use = "skein_drivers_snyk.driver:SnykApi"
```

Install: `uv add "skein-drivers-snyk @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/snyk"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | "https://api.snyk.io/rest" | no | The address of the API of your region, ending in /rest. | `base_url` | `SKEIN_DRIVERS__SNYK__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__SNYK__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__SNYK__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__SNYK__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__SNYK__CLIENT_KEY` |
| `auth` | str | "token" | no | token: an API key. bearer: a token of OAuth. | `auth` | `SKEIN_DRIVERS__SNYK__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__SNYK__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__SNYK__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-openapi/0.8.0" | no | The name the service sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__SNYK__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__SNYK__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__SNYK__MAX_PAGES` |
| `api_version` | str | "2026-09-09" | no | The version of the API, sent as the parameter version. | `api_version` | `SKEIN_DRIVERS__SNYK__API_VERSION` |

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of Snyk.
# Real ones are in <capability>.json.
answers:
  get_custom_base_images: {}
  create_custom_base_image: {}
  delete_custom_base_image: null
  get_custom_base_image: {}
  update_custom_base_image: {}
  list_groups: {}
  get_group: {}
  get_app_installs_for_group: {}
  create_group_app_install: {}
  delete_group_app_install_by_id: null
  update_group_app_install_secret: {}
  delete_aliases_in_group: null
  list_repository_aliases_in_group: {}
  create_alias_in_group: null
  list_assets: {}
  get_asset: {}
  update_asset: {}
  list_related_assets: {}
  list_asset_projects: {}
  list_group_audit_logs: {}
  create_group_export: {}
  get_group_export: {}
  list_assets_group: {}
  update_assets_bulk_group: null
  get_filter_fields_group: {}
  get_filter_values_group: {}
  get_group_fields_group: {}
  get_group_values_group: {}
  get_asset_id_by_key_group: {}
  get_asset_by_key_group: {}
  create_asset_search_group: null
  get_asset_search_results_group: {}
  get_asset_group: {}
  update_asset_group: {}
  list_asset_projects_group: {}
  list_asset_targets_group: {}
  list_group_issues: {}
  get_group_issue_by_issue_id: {}
  get_group_export_job_status: {}
  list_group_memberships: {}
  create_group_membership: {}
  delete_group_membership: null
  update_group_user_membership: null
  list_group_user_org_memberships: {}
  list_orgs_in_group: {}
  list_group_policies: {}
  create_group_policy: {}
  delete_group_policy: null
  update_group_policy: {}
  delete_assignments: null
  list_assignments: {}
  create_assignments: null
  list_sast_rule_extensions_by_group: {}
  create_sast_rule_extension: {}
  create_sast_impact_test: {}
  get_sast_impact_test_status: {}
  get_sast_impact_test_result: {}
  delete_sast_rule_extension: null
  get_sast_rule_extension: {}
  update_sast_rule_extension: {}
  list_secrets_rule_extensions: {}
  create_secrets_rule_extension: {}
  delete_secrets_rule_extension: null
  get_secrets_rule_extension: {}
  update_secrets_rule_extension: {}
  get_many_group_service_account: {}
  create_group_service_account: {}
  delete_one_group_service_account: null
  get_one_group_service_account: {}
  update_group_service_account: {}
  update_service_account_secret: {}
  get_iac_settings_for_group: {}
  update_iac_settings_for_group: {}
  delete_opensource_broker_setting_for_group: null
  get_opensource_broker_setting_for_group: {}
  enable_opensource_broker_for_group: {}
  delete_pull_request_template: null
  get_pull_request_template: {}
  create_or_update_pull_request_template: {}
  list_group_sso_connections: {}
  list_group_sso_connection_users: {}
  delete_user: null
  update_user: null
  list_learn_catalog: {}
  list_api_versions: []
  get_api_version: {}
  list_orgs: {}
  get_org: {}
  update_org: {}
  get_ai_bom_job: {}
  create_ai_bom: {}
  create_and_upload_ai_bom: {}
  get_ai_bom: {}
  get_app_bots: {}
  delete_app_bot: null
  get_apps: {}
  create_app: {}
  get_org_apps: {}
  create_org_app: {}
  delete_app_by_id: null
  get_app_by_id: {}
  update_app_creation_by_id: {}
  manage_app_creation_secret: {}
  get_app_installs_for_org: {}
  create_org_app_install: {}
  delete_app_org_install_by_id: null
  update_org_app_install_secret: {}
  delete_app: null
  get_app: {}
  update_app: {}
  manage_secrets: {}
  delete_aliases_in_org: null
  list_repository_aliases_in_org: {}
  create_alias_in_org: null
  list_org_audit_logs: {}
  list_broker_connections_for_org: {}
  list_environments: {}
  create_environment: {}
  delete_environment: null
  update_environment: {}
  get_permissions: {}
  list_resources: {}
  list_scan: {}
  create_scan: {}
  get_scan: {}
  get_collections: {}
  create_collection: {}
  delete_collection: null
  get_collection: {}
  update_collection: {}
  delete_projects_collection: null
  get_projects_of_collection: {}
  update_collection_with_projects: null
  list_container_image: {}
  get_container_image: {}
  list_image_target_refs: {}
  delete_container_registry_import_policy: null
  get_container_registry_import_policy: {}
  update_container_registry_import_policy: {}
  create_container_registry_import_policy: {}
  create_container_registry_import_policy_dry_run: {}
  get_dry_run_job: {}
  get_findings_document_job: {}
  get_document: null
  get_package: {}
  get_package_version: {}
  create_export: {}
  get_export: {}
  create_test_findings_doc: {}
  list_assets_org: {}
  update_assets_bulk_org: null
  get_filter_fields_org: {}
  get_filter_values_org: {}
  get_group_fields_org: {}
  get_group_values_org: {}
  get_asset_id_by_key_org: {}
  get_asset_by_key_org: {}
  create_asset_search_org: null
  get_asset_search_results_org: {}
  get_asset_org: {}
  update_asset_org: {}
  list_asset_projects_org: {}
  list_asset_targets_org: {}
  list_org_invitation: {}
  create_org_invitation: {}
  delete_org_invitation: null
  list_org_issues: {}
  get_org_issue_by_issue_id: {}
  get_export_job_status: {}
  delete_org_assignments: null
  list_org_assignments: {}
  update_org_assignments: null
  create_org_assignments: null
  delete_org_assignments_bulk: null
  get_catalog_progress: {}
  get_users_progress: {}
  list_org_memberships: {}
  create_org_membership: {}
  delete_org_membership: null
  update_org_membership: null
  list_issues_for_many_purls: {}
  get_issues_per_purl: {}
  get_org_policies: {}
  create_org_policy: {}
  delete_org_policy: null
  get_org_policy: {}
  update_org_policy: {}
  get_org_policy_events: {}
  list_org_projects: {}
  delete_org_projects: {}
  delete_org_project: null
  get_org_project: {}
  update_org_project: {}
  get_sbom: {}
  create_sbom_test_run: {}
  get_sbom_test_status: {}
  get_sbom_test_result: {}
  get_many_org_service_accounts: {}
  create_org_service_account: {}
  delete_service_account: null
  get_one_org_service_account: {}
  update_org_service_account: {}
  update_org_service_account_secret: {}
  get_iac_settings_for_org: {}
  update_iac_settings_for_org: {}
  get_org_languages_settings: {}
  update_org_languages_settings: {}
  get_open_source_settings_for_org: {}
  delete_opensource_broker_setting_for_org: null
  get_opensource_broker_setting: {}
  enable_opensource_broker_for_org: {}
  get_opensource_broker_ecosystem_settings_for_org: {}
  update_opensource_broker_ecosystem_settings_for_org: {}
  get_opensource_private_registry_ecosystem_settings_for_org: {}
  update_opensource_private_registry_ecosystem_settings_for_org: {}
  get_sast_settings: {}
  update_org_sast_settings: {}
  get_secrets_settings: {}
  update_org_secrets_settings: {}
  delete_slack_default_notification_settings: null
  get_slack_default_notification_settings: {}
  create_slack_default_notification_settings: {}
  get_slack_project_notification_settings_collection: {}
  delete_slack_project_notification_settings: null
  update_slack_project_notification_settings: {}
  create_slack_project_notification_settings: {}
  list_channels: {}
  get_channel_name_by_id: {}
  get_orgs_targets: {}
  delete_orgs_target: null
  get_orgs_target: {}
  get_job: {}
  create_test: {}
  get_test: {}
  list_component_findings: {}
  list_findings: {}
  create_upload_revision: {}
  update_upload_revision: {}
  create_upload_revision_files: null
  get_user: {}
  get_self: {}
  get_access_requests: {}
  get_user_installed_apps: {}
  get_app_installs_for_user: {}
  delete_user_app_install_by_id: null
  revoke_user_installed_app: null
  get_user_app_sessions: {}
  revoke_user_app_session: null
  list_personal_access_token: {}
  delete_personal_access_token: null
  list_tenants: {}
  get_tenant: {}
  update_tenant: {}
  get_app_installs_for_tenant: {}
  create_tenant_app_install: {}
  delete_tenant_app_install_by_id: null
  update_tenant_app_install_secret: {}
  get_broker_connection_integrations: {}
  create_broker_connection_integration: {}
  delete_broker_connection_integration: null
  list_broker_deployments_for_tenant: {}
  list_connection_contexts: {}
  delete_broker_context: null
  get_connection_context: {}
  update_broker_context: {}
  update_broker_context_integration: {}
  delete_broker_context_integration: null
  list_broker_deployments: {}
  create_broker_deployment: {}
  delete_broker_deployment: null
  update_broker_deployment: {}
  delete_broker_connections: null
  list_broker_connections: {}
  create_broker_connection: {}
  delete_broker_connection: null
  get_broker_connection: {}
  update_broker_connection: {}
  list_broker_orgs_for_bulk_migration: {}
  create_broker_orgs_for_bulk_migration: {}
  list_deployment_contexts: {}
  create_broker_context: {}
  list_deployment_credentials: {}
  create_deployment_credential: {}
  delete_deployment_credential: null
  get_deployment_credential: {}
  update_deployment_credential: {}
  list_assets_tenant: {}
  update_assets_bulk_tenant: null
  get_filter_fields_tenant: {}
  get_filter_values_tenant: {}
  get_group_fields_tenant: {}
  get_group_values_tenant: {}
  get_asset_id_by_key_tenant: {}
  get_asset_by_key_tenant: {}
  create_asset_search_tenant: null
  get_asset_search_results_tenant: {}
  get_asset_tenant: {}
  update_asset_tenant: {}
  list_asset_projects_tenant: {}
  list_asset_targets_tenant: {}
  get_tenant_memberships: {}
  delete_tenant_membership: null
  update_tenant_membership: null
  list_models: {}
  get_model: {}
  list_tenant_roles: {}
  create_tenant_role: {}
  delete_tenant_role: null
  get_tenant_role: {}
  update_tenant_role: {}
  api_get: null
  api_head:
    status: 200
    headers: {}
  api_put: null
  api_delete: null
  api_post: null
  api_patch: null
  api_download: null
```
