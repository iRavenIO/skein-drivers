"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class Snyk(Driver):
    """Snyk API, version REST.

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
    """

    server: ClassVar[str] = "https://api.snyk.io/rest"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "get_custom_base_images": {
            "method": "GET",
            "path": "/custom_base_images",
            "params": {
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "project_id": "query project_id",
                "org_id": "query org_id",
                "group_id": "query group_id",
                "repository": "query repository",
                "tag": "query tag",
                "include_in_recommendations": "query include_in_recommendations",
                "sort_by": "query sort_by",
                "sort_direction": "query sort_direction",
            },
        },
        "create_custom_base_image": {
            "method": "POST",
            "path": "/custom_base_images",
            "body": "application/vnd.api+json",
        },
        "delete_custom_base_image": {
            "method": "DELETE",
            "path": "/custom_base_images/{custombaseimage_id}",
            "params": {"custombaseimage_id": "path custombaseimage_id"},
        },
        "get_custom_base_image": {
            "method": "GET",
            "path": "/custom_base_images/{custombaseimage_id}",
            "params": {"custombaseimage_id": "path custombaseimage_id"},
        },
        "update_custom_base_image": {
            "method": "PATCH",
            "path": "/custom_base_images/{custombaseimage_id}",
            "params": {"custombaseimage_id": "path custombaseimage_id"},
            "body": "application/vnd.api+json",
        },
        "list_groups": {
            "method": "GET",
            "path": "/groups",
            "params": {
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "get_group": {
            "method": "GET",
            "path": "/groups/{group_id}",
            "params": {"group_id": "path group_id"},
        },
        "get_app_installs_for_group": {
            "method": "GET",
            "path": "/groups/{group_id}/apps/installs",
            "params": {
                "group_id": "path group_id",
                "expand": "query.csv expand",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_group_app_install": {
            "method": "POST",
            "path": "/groups/{group_id}/apps/installs",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "delete_group_app_install_by_id": {
            "method": "DELETE",
            "path": "/groups/{group_id}/apps/installs/{install_id}",
            "params": {"group_id": "path group_id", "install_id": "path install_id"},
        },
        "update_group_app_install_secret": {
            "method": "POST",
            "path": "/groups/{group_id}/apps/installs/{install_id}/secrets",
            "params": {"group_id": "path group_id", "install_id": "path install_id"},
            "body": "application/vnd.api+json",
        },
        "delete_aliases_in_group": {
            "method": "DELETE",
            "path": "/groups/{group_id}/assets/repository/aliases",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "list_repository_aliases_in_group": {
            "method": "GET",
            "path": "/groups/{group_id}/assets/repository/aliases",
            "params": {
                "group_id": "path group_id",
                "url": "query url",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "create_alias_in_group": {
            "method": "POST",
            "path": "/groups/{group_id}/assets/repository/aliases",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "list_assets": {
            "method": "POST",
            "path": "/groups/{group_id}/assets/search",
            "params": {"group_id": "path group_id"},
            "body": "application/json",
        },
        "get_asset": {
            "method": "GET",
            "path": "/groups/{group_id}/assets/{asset_id}",
            "params": {"group_id": "path group_id", "asset_id": "path asset_id"},
        },
        "update_asset": {
            "method": "PATCH",
            "path": "/groups/{group_id}/assets/{asset_id}",
            "params": {"group_id": "path group_id", "asset_id": "path asset_id"},
            "body": "application/vnd.api+json",
        },
        "list_related_assets": {
            "method": "GET",
            "path": "/groups/{group_id}/assets/{asset_id}/relationships/assets",
            "params": {
                "group_id": "path group_id",
                "asset_id": "path asset_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "type": "query type",
            },
        },
        "list_asset_projects": {
            "method": "GET",
            "path": "/groups/{group_id}/assets/{asset_id}/relationships/projects",
            "params": {
                "group_id": "path group_id",
                "asset_id": "path asset_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "list_group_audit_logs": {
            "method": "GET",
            "path": "/groups/{group_id}/audit_logs/search",
            "params": {
                "group_id": "path group_id",
                "cursor": "query cursor",
                "from_": "query from",
                "to": "query to",
                "size": "query size",
                "sort_order": "query sort_order",
                "user_id": "query user_id",
                "project_id": "query project_id",
                "events": "query events",
                "exclude_events": "query exclude_events",
            },
        },
        "create_group_export": {
            "method": "POST",
            "path": "/groups/{group_id}/export",
            "params": {
                "group_id": "path group_id",
                "include_deleted": "query include_deleted",
                "include_deactivated": "query include_deactivated",
            },
            "body": "application/vnd.api+json",
        },
        "get_group_export": {
            "method": "GET",
            "path": "/groups/{group_id}/export/{export_id}",
            "params": {"group_id": "path group_id", "export_id": "path export_id"},
        },
        "list_assets_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets",
            "params": {
                "group_id": "path group_id",
                "filter": "query filter",
                "sort": "query sort",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "fields": "query.deep fields",
                "meta_count": "query meta_count",
            },
        },
        "update_assets_bulk_group": {
            "method": "PATCH",
            "path": "/groups/{group_id}/inventory/assets",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "get_filter_fields_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets/filters",
            "params": {
                "group_id": "path group_id",
                "asset_types": "query asset_types",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "get_filter_values_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets/filters/{filter_id}/values",
            "params": {
                "group_id": "path group_id",
                "filter_id": "path filter_id",
                "q": "query q",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "keys_only": "query keys_only",
                "key": "query key",
            },
        },
        "get_group_fields_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets/groups",
            "params": {
                "group_id": "path group_id",
                "asset_types": "query asset_types",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "get_group_values_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets/groups/{group_field_id}/values",
            "params": {
                "group_id": "path group_id",
                "group_field_id": "path group_field_id",
                "asset_types": "query asset_types",
                "filter": "query filter",
                "sort": "query sort",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "meta_fields": "query.csv meta_fields",
                "aggregate": "query.deep aggregate",
            },
        },
        "get_asset_id_by_key_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets/id",
            "params": {
                "group_id": "path group_id",
                "type": "query type",
                "key": "query key",
                "subtype": "query subtype",
            },
        },
        "get_asset_by_key_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets/lookup",
            "params": {
                "group_id": "path group_id",
                "type": "query type",
                "key": "query key",
                "subtype": "query subtype",
                "fields": "query.deep fields",
            },
        },
        "create_asset_search_group": {
            "method": "POST",
            "path": "/groups/{group_id}/inventory/assets/searches",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "get_asset_search_results_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets/searches/{search_id}/results",
            "params": {
                "group_id": "path group_id",
                "search_id": "path search_id",
                "sort": "query sort",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "fields": "query.deep fields",
            },
        },
        "get_asset_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets/{asset_id}",
            "params": {
                "group_id": "path group_id",
                "asset_id": "path asset_id",
                "fields": "query.deep fields",
            },
        },
        "update_asset_group": {
            "method": "PATCH",
            "path": "/groups/{group_id}/inventory/assets/{asset_id}",
            "params": {"group_id": "path group_id", "asset_id": "path asset_id"},
            "body": "application/vnd.api+json",
        },
        "list_asset_projects_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets/{asset_id}/relationships/projects",
            "params": {
                "group_id": "path group_id",
                "asset_id": "path asset_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "canonical": "query canonical",
                "target_id": "query target_id",
                "sort": "query sort",
            },
        },
        "list_asset_targets_group": {
            "method": "GET",
            "path": "/groups/{group_id}/inventory/assets/{asset_id}/relationships/targets",
            "params": {
                "group_id": "path group_id",
                "asset_id": "path asset_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "list_group_issues": {
            "method": "GET",
            "path": "/groups/{group_id}/issues",
            "params": {
                "group_id": "path group_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "scan_item_id": "query scan_item.id",
                "scan_item_type": "query scan_item.type",
                "type": "query type",
                "updated_before": "query updated_before",
                "updated_after": "query updated_after",
                "created_before": "query created_before",
                "created_after": "query created_after",
                "source_types": "query.csv source_types",
                "project_status": "query project_status",
                "effective_severity_level": "query.csv effective_severity_level",
                "status": "query.csv status",
                "ignored": "query ignored",
                "include_code_flows": "query include_code_flows",
            },
        },
        "get_group_issue_by_issue_id": {
            "method": "GET",
            "path": "/groups/{group_id}/issues/{issue_id}",
            "params": {
                "group_id": "path group_id",
                "issue_id": "path issue_id",
                "include_code_flows": "query include_code_flows",
            },
        },
        "get_group_export_job_status": {
            "method": "GET",
            "path": "/groups/{group_id}/jobs/export/{export_id}",
            "params": {"group_id": "path group_id", "export_id": "path export_id"},
        },
        "list_group_memberships": {
            "method": "GET",
            "path": "/groups/{group_id}/memberships",
            "params": {
                "group_id": "path group_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "sort_by": "query sort_by",
                "sort_order": "query sort_order",
                "email": "query email",
                "user_id": "query user_id",
                "username": "query username",
                "role_name": "query role_name",
                "include_group_membership_count": "query include_group_membership_count",
            },
        },
        "create_group_membership": {
            "method": "POST",
            "path": "/groups/{group_id}/memberships",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "delete_group_membership": {
            "method": "DELETE",
            "path": "/groups/{group_id}/memberships/{membership_id}",
            "params": {
                "group_id": "path group_id",
                "membership_id": "path membership_id",
                "cascade": "query cascade",
            },
        },
        "update_group_user_membership": {
            "method": "PATCH",
            "path": "/groups/{group_id}/memberships/{membership_id}",
            "params": {"group_id": "path group_id", "membership_id": "path membership_id"},
            "body": "application/vnd.api+json",
        },
        "list_group_user_org_memberships": {
            "method": "GET",
            "path": "/groups/{group_id}/org_memberships",
            "params": {
                "group_id": "path group_id",
                "user_id": "query user_id",
                "org_name": "query org_name",
                "role_name": "query role_name",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "list_orgs_in_group": {
            "method": "GET",
            "path": "/groups/{group_id}/orgs",
            "params": {
                "group_id": "path group_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "name": "query name",
                "slug": "query slug",
                "expand": "query expand",
            },
        },
        "list_group_policies": {
            "method": "GET",
            "path": "/groups/{group_id}/policies",
            "params": {
                "group_id": "path group_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_group_policy": {
            "method": "POST",
            "path": "/groups/{group_id}/policies",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "delete_group_policy": {
            "method": "DELETE",
            "path": "/groups/{group_id}/policies/{policy_id}",
            "params": {"group_id": "path group_id", "policy_id": "path policy_id"},
        },
        "update_group_policy": {
            "method": "PATCH",
            "path": "/groups/{group_id}/policies/{policy_id}",
            "params": {"group_id": "path group_id", "policy_id": "path policy_id"},
            "body": "application/vnd.api+json",
        },
        "delete_assignments": {
            "method": "DELETE",
            "path": "/groups/{group_id}/rule_extensions/assignments",
            "params": {
                "group_id": "path group_id",
                "id": "query.csv id",
                "rule_extension_id": "query rule_extension_id",
            },
        },
        "list_assignments": {
            "method": "GET",
            "path": "/groups/{group_id}/rule_extensions/assignments",
            "params": {
                "group_id": "path group_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "rule_extension_id": "query.csv rule_extension_id",
                "org_id": "query org_id",
                "group_id_query": "query group_id",
            },
        },
        "create_assignments": {
            "method": "POST",
            "path": "/groups/{group_id}/rule_extensions/assignments",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "list_sast_rule_extensions_by_group": {
            "method": "GET",
            "path": "/groups/{group_id}/sast/rule_extensions",
            "params": {
                "group_id": "path group_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_sast_rule_extension": {
            "method": "POST",
            "path": "/groups/{group_id}/sast/rule_extensions",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "create_sast_impact_test": {
            "method": "POST",
            "path": "/groups/{group_id}/sast/rule_extensions/tests",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "get_sast_impact_test_status": {
            "method": "GET",
            "path": "/groups/{group_id}/sast/rule_extensions/tests/{test_id}",
            "params": {"group_id": "path group_id", "test_id": "path test_id"},
        },
        "get_sast_impact_test_result": {
            "method": "GET",
            "path": "/groups/{group_id}/sast/rule_extensions/tests/{test_id}/results",
            "params": {"group_id": "path group_id", "test_id": "path test_id"},
        },
        "delete_sast_rule_extension": {
            "method": "DELETE",
            "path": "/groups/{group_id}/sast/rule_extensions/{rule_extension_id}",
            "params": {"group_id": "path group_id", "rule_extension_id": "path rule_extension_id"},
        },
        "get_sast_rule_extension": {
            "method": "GET",
            "path": "/groups/{group_id}/sast/rule_extensions/{rule_extension_id}",
            "params": {"group_id": "path group_id", "rule_extension_id": "path rule_extension_id"},
        },
        "update_sast_rule_extension": {
            "method": "PATCH",
            "path": "/groups/{group_id}/sast/rule_extensions/{rule_extension_id}",
            "params": {"group_id": "path group_id", "rule_extension_id": "path rule_extension_id"},
            "body": "application/vnd.api+json",
        },
        "list_secrets_rule_extensions": {
            "method": "GET",
            "path": "/groups/{group_id}/secrets/rule_extensions",
            "params": {
                "group_id": "path group_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_secrets_rule_extension": {
            "method": "POST",
            "path": "/groups/{group_id}/secrets/rule_extensions",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "delete_secrets_rule_extension": {
            "method": "DELETE",
            "path": "/groups/{group_id}/secrets/rule_extensions/{rule_extension_id}",
            "params": {"group_id": "path group_id", "rule_extension_id": "path rule_extension_id"},
        },
        "get_secrets_rule_extension": {
            "method": "GET",
            "path": "/groups/{group_id}/secrets/rule_extensions/{rule_extension_id}",
            "params": {"group_id": "path group_id", "rule_extension_id": "path rule_extension_id"},
        },
        "update_secrets_rule_extension": {
            "method": "PATCH",
            "path": "/groups/{group_id}/secrets/rule_extensions/{rule_extension_id}",
            "params": {"group_id": "path group_id", "rule_extension_id": "path rule_extension_id"},
            "body": "application/vnd.api+json",
        },
        "get_many_group_service_account": {
            "method": "GET",
            "path": "/groups/{group_id}/service_accounts",
            "params": {
                "group_id": "path group_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_group_service_account": {
            "method": "POST",
            "path": "/groups/{group_id}/service_accounts",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "delete_one_group_service_account": {
            "method": "DELETE",
            "path": "/groups/{group_id}/service_accounts/{serviceaccount_id}",
            "params": {"group_id": "path group_id", "serviceaccount_id": "path serviceaccount_id"},
        },
        "get_one_group_service_account": {
            "method": "GET",
            "path": "/groups/{group_id}/service_accounts/{serviceaccount_id}",
            "params": {"group_id": "path group_id", "serviceaccount_id": "path serviceaccount_id"},
        },
        "update_group_service_account": {
            "method": "PATCH",
            "path": "/groups/{group_id}/service_accounts/{serviceaccount_id}",
            "params": {"group_id": "path group_id", "serviceaccount_id": "path serviceaccount_id"},
            "body": "application/vnd.api+json",
        },
        "update_service_account_secret": {
            "method": "POST",
            "path": "/groups/{group_id}/service_accounts/{serviceaccount_id}/secrets",
            "params": {"group_id": "path group_id", "serviceaccount_id": "path serviceaccount_id"},
            "body": "application/vnd.api+json",
        },
        "get_iac_settings_for_group": {
            "method": "GET",
            "path": "/groups/{group_id}/settings/iac",
            "params": {"group_id": "path group_id"},
        },
        "update_iac_settings_for_group": {
            "method": "PATCH",
            "path": "/groups/{group_id}/settings/iac",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "delete_opensource_broker_setting_for_group": {
            "method": "DELETE",
            "path": "/groups/{group_id}/settings/opensource/broker",
            "params": {"group_id": "path group_id"},
        },
        "get_opensource_broker_setting_for_group": {
            "method": "GET",
            "path": "/groups/{group_id}/settings/opensource/broker",
            "params": {"group_id": "path group_id"},
        },
        "enable_opensource_broker_for_group": {
            "method": "POST",
            "path": "/groups/{group_id}/settings/opensource/broker",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "delete_pull_request_template": {
            "method": "DELETE",
            "path": "/groups/{group_id}/settings/pull_request_template",
            "params": {"group_id": "path group_id"},
        },
        "get_pull_request_template": {
            "method": "GET",
            "path": "/groups/{group_id}/settings/pull_request_template",
            "params": {
                "group_id": "path group_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_or_update_pull_request_template": {
            "method": "POST",
            "path": "/groups/{group_id}/settings/pull_request_template",
            "params": {"group_id": "path group_id"},
            "body": "application/vnd.api+json",
        },
        "list_group_sso_connections": {
            "method": "GET",
            "path": "/groups/{group_id}/sso_connections",
            "params": {
                "group_id": "path group_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "list_group_sso_connection_users": {
            "method": "GET",
            "path": "/groups/{group_id}/sso_connections/{sso_id}/users",
            "params": {
                "group_id": "path group_id",
                "sso_id": "path sso_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "delete_user": {
            "method": "DELETE",
            "path": "/groups/{group_id}/sso_connections/{sso_id}/users/{user_id}",
            "params": {
                "group_id": "path group_id",
                "sso_id": "path sso_id",
                "user_id": "path user_id",
            },
        },
        "update_user": {
            "method": "PATCH",
            "path": "/groups/{group_id}/users/{id}",
            "params": {"group_id": "path group_id", "id": "path id"},
            "body": "application/vnd.api+json",
        },
        "list_learn_catalog": {
            "method": "GET",
            "path": "/learn/catalog",
            "params": {
                "content_source": "query content_source",
                "source": "query source",
                "cwes": "query.csv cwes",
                "cves": "query.csv cves",
                "rules": "query.csv rules",
                "ecosystem": "query ecosystem",
                "best_match": "query best_match",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "list_api_versions": {"method": "GET", "path": "/openapi"},
        "get_api_version": {
            "method": "GET",
            "path": "/openapi/{version}",
            "params": {"version": "path version"},
        },
        "list_orgs": {
            "method": "GET",
            "path": "/orgs",
            "params": {
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "group_id": "query group_id",
                "is_personal": "query is_personal",
                "slug": "query slug",
                "name": "query name",
                "expand": "query expand",
            },
        },
        "get_org": {
            "method": "GET",
            "path": "/orgs/{org_id}",
            "params": {"org_id": "path org_id", "expand": "query expand"},
        },
        "update_org": {
            "method": "PATCH",
            "path": "/orgs/{org_id}",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "get_ai_bom_job": {
            "method": "GET",
            "path": "/orgs/{org_id}/ai_bom_jobs/{job_id}",
            "params": {"org_id": "path org_id", "job_id": "path job_id"},
        },
        "create_ai_bom": {
            "method": "POST",
            "path": "/orgs/{org_id}/ai_boms",
            "params": {"org_id": "path org_id", "enriched": "query enriched"},
            "body": "application/vnd.api+json",
        },
        "create_and_upload_ai_bom": {
            "method": "POST",
            "path": "/orgs/{org_id}/ai_boms/upload",
            "params": {"org_id": "path org_id", "enriched": "query enriched"},
            "body": "application/vnd.api+json",
        },
        "get_ai_bom": {
            "method": "GET",
            "path": "/orgs/{org_id}/ai_boms/{ai_bom_id}",
            "params": {"org_id": "path org_id", "ai_bom_id": "path ai_bom_id"},
        },
        "get_app_bots": {
            "method": "GET",
            "path": "/orgs/{org_id}/app_bots",
            "params": {
                "org_id": "path org_id",
                "expand": "query.csv expand",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "delete_app_bot": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/app_bots/{bot_id}",
            "params": {"org_id": "path org_id", "bot_id": "path bot_id"},
        },
        "get_apps": {
            "method": "GET",
            "path": "/orgs/{org_id}/apps",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_app": {
            "method": "POST",
            "path": "/orgs/{org_id}/apps",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "get_org_apps": {
            "method": "GET",
            "path": "/orgs/{org_id}/apps/creations",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_org_app": {
            "method": "POST",
            "path": "/orgs/{org_id}/apps/creations",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_app_by_id": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/apps/creations/{app_id}",
            "params": {"org_id": "path org_id", "app_id": "path app_id"},
        },
        "get_app_by_id": {
            "method": "GET",
            "path": "/orgs/{org_id}/apps/creations/{app_id}",
            "params": {"org_id": "path org_id", "app_id": "path app_id"},
        },
        "update_app_creation_by_id": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/apps/creations/{app_id}",
            "params": {"org_id": "path org_id", "app_id": "path app_id"},
            "body": "application/vnd.api+json",
        },
        "manage_app_creation_secret": {
            "method": "POST",
            "path": "/orgs/{org_id}/apps/creations/{app_id}/secrets",
            "params": {"org_id": "path org_id", "app_id": "path app_id"},
            "body": "application/vnd.api+json",
        },
        "get_app_installs_for_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/apps/installs",
            "params": {
                "org_id": "path org_id",
                "expand": "query.csv expand",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_org_app_install": {
            "method": "POST",
            "path": "/orgs/{org_id}/apps/installs",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_app_org_install_by_id": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/apps/installs/{install_id}",
            "params": {"org_id": "path org_id", "install_id": "path install_id"},
        },
        "update_org_app_install_secret": {
            "method": "POST",
            "path": "/orgs/{org_id}/apps/installs/{install_id}/secrets",
            "params": {"org_id": "path org_id", "install_id": "path install_id"},
            "body": "application/vnd.api+json",
        },
        "delete_app": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/apps/{client_id}",
            "params": {"org_id": "path org_id", "client_id": "path client_id"},
        },
        "get_app": {
            "method": "GET",
            "path": "/orgs/{org_id}/apps/{client_id}",
            "params": {"org_id": "path org_id", "client_id": "path client_id"},
        },
        "update_app": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/apps/{client_id}",
            "params": {"org_id": "path org_id", "client_id": "path client_id"},
            "body": "application/vnd.api+json",
        },
        "manage_secrets": {
            "method": "POST",
            "path": "/orgs/{org_id}/apps/{client_id}/secrets",
            "params": {"org_id": "path org_id", "client_id": "path client_id"},
            "body": "application/vnd.api+json",
        },
        "delete_aliases_in_org": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/assets/repository/aliases",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "list_repository_aliases_in_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/assets/repository/aliases",
            "params": {
                "org_id": "path org_id",
                "url": "query url",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "create_alias_in_org": {
            "method": "POST",
            "path": "/orgs/{org_id}/assets/repository/aliases",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "list_org_audit_logs": {
            "method": "GET",
            "path": "/orgs/{org_id}/audit_logs/search",
            "params": {
                "org_id": "path org_id",
                "cursor": "query cursor",
                "from_": "query from",
                "to": "query to",
                "size": "query size",
                "sort_order": "query sort_order",
                "user_id": "query user_id",
                "project_id": "query project_id",
                "events": "query events",
                "exclude_events": "query exclude_events",
            },
        },
        "list_broker_connections_for_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/brokers/connections",
            "params": {
                "org_id": "path org_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "list_environments": {
            "method": "GET",
            "path": "/orgs/{org_id}/cloud/environments",
            "params": {
                "org_id": "path org_id",
                "created_after": "query created_after",
                "created_before": "query created_before",
                "updated_after": "query updated_after",
                "updated_before": "query updated_before",
                "name": "query name",
                "kind": "query kind",
                "status": "query status",
                "id": "query id",
                "project_id": "query project_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_environment": {
            "method": "POST",
            "path": "/orgs/{org_id}/cloud/environments",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_environment": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/cloud/environments/{environment_id}",
            "params": {"org_id": "path org_id", "environment_id": "path environment_id"},
        },
        "update_environment": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/cloud/environments/{environment_id}",
            "params": {"org_id": "path org_id", "environment_id": "path environment_id"},
            "body": "application/vnd.api+json",
        },
        "get_permissions": {
            "method": "POST",
            "path": "/orgs/{org_id}/cloud/permissions",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "list_resources": {
            "method": "GET",
            "path": "/orgs/{org_id}/cloud/resources",
            "params": {
                "org_id": "path org_id",
                "environment_id": "query.csv environment_id",
                "resource_type": "query.csv resource_type",
                "resource_id": "query.csv resource_id",
                "native_id": "query.csv native_id",
                "id": "query.csv id",
                "platform": "query.csv platform",
                "name": "query.csv name",
                "kind": "query.csv kind",
                "location": "query.csv location",
                "removed": "query.csv removed",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "list_scan": {
            "method": "GET",
            "path": "/orgs/{org_id}/cloud/scans",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_scan": {
            "method": "POST",
            "path": "/orgs/{org_id}/cloud/scans",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "get_scan": {
            "method": "GET",
            "path": "/orgs/{org_id}/cloud/scans/{scan_id}",
            "params": {"org_id": "path org_id", "scan_id": "path scan_id"},
        },
        "get_collections": {
            "method": "GET",
            "path": "/orgs/{org_id}/collections",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "sort": "query sort",
                "direction": "query direction",
                "name": "query name",
                "is_generated": "query is_generated",
            },
        },
        "create_collection": {
            "method": "POST",
            "path": "/orgs/{org_id}/collections",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_collection": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/collections/{collection_id}",
            "params": {"org_id": "path org_id", "collection_id": "path collection_id"},
        },
        "get_collection": {
            "method": "GET",
            "path": "/orgs/{org_id}/collections/{collection_id}",
            "params": {"org_id": "path org_id", "collection_id": "path collection_id"},
        },
        "update_collection": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/collections/{collection_id}",
            "params": {"org_id": "path org_id", "collection_id": "path collection_id"},
            "body": "application/vnd.api+json",
        },
        "delete_projects_collection": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/collections/{collection_id}/relationships/projects",
            "params": {"org_id": "path org_id", "collection_id": "path collection_id"},
            "body": "application/vnd.api+json",
        },
        "get_projects_of_collection": {
            "method": "GET",
            "path": "/orgs/{org_id}/collections/{collection_id}/relationships/projects",
            "params": {
                "org_id": "path org_id",
                "collection_id": "path collection_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "sort": "query sort",
                "direction": "query direction",
                "target_id": "query target_id",
                "show": "query show",
                "integration": "query integration",
            },
        },
        "update_collection_with_projects": {
            "method": "POST",
            "path": "/orgs/{org_id}/collections/{collection_id}/relationships/projects",
            "params": {"org_id": "path org_id", "collection_id": "path collection_id"},
            "body": "application/vnd.api+json",
        },
        "list_container_image": {
            "method": "GET",
            "path": "/orgs/{org_id}/container_images",
            "params": {
                "org_id": "path org_id",
                "image_ids": "query.csv image_ids",
                "platform": "query platform",
                "names": "query.csv names",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "get_container_image": {
            "method": "GET",
            "path": "/orgs/{org_id}/container_images/{image_id}",
            "params": {"org_id": "path org_id", "image_id": "path image_id"},
        },
        "list_image_target_refs": {
            "method": "GET",
            "path": "/orgs/{org_id}/container_images/{image_id}/relationships/image_target_refs",
            "params": {
                "org_id": "path org_id",
                "image_id": "path image_id",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "delete_container_registry_import_policy": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/container_import/{integration_id}/policy",
            "params": {"org_id": "path org_id", "integration_id": "path integration_id"},
        },
        "get_container_registry_import_policy": {
            "method": "GET",
            "path": "/orgs/{org_id}/container_import/{integration_id}/policy",
            "params": {"org_id": "path org_id", "integration_id": "path integration_id"},
        },
        "update_container_registry_import_policy": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/container_import/{integration_id}/policy",
            "params": {"org_id": "path org_id", "integration_id": "path integration_id"},
            "body": "application/vnd.api+json",
        },
        "create_container_registry_import_policy": {
            "method": "POST",
            "path": "/orgs/{org_id}/container_import/{integration_id}/policy",
            "params": {"org_id": "path org_id", "integration_id": "path integration_id"},
            "body": "application/vnd.api+json",
        },
        "create_container_registry_import_policy_dry_run": {
            "method": "POST",
            "path": "/orgs/{org_id}/container_import/{integration_id}/policy/dry_run",
            "params": {"org_id": "path org_id", "integration_id": "path integration_id"},
            "body": "application/vnd.api+json",
        },
        "get_dry_run_job": {
            "method": "GET",
            "path": "/orgs/{org_id}/container_import/{integration_id}/policy/dry_run/{job_id}",
            "params": {
                "org_id": "path org_id",
                "integration_id": "path integration_id",
                "job_id": "path job_id",
            },
        },
        "get_findings_document_job": {
            "method": "GET",
            "path": "/orgs/{org_id}/document_jobs/{job_id}",
            "params": {
                "org_id": "path org_id",
                "job_id": "path job_id",
                "snyk_request_id": "header snyk-request-id",
                "snyk_interaction_id": "header snyk-interaction-id",
            },
        },
        "get_document": {
            "method": "GET",
            "path": "/orgs/{org_id}/documents/{document_id}",
            "params": {
                "org_id": "path org_id",
                "document_id": "path document_id",
                "snyk_request_id": "header snyk-request-id",
                "snyk_interaction_id": "header snyk-interaction-id",
            },
        },
        "get_package": {
            "method": "GET",
            "path": "/orgs/{org_id}/ecosystems/{ecosystem}/packages/{package_name}",
            "params": {
                "org_id": "path org_id",
                "ecosystem": "path ecosystem",
                "package_name": "path package_name",
            },
        },
        "get_package_version": {
            "method": "GET",
            "path": "/orgs/{org_id}/ecosystems/{ecosystem}/packages/{package_name}/versions/{package_version}",
            "params": {
                "org_id": "path org_id",
                "ecosystem": "path ecosystem",
                "package_name": "path package_name",
                "package_version": "path package_version",
            },
        },
        "create_export": {
            "method": "POST",
            "path": "/orgs/{org_id}/export",
            "params": {
                "org_id": "path org_id",
                "include_deleted": "query include_deleted",
                "include_deactivated": "query include_deactivated",
            },
            "body": "application/vnd.api+json",
        },
        "get_export": {
            "method": "GET",
            "path": "/orgs/{org_id}/export/{export_id}",
            "params": {"org_id": "path org_id", "export_id": "path export_id"},
        },
        "create_test_findings_doc": {
            "method": "POST",
            "path": "/orgs/{org_id}/findings/documents",
            "params": {
                "org_id": "path org_id",
                "snyk_request_id": "header snyk-request-id",
                "snyk_interaction_id": "header snyk-interaction-id",
            },
            "body": "application/vnd.api+json",
        },
        "list_assets_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets",
            "params": {
                "org_id": "path org_id",
                "filter": "query filter",
                "sort": "query sort",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "fields": "query.deep fields",
                "meta_count": "query meta_count",
            },
        },
        "update_assets_bulk_org": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/inventory/assets",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "get_filter_fields_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets/filters",
            "params": {
                "org_id": "path org_id",
                "asset_types": "query asset_types",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "get_filter_values_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets/filters/{filter_id}/values",
            "params": {
                "org_id": "path org_id",
                "filter_id": "path filter_id",
                "q": "query q",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "keys_only": "query keys_only",
                "key": "query key",
            },
        },
        "get_group_fields_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets/groups",
            "params": {
                "org_id": "path org_id",
                "asset_types": "query asset_types",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "get_group_values_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets/groups/{group_field_id}/values",
            "params": {
                "org_id": "path org_id",
                "group_field_id": "path group_field_id",
                "asset_types": "query asset_types",
                "filter": "query filter",
                "sort": "query sort",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "meta_fields": "query.csv meta_fields",
                "aggregate": "query.deep aggregate",
            },
        },
        "get_asset_id_by_key_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets/id",
            "params": {
                "org_id": "path org_id",
                "type": "query type",
                "key": "query key",
                "subtype": "query subtype",
            },
        },
        "get_asset_by_key_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets/lookup",
            "params": {
                "org_id": "path org_id",
                "type": "query type",
                "key": "query key",
                "subtype": "query subtype",
                "fields": "query.deep fields",
            },
        },
        "create_asset_search_org": {
            "method": "POST",
            "path": "/orgs/{org_id}/inventory/assets/searches",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "get_asset_search_results_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets/searches/{search_id}/results",
            "params": {
                "org_id": "path org_id",
                "search_id": "path search_id",
                "sort": "query sort",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "fields": "query.deep fields",
            },
        },
        "get_asset_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets/{asset_id}",
            "params": {
                "org_id": "path org_id",
                "asset_id": "path asset_id",
                "fields": "query.deep fields",
            },
        },
        "update_asset_org": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/inventory/assets/{asset_id}",
            "params": {"org_id": "path org_id", "asset_id": "path asset_id"},
            "body": "application/vnd.api+json",
        },
        "list_asset_projects_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets/{asset_id}/relationships/projects",
            "params": {
                "org_id": "path org_id",
                "asset_id": "path asset_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "canonical": "query canonical",
                "target_id": "query target_id",
                "sort": "query sort",
            },
        },
        "list_asset_targets_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/inventory/assets/{asset_id}/relationships/targets",
            "params": {
                "org_id": "path org_id",
                "asset_id": "path asset_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "list_org_invitation": {
            "method": "GET",
            "path": "/orgs/{org_id}/invites",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_org_invitation": {
            "method": "POST",
            "path": "/orgs/{org_id}/invites",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_org_invitation": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/invites/{invite_id}",
            "params": {"org_id": "path org_id", "invite_id": "path invite_id"},
        },
        "list_org_issues": {
            "method": "GET",
            "path": "/orgs/{org_id}/issues",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "scan_item_id": "query scan_item.id",
                "scan_item_type": "query scan_item.type",
                "type": "query type",
                "updated_before": "query updated_before",
                "updated_after": "query updated_after",
                "created_before": "query created_before",
                "created_after": "query created_after",
                "source_types": "query.csv source_types",
                "project_status": "query project_status",
                "effective_severity_level": "query.csv effective_severity_level",
                "status": "query.csv status",
                "ignored": "query ignored",
                "include_code_flows": "query include_code_flows",
            },
        },
        "get_org_issue_by_issue_id": {
            "method": "GET",
            "path": "/orgs/{org_id}/issues/{issue_id}",
            "params": {
                "org_id": "path org_id",
                "issue_id": "path issue_id",
                "include_code_flows": "query include_code_flows",
            },
        },
        "get_export_job_status": {
            "method": "GET",
            "path": "/orgs/{org_id}/jobs/export/{export_id}",
            "params": {"org_id": "path org_id", "export_id": "path export_id"},
        },
        "delete_org_assignments": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/learn/assignments",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "list_org_assignments": {
            "method": "GET",
            "path": "/orgs/{org_id}/learn/assignments",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "update_org_assignments": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/learn/assignments",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "create_org_assignments": {
            "method": "POST",
            "path": "/orgs/{org_id}/learn/assignments",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_org_assignments_bulk": {
            "method": "POST",
            "path": "/orgs/{org_id}/learn/assignments/bulk_delete",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "get_catalog_progress": {
            "method": "GET",
            "path": "/orgs/{org_id}/learn/progress/catalog",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "type": "query type",
                "title": "query title",
                "cwes": "query cwes",
                "cves": "query cves",
            },
        },
        "get_users_progress": {
            "method": "GET",
            "path": "/orgs/{org_id}/learn/progress/users",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "type": "query type",
                "title": "query title",
                "titles": "query titles",
                "status": "query status",
                "emails": "query.csv emails",
                "completion_interval": "query completion_interval",
            },
        },
        "list_org_memberships": {
            "method": "GET",
            "path": "/orgs/{org_id}/memberships",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "sort_by": "query sort_by",
                "sort_order": "query sort_order",
                "email": "query email",
                "user_id": "query user_id",
                "username": "query username",
                "role_name": "query role_name",
            },
        },
        "create_org_membership": {
            "method": "POST",
            "path": "/orgs/{org_id}/memberships",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_org_membership": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/memberships/{membership_id}",
            "params": {"org_id": "path org_id", "membership_id": "path membership_id"},
        },
        "update_org_membership": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/memberships/{membership_id}",
            "params": {"org_id": "path org_id", "membership_id": "path membership_id"},
            "body": "application/vnd.api+json",
        },
        "list_issues_for_many_purls": {
            "method": "POST",
            "path": "/orgs/{org_id}/packages/issues",
            "params": {"org_id": "path org_id", "ignore_case": "query ignore_case"},
            "body": "application/vnd.api+json",
        },
        "get_issues_per_purl": {
            "method": "GET",
            "path": "/orgs/{org_id}/packages/{purl}/issues",
            "params": {
                "org_id": "path org_id",
                "purl": "path purl",
                "offset": "query offset",
                "limit": "query limit",
                "ignore_case": "query ignore_case",
            },
        },
        "get_org_policies": {
            "method": "GET",
            "path": "/orgs/{org_id}/policies",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "search": "query search",
                "order_by": "query order_by",
                "order_direction": "query order_direction",
                "review": "query.csv review",
                "expires_before": "query expires_before",
                "expires_after": "query expires_after",
                "expires_never": "query expires_never",
            },
        },
        "create_org_policy": {
            "method": "POST",
            "path": "/orgs/{org_id}/policies",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_org_policy": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/policies/{policy_id}",
            "params": {"org_id": "path org_id", "policy_id": "path policy_id"},
        },
        "get_org_policy": {
            "method": "GET",
            "path": "/orgs/{org_id}/policies/{policy_id}",
            "params": {"org_id": "path org_id", "policy_id": "path policy_id"},
        },
        "update_org_policy": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/policies/{policy_id}",
            "params": {"org_id": "path org_id", "policy_id": "path policy_id"},
            "body": "application/vnd.api+json",
        },
        "get_org_policy_events": {
            "method": "GET",
            "path": "/orgs/{org_id}/policies/{policy_id}/events",
            "params": {
                "org_id": "path org_id",
                "policy_id": "path policy_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "list_org_projects": {
            "method": "GET",
            "path": "/orgs/{org_id}/projects",
            "params": {
                "org_id": "path org_id",
                "target_id": "query target_id",
                "target_reference": "query target_reference",
                "target_file": "query target_file",
                "target_runtime": "query target_runtime",
                "meta_count": "query meta_count",
                "ids": "query.csv ids",
                "names": "query.csv names",
                "names_start_with": "query.csv names_start_with",
                "origins": "query.csv origins",
                "types": "query.csv types",
                "expand": "query.csv expand",
                "meta_latest_issue_counts": "query meta.latest_issue_counts",
                "meta_latest_dependency_total": "query meta.latest_dependency_total",
                "cli_monitored_before": "query cli_monitored_before",
                "cli_monitored_after": "query cli_monitored_after",
                "importing_user_public_id": "query.csv importing_user_public_id",
                "tags": "query.csv tags",
                "business_criticality": "query.csv business_criticality",
                "environment": "query.csv environment",
                "lifecycle": "query.csv lifecycle",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "delete_org_projects": {
            "method": "POST",
            "path": "/orgs/{org_id}/projects/bulk-delete",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_org_project": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/projects/{project_id}",
            "params": {"org_id": "path org_id", "project_id": "path project_id"},
        },
        "get_org_project": {
            "method": "GET",
            "path": "/orgs/{org_id}/projects/{project_id}",
            "params": {
                "org_id": "path org_id",
                "project_id": "path project_id",
                "expand": "query.csv expand",
                "meta_latest_issue_counts": "query meta.latest_issue_counts",
                "meta_latest_dependency_total": "query meta.latest_dependency_total",
            },
        },
        "update_org_project": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/projects/{project_id}",
            "params": {
                "org_id": "path org_id",
                "project_id": "path project_id",
                "expand": "query.csv expand",
            },
            "body": "application/vnd.api+json",
        },
        "get_sbom": {
            "method": "GET",
            "path": "/orgs/{org_id}/projects/{project_id}/sbom",
            "params": {
                "org_id": "path org_id",
                "project_id": "path project_id",
                "format": "query format",
                "exclude": "query exclude",
                "go_module_level": "query go_module_level",
            },
        },
        "create_sbom_test_run": {
            "method": "POST",
            "path": "/orgs/{org_id}/sbom_tests",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "get_sbom_test_status": {
            "method": "GET",
            "path": "/orgs/{org_id}/sbom_tests/{job_id}",
            "params": {"org_id": "path org_id", "job_id": "path job_id"},
        },
        "get_sbom_test_result": {
            "method": "GET",
            "path": "/orgs/{org_id}/sbom_tests/{job_id}/results",
            "params": {
                "org_id": "path org_id",
                "job_id": "path job_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "get_many_org_service_accounts": {
            "method": "GET",
            "path": "/orgs/{org_id}/service_accounts",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_org_service_account": {
            "method": "POST",
            "path": "/orgs/{org_id}/service_accounts",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_service_account": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/service_accounts/{serviceaccount_id}",
            "params": {"org_id": "path org_id", "serviceaccount_id": "path serviceaccount_id"},
        },
        "get_one_org_service_account": {
            "method": "GET",
            "path": "/orgs/{org_id}/service_accounts/{serviceaccount_id}",
            "params": {"org_id": "path org_id", "serviceaccount_id": "path serviceaccount_id"},
        },
        "update_org_service_account": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/service_accounts/{serviceaccount_id}",
            "params": {"org_id": "path org_id", "serviceaccount_id": "path serviceaccount_id"},
            "body": "application/vnd.api+json",
        },
        "update_org_service_account_secret": {
            "method": "POST",
            "path": "/orgs/{org_id}/service_accounts/{serviceaccount_id}/secrets",
            "params": {"org_id": "path org_id", "serviceaccount_id": "path serviceaccount_id"},
            "body": "application/vnd.api+json",
        },
        "get_iac_settings_for_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/settings/iac",
            "params": {"org_id": "path org_id"},
        },
        "update_iac_settings_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/settings/iac",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "get_org_languages_settings": {
            "method": "GET",
            "path": "/orgs/{org_id}/settings/open_source/languages",
            "params": {
                "org_id": "path org_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "update_org_languages_settings": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/settings/open_source/languages/{language}",
            "params": {"org_id": "path org_id", "language": "path language"},
            "body": "application/vnd.api+json",
        },
        "get_open_source_settings_for_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/settings/opensource",
            "params": {"org_id": "path org_id"},
        },
        "delete_opensource_broker_setting_for_org": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/settings/opensource/broker",
            "params": {"org_id": "path org_id"},
        },
        "get_opensource_broker_setting": {
            "method": "GET",
            "path": "/orgs/{org_id}/settings/opensource/broker",
            "params": {"org_id": "path org_id"},
        },
        "enable_opensource_broker_for_org": {
            "method": "POST",
            "path": "/orgs/{org_id}/settings/opensource/broker",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "get_opensource_broker_ecosystem_settings_for_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/settings/opensource/{ecosystem}/broker",
            "params": {"org_id": "path org_id", "ecosystem": "path ecosystem"},
        },
        "update_opensource_broker_ecosystem_settings_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/settings/opensource/{ecosystem}/broker",
            "params": {"org_id": "path org_id", "ecosystem": "path ecosystem"},
            "body": "application/vnd.api+json",
        },
        "get_opensource_private_registry_ecosystem_settings_for_org": {
            "method": "GET",
            "path": "/orgs/{org_id}/settings/opensource/{ecosystem}/private-registries",
            "params": {"org_id": "path org_id", "ecosystem": "path ecosystem"},
        },
        "update_opensource_private_registry_ecosystem_settings_for_org": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/settings/opensource/{ecosystem}/private-registries",
            "params": {"org_id": "path org_id", "ecosystem": "path ecosystem"},
            "body": "application/vnd.api+json",
        },
        "get_sast_settings": {
            "method": "GET",
            "path": "/orgs/{org_id}/settings/sast",
            "params": {"org_id": "path org_id"},
        },
        "update_org_sast_settings": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/settings/sast",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "get_secrets_settings": {
            "method": "GET",
            "path": "/orgs/{org_id}/settings/secrets",
            "params": {"org_id": "path org_id"},
        },
        "update_org_secrets_settings": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/settings/secrets",
            "params": {"org_id": "path org_id"},
            "body": "application/vnd.api+json",
        },
        "delete_slack_default_notification_settings": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/slack_app/{bot_id}",
            "params": {"org_id": "path org_id", "bot_id": "path bot_id"},
        },
        "get_slack_default_notification_settings": {
            "method": "GET",
            "path": "/orgs/{org_id}/slack_app/{bot_id}",
            "params": {"org_id": "path org_id", "bot_id": "path bot_id"},
        },
        "create_slack_default_notification_settings": {
            "method": "POST",
            "path": "/orgs/{org_id}/slack_app/{bot_id}",
            "params": {"org_id": "path org_id", "bot_id": "path bot_id"},
            "body": "application/vnd.api+json",
        },
        "get_slack_project_notification_settings_collection": {
            "method": "GET",
            "path": "/orgs/{org_id}/slack_app/{bot_id}/projects",
            "params": {
                "org_id": "path org_id",
                "bot_id": "path bot_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "delete_slack_project_notification_settings": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/slack_app/{bot_id}/projects/{project_id}",
            "params": {
                "org_id": "path org_id",
                "bot_id": "path bot_id",
                "project_id": "path project_id",
            },
        },
        "update_slack_project_notification_settings": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/slack_app/{bot_id}/projects/{project_id}",
            "params": {
                "org_id": "path org_id",
                "bot_id": "path bot_id",
                "project_id": "path project_id",
            },
            "body": "application/vnd.api+json",
        },
        "create_slack_project_notification_settings": {
            "method": "POST",
            "path": "/orgs/{org_id}/slack_app/{bot_id}/projects/{project_id}",
            "params": {
                "org_id": "path org_id",
                "bot_id": "path bot_id",
                "project_id": "path project_id",
            },
            "body": "application/vnd.api+json",
        },
        "list_channels": {
            "method": "GET",
            "path": "/orgs/{org_id}/slack_app/{tenant_id}/channels",
            "params": {
                "org_id": "path org_id",
                "tenant_id": "path tenant_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "get_channel_name_by_id": {
            "method": "GET",
            "path": "/orgs/{org_id}/slack_app/{tenant_id}/channels/{channel_id}",
            "params": {
                "org_id": "path org_id",
                "tenant_id": "path tenant_id",
                "channel_id": "path channel_id",
            },
        },
        "get_orgs_targets": {
            "method": "GET",
            "path": "/orgs/{org_id}/targets",
            "params": {
                "org_id": "path org_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "count": "query count",
                "limit": "query limit",
                "is_private": "query is_private",
                "exclude_empty": "query exclude_empty",
                "url": "query url",
                "source_types": "query.csv source_types",
                "display_name": "query display_name",
                "created_gte": "query created_gte",
            },
        },
        "delete_orgs_target": {
            "method": "DELETE",
            "path": "/orgs/{org_id}/targets/{target_id}",
            "params": {"org_id": "path org_id", "target_id": "path target_id"},
        },
        "get_orgs_target": {
            "method": "GET",
            "path": "/orgs/{org_id}/targets/{target_id}",
            "params": {"org_id": "path org_id", "target_id": "path target_id"},
        },
        "get_job": {
            "method": "GET",
            "path": "/orgs/{org_id}/test_jobs/{job_id}",
            "params": {
                "org_id": "path org_id",
                "job_id": "path job_id",
                "snyk_request_id": "header snyk-request-id",
                "snyk_interaction_id": "header snyk-interaction-id",
            },
        },
        "create_test": {
            "method": "POST",
            "path": "/orgs/{org_id}/tests",
            "params": {
                "org_id": "path org_id",
                "snyk_request_id": "header snyk-request-id",
                "snyk_interaction_id": "header snyk-interaction-id",
            },
            "body": "application/vnd.api+json",
        },
        "get_test": {
            "method": "GET",
            "path": "/orgs/{org_id}/tests/{test_id}",
            "params": {
                "org_id": "path org_id",
                "test_id": "path test_id",
                "snyk_request_id": "header snyk-request-id",
                "snyk_interaction_id": "header snyk-interaction-id",
            },
        },
        "list_component_findings": {
            "method": "GET",
            "path": "/orgs/{org_id}/tests/{test_id}/components/{component_id}/findings",
            "params": {
                "org_id": "path org_id",
                "test_id": "path test_id",
                "component_id": "path component_id",
                "snyk_request_id": "header snyk-request-id",
                "snyk_interaction_id": "header snyk-interaction-id",
                "starting_after": "query.csv starting_after",
                "ending_before": "query.csv ending_before",
                "limit": "query.csv limit",
            },
        },
        "list_findings": {
            "method": "GET",
            "path": "/orgs/{org_id}/tests/{test_id}/findings",
            "params": {
                "org_id": "path org_id",
                "test_id": "path test_id",
                "snyk_request_id": "header snyk-request-id",
                "snyk_interaction_id": "header snyk-interaction-id",
                "starting_after": "query.csv starting_after",
                "ending_before": "query.csv ending_before",
                "limit": "query.csv limit",
            },
        },
        "create_upload_revision": {
            "method": "POST",
            "path": "/orgs/{org_id}/upload_revisions",
            "params": {
                "org_id": "path org_id",
                "user_agent": "header user-agent",
                "snyk_request_id": "header snyk-request-id",
                "content_encoding": "header content-encoding",
            },
            "body": "application/vnd.api+json",
        },
        "update_upload_revision": {
            "method": "PATCH",
            "path": "/orgs/{org_id}/upload_revisions/{upload_revision_id}",
            "params": {
                "org_id": "path org_id",
                "upload_revision_id": "path upload_revision_id",
                "user_agent": "header user-agent",
                "snyk_request_id": "header snyk-request-id",
                "content_encoding": "header content-encoding",
            },
            "body": "application/vnd.api+json",
        },
        "create_upload_revision_files": {
            "method": "POST",
            "path": "/orgs/{org_id}/upload_revisions/{upload_revision_id}/files",
            "params": {
                "org_id": "path org_id",
                "upload_revision_id": "path upload_revision_id",
                "user_agent": "header user-agent",
                "snyk_request_id": "header snyk-request-id",
                "content_encoding": "header content-encoding",
            },
            "body": "multipart/form-data",
        },
        "get_user": {
            "method": "GET",
            "path": "/orgs/{org_id}/users/{id}",
            "params": {"org_id": "path org_id", "id": "path id"},
        },
        "get_self": {"method": "GET", "path": "/self"},
        "get_access_requests": {
            "method": "GET",
            "path": "/self/access_requests",
            "params": {
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "org_id": "query.csv org_id",
            },
        },
        "get_user_installed_apps": {
            "method": "GET",
            "path": "/self/apps",
            "params": {
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "get_app_installs_for_user": {
            "method": "GET",
            "path": "/self/apps/installs",
            "params": {
                "expand": "query.csv expand",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "delete_user_app_install_by_id": {
            "method": "DELETE",
            "path": "/self/apps/installs/{install_id}",
            "params": {"install_id": "path install_id"},
        },
        "revoke_user_installed_app": {
            "method": "DELETE",
            "path": "/self/apps/{app_id}",
            "params": {"app_id": "path app_id"},
        },
        "get_user_app_sessions": {
            "method": "GET",
            "path": "/self/apps/{app_id}/sessions",
            "params": {
                "app_id": "path app_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "revoke_user_app_session": {
            "method": "DELETE",
            "path": "/self/apps/{app_id}/sessions/{session_id}",
            "params": {"app_id": "path app_id", "session_id": "path session_id"},
        },
        "list_personal_access_token": {
            "method": "GET",
            "path": "/self/personal_access_tokens",
            "params": {
                "ending_before": "query ending_before",
                "limit": "query limit",
                "starting_after": "query starting_after",
            },
        },
        "delete_personal_access_token": {
            "method": "DELETE",
            "path": "/self/personal_access_tokens/{personal_access_token_id}",
            "params": {"personal_access_token_id": "path personal_access_token_id"},
        },
        "list_tenants": {
            "method": "GET",
            "path": "/tenants",
            "params": {
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "name": "query name",
            },
        },
        "get_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}",
            "params": {"tenant_id": "path tenant_id"},
        },
        "update_tenant": {
            "method": "PATCH",
            "path": "/tenants/{tenant_id}",
            "params": {"tenant_id": "path tenant_id"},
            "body": "application/vnd.api+json",
        },
        "get_app_installs_for_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/apps/installs",
            "params": {
                "tenant_id": "path tenant_id",
                "expand": "query.csv expand",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_tenant_app_install": {
            "method": "POST",
            "path": "/tenants/{tenant_id}/apps/installs",
            "params": {"tenant_id": "path tenant_id"},
            "body": "application/vnd.api+json",
        },
        "delete_tenant_app_install_by_id": {
            "method": "DELETE",
            "path": "/tenants/{tenant_id}/apps/installs/{install_id}",
            "params": {"tenant_id": "path tenant_id", "install_id": "path install_id"},
        },
        "update_tenant_app_install_secret": {
            "method": "POST",
            "path": "/tenants/{tenant_id}/apps/installs/{install_id}/secrets",
            "params": {"tenant_id": "path tenant_id", "install_id": "path install_id"},
            "body": "application/vnd.api+json",
        },
        "get_broker_connection_integrations": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/connections/{connection_id}/integrations",
            "params": {
                "tenant_id": "path tenant_id",
                "connection_id": "path connection_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "create_broker_connection_integration": {
            "method": "POST",
            "path": "/tenants/{tenant_id}/brokers/connections/{connection_id}/orgs/{org_id}/integration",
            "params": {
                "tenant_id": "path tenant_id",
                "connection_id": "path connection_id",
                "org_id": "path org_id",
            },
            "body": "application/vnd.api+json",
        },
        "delete_broker_connection_integration": {
            "method": "DELETE",
            "path": "/tenants/{tenant_id}/brokers/connections/{connection_id}/orgs/{org_id}/integrations/{integration_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "connection_id": "path connection_id",
                "org_id": "path org_id",
                "integration_id": "path integration_id",
            },
        },
        "list_broker_deployments_for_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/deployments",
            "params": {
                "tenant_id": "path tenant_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "list_connection_contexts": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/connections/{connection_id}/contexts",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "connection_id": "path connection_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "delete_broker_context": {
            "method": "DELETE",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "context_id": "path context_id",
            },
        },
        "get_connection_context": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "context_id": "path context_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "update_broker_context": {
            "method": "PATCH",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "context_id": "path context_id",
            },
            "body": "application/vnd.api+json",
        },
        "update_broker_context_integration": {
            "method": "PATCH",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}/integration",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "context_id": "path context_id",
            },
            "body": "application/vnd.api+json",
        },
        "delete_broker_context_integration": {
            "method": "DELETE",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}/integrations/{integration_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "context_id": "path context_id",
                "integration_id": "path integration_id",
            },
        },
        "list_broker_deployments": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "create_broker_deployment": {
            "method": "POST",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments",
            "params": {"tenant_id": "path tenant_id", "install_id": "path install_id"},
            "body": "application/vnd.api+json",
        },
        "delete_broker_deployment": {
            "method": "DELETE",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
            },
        },
        "update_broker_deployment": {
            "method": "PATCH",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
            },
            "body": "application/vnd.api+json",
        },
        "delete_broker_connections": {
            "method": "DELETE",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
            },
        },
        "list_broker_connections": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "create_broker_connection": {
            "method": "POST",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
            },
            "body": "application/vnd.api+json",
        },
        "delete_broker_connection": {
            "method": "DELETE",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "connection_id": "path connection_id",
            },
        },
        "get_broker_connection": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "connection_id": "path connection_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "update_broker_connection": {
            "method": "PATCH",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "connection_id": "path connection_id",
            },
            "body": "application/vnd.api+json",
        },
        "list_broker_orgs_for_bulk_migration": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}/bulk_migration",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "connection_id": "path connection_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "create_broker_orgs_for_bulk_migration": {
            "method": "POST",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}/bulk_migration",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "connection_id": "path connection_id",
            },
            "body": "application/vnd.api+json",
        },
        "list_deployment_contexts": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/contexts",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "create_broker_context": {
            "method": "POST",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/contexts",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
            },
            "body": "application/vnd.api+json",
        },
        "list_deployment_credentials": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "create_deployment_credential": {
            "method": "POST",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
            },
            "body": "application/vnd.api+json",
        },
        "delete_deployment_credential": {
            "method": "DELETE",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials/{credential_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "credential_id": "path credential_id",
            },
        },
        "get_deployment_credential": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials/{credential_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "credential_id": "path credential_id",
                "ending_before": "query ending_before",
                "starting_after": "query starting_after",
                "limit": "query limit",
            },
        },
        "update_deployment_credential": {
            "method": "PATCH",
            "path": "/tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials/{credential_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "install_id": "path install_id",
                "deployment_id": "path deployment_id",
                "credential_id": "path credential_id",
            },
            "body": "application/vnd.api+json",
        },
        "list_assets_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets",
            "params": {
                "tenant_id": "path tenant_id",
                "filter": "query filter",
                "sort": "query sort",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "fields": "query.deep fields",
                "meta_count": "query meta_count",
            },
        },
        "update_assets_bulk_tenant": {
            "method": "PATCH",
            "path": "/tenants/{tenant_id}/inventory/assets",
            "params": {"tenant_id": "path tenant_id"},
            "body": "application/vnd.api+json",
        },
        "get_filter_fields_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets/filters",
            "params": {
                "tenant_id": "path tenant_id",
                "asset_types": "query asset_types",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "get_filter_values_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets/filters/{filter_id}/values",
            "params": {
                "tenant_id": "path tenant_id",
                "filter_id": "path filter_id",
                "q": "query q",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "keys_only": "query keys_only",
                "key": "query key",
            },
        },
        "get_group_fields_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets/groups",
            "params": {
                "tenant_id": "path tenant_id",
                "asset_types": "query asset_types",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
            },
        },
        "get_group_values_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets/groups/{group_field_id}/values",
            "params": {
                "tenant_id": "path tenant_id",
                "group_field_id": "path group_field_id",
                "asset_types": "query asset_types",
                "filter": "query filter",
                "sort": "query sort",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "meta_fields": "query.csv meta_fields",
                "aggregate": "query.deep aggregate",
            },
        },
        "get_asset_id_by_key_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets/id",
            "params": {
                "tenant_id": "path tenant_id",
                "type": "query type",
                "key": "query key",
                "subtype": "query subtype",
            },
        },
        "get_asset_by_key_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets/lookup",
            "params": {
                "tenant_id": "path tenant_id",
                "type": "query type",
                "key": "query key",
                "subtype": "query subtype",
                "fields": "query.deep fields",
            },
        },
        "create_asset_search_tenant": {
            "method": "POST",
            "path": "/tenants/{tenant_id}/inventory/assets/searches",
            "params": {"tenant_id": "path tenant_id"},
            "body": "application/vnd.api+json",
        },
        "get_asset_search_results_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets/searches/{search_id}/results",
            "params": {
                "tenant_id": "path tenant_id",
                "search_id": "path search_id",
                "sort": "query sort",
                "limit": "query limit",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "fields": "query.deep fields",
            },
        },
        "get_asset_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets/{asset_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "asset_id": "path asset_id",
                "fields": "query.deep fields",
            },
        },
        "update_asset_tenant": {
            "method": "PATCH",
            "path": "/tenants/{tenant_id}/inventory/assets/{asset_id}",
            "params": {"tenant_id": "path tenant_id", "asset_id": "path asset_id"},
            "body": "application/vnd.api+json",
        },
        "list_asset_projects_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets/{asset_id}/relationships/projects",
            "params": {
                "tenant_id": "path tenant_id",
                "asset_id": "path asset_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "canonical": "query canonical",
                "target_id": "query target_id",
                "sort": "query sort",
            },
        },
        "list_asset_targets_tenant": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/inventory/assets/{asset_id}/relationships/targets",
            "params": {
                "tenant_id": "path tenant_id",
                "asset_id": "path asset_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "get_tenant_memberships": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/memberships",
            "params": {
                "tenant_id": "path tenant_id",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "sort_by": "query sort_by",
                "sort_order": "query sort_order",
                "email": "query email",
                "user_id": "query user_id",
                "name": "query name",
                "username": "query username",
                "connection_type": "query connection_type",
                "role_name": "query role_name",
                "account_type": "query account_type",
            },
        },
        "delete_tenant_membership": {
            "method": "DELETE",
            "path": "/tenants/{tenant_id}/memberships/{membership_id}",
            "params": {"tenant_id": "path tenant_id", "membership_id": "path membership_id"},
        },
        "update_tenant_membership": {
            "method": "PATCH",
            "path": "/tenants/{tenant_id}/memberships/{membership_id}",
            "params": {"tenant_id": "path tenant_id", "membership_id": "path membership_id"},
            "body": "application/vnd.api+json",
        },
        "list_models": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/risk_db/models",
            "params": {
                "tenant_id": "path tenant_id",
                "provider": "query.csv provider",
                "has_risk_assessment": "query has_risk_assessment",
                "risk_assessment_complete": "query risk_assessment_complete",
                "last_updated_after": "query last_updated_after",
                "model_name": "query model_name",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
                "meta_count": "query meta_count",
            },
        },
        "get_model": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/risk_db/models/{model_id}",
            "params": {"tenant_id": "path tenant_id", "model_id": "path model_id"},
        },
        "list_tenant_roles": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/roles",
            "params": {
                "tenant_id": "path tenant_id",
                "name": "query name",
                "custom": "query custom",
                "assignable_by_me": "query assignable_by_me",
                "expand_permissions": "query expand_permissions",
                "starting_after": "query starting_after",
                "ending_before": "query ending_before",
                "limit": "query limit",
            },
        },
        "create_tenant_role": {
            "method": "POST",
            "path": "/tenants/{tenant_id}/roles",
            "params": {"tenant_id": "path tenant_id"},
            "body": "application/vnd.api+json",
        },
        "delete_tenant_role": {
            "method": "DELETE",
            "path": "/tenants/{tenant_id}/roles/{role_id}",
            "params": {"tenant_id": "path tenant_id", "role_id": "path role_id"},
        },
        "get_tenant_role": {
            "method": "GET",
            "path": "/tenants/{tenant_id}/roles/{role_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "role_id": "path role_id",
                "has_users_assigned": "query has_users_assigned",
            },
        },
        "update_tenant_role": {
            "method": "PATCH",
            "path": "/tenants/{tenant_id}/roles/{role_id}",
            "params": {
                "tenant_id": "path tenant_id",
                "role_id": "path role_id",
                "force": "query force",
            },
            "body": "application/vnd.api+json",
        },
    }

    @capability(read_only=True)
    def get_custom_base_images(
        self,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        project_id: str | None = None,
        org_id: str | None = None,
        group_id: str | None = None,
        repository: str | None = None,
        tag: str | None = None,
        include_in_recommendations: bool | None = None,
        sort_by: str | None = None,
        sort_direction: str | None = None,
    ) -> Any:
        """Get a custom base image collection.

        `GET /custom_base_images`
        """
        raise NotImplementedError

    @capability()
    def create_custom_base_image(self, body: dict[str, Any] | None = None) -> Any:
        """Create a Custom Base Image from an existing container project.

        `POST /custom_base_images`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_custom_base_image(self, custombaseimage_id: str) -> Any:
        """Delete a custom base image.

        `DELETE /custom_base_images/{custombaseimage_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_base_image(self, custombaseimage_id: str) -> Any:
        """Get a custom base image.

        `GET /custom_base_images/{custombaseimage_id}`
        """
        raise NotImplementedError

    @capability()
    def update_custom_base_image(
        self, custombaseimage_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a custom base image.

        `PATCH /custom_base_images/{custombaseimage_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_groups(
        self,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get all groups (Early Access).

        `GET /groups`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group(self, group_id: str) -> Any:
        """Get Group (Early Access).

        `GET /groups/{group_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_app_installs_for_group(
        self,
        group_id: str,
        expand: list[str] | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of Snyk Apps installed for a Group.

        `GET /groups/{group_id}/apps/installs`
        """
        raise NotImplementedError

    @capability()
    def create_group_app_install(self, group_id: str, body: dict[str, Any] | None = None) -> Any:
        """Install a Snyk App for a Group.

        `POST /groups/{group_id}/apps/installs`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_group_app_install_by_id(self, group_id: str, install_id: str) -> Any:
        """Revoke app authorization for a Snyk group with install ID.

        `DELETE /groups/{group_id}/apps/installs/{install_id}`
        """
        raise NotImplementedError

    @capability()
    def update_group_app_install_secret(
        self, group_id: str, install_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Manage client secret for non-interactive Snyk App installations.

        `POST /groups/{group_id}/apps/installs/{install_id}/secrets`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_aliases_in_group(self, group_id: str, body: dict[str, Any]) -> Any:
        """Bulk remove aliases from repository assets in group (Early Access).

        `DELETE /groups/{group_id}/assets/repository/aliases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_repository_aliases_in_group(
        self,
        group_id: str,
        url: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """List repository aliases in group (Early Access).

        `GET /groups/{group_id}/assets/repository/aliases`
        """
        raise NotImplementedError

    @capability()
    def create_alias_in_group(self, group_id: str, body: dict[str, Any]) -> Any:
        """Add alias for a repository asset in group (Early Access).

        `POST /groups/{group_id}/assets/repository/aliases`
        """
        raise NotImplementedError

    @capability()
    def list_assets(self, group_id: str, body: dict[str, Any] | None = None) -> Any:
        """List Assets with filters (Early Access).

        `POST /groups/{group_id}/assets/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset(self, group_id: str, asset_id: str) -> Any:
        """Get an Asset by its ID (Early Access).

        `GET /groups/{group_id}/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability()
    def update_asset(self, group_id: str, asset_id: str, body: dict[str, Any]) -> Any:
        """Update asset attributes (Early Access).

        `PATCH /groups/{group_id}/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_related_assets(
        self,
        group_id: str,
        asset_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: float | None = None,
        type: str | None = None,
    ) -> Any:
        """List related assets with pagination (Early Access).

        `GET /groups/{group_id}/assets/{asset_id}/relationships/assets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_asset_projects(
        self,
        group_id: str,
        asset_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: float | None = None,
    ) -> Any:
        """List asset projects with pagination (Early Access).

        `GET /groups/{group_id}/assets/{asset_id}/relationships/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_group_audit_logs(
        self,
        group_id: str,
        cursor: str | None = None,
        from_: str | None = None,
        to: str | None = None,
        size: int | None = None,
        sort_order: str | None = None,
        user_id: str | None = None,
        project_id: str | None = None,
        events: list[str] | None = None,
        exclude_events: list[str] | None = None,
    ) -> Any:
        """Search Group audit logs.

        `GET /groups/{group_id}/audit_logs/search`
        """
        raise NotImplementedError

    @capability()
    def create_group_export(
        self,
        group_id: str,
        include_deleted: str | None = None,
        include_deactivated: str | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Start an export.

        `POST /groups/{group_id}/export`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group_export(self, group_id: str, export_id: str) -> Any:
        """Get export results.

        `GET /groups/{group_id}/export/{export_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_assets_group(
        self,
        group_id: str,
        filter: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        fields: dict[str, Any] | None = None,
        meta_count: str | None = None,
    ) -> Any:
        """List or search all assets (synchronous) - Group scope (Early Access).

        `GET /groups/{group_id}/inventory/assets`
        """
        raise NotImplementedError

    @capability()
    def update_assets_bulk_group(self, group_id: str, body: dict[str, Any]) -> Any:
        """Bulk update asset attributes - Group scope (Early Access).

        `PATCH /groups/{group_id}/inventory/assets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_filter_fields_group(
        self,
        group_id: str,
        asset_types: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """Get available filter fields - Group scope (Early Access).

        `GET /groups/{group_id}/inventory/assets/filters`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_filter_values_group(
        self,
        group_id: str,
        filter_id: str,
        q: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        keys_only: bool | None = None,
        key: str | None = None,
    ) -> Any:
        """Get filter value suggestions (autocomplete) - Group scope (Early Access).

        `GET /groups/{group_id}/inventory/assets/filters/{filter_id}/values`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group_fields_group(
        self,
        group_id: str,
        asset_types: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """Get available group fields - Group scope (Early Access).

        `GET /groups/{group_id}/inventory/assets/groups`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group_values_group(
        self,
        group_id: str,
        group_field_id: str,
        asset_types: str | None = None,
        filter: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        meta_fields: list[str] | None = None,
        aggregate: dict[str, Any] | None = None,
    ) -> Any:
        """Get group value aggregation - Group scope (Early Access).

        `GET /groups/{group_id}/inventory/assets/groups/{group_field_id}/values`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_id_by_key_group(
        self, group_id: str, type: str, key: str, subtype: str | None = None
    ) -> Any:
        """Get an asset id by natural key or alias - Group scope (Early Access).

        `GET /groups/{group_id}/inventory/assets/id`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_by_key_group(
        self,
        group_id: str,
        type: str,
        key: str,
        subtype: str | None = None,
        fields: dict[str, Any] | None = None,
    ) -> Any:
        """Look up an asset by natural key or alias - Group scope (Early Access).

        `GET /groups/{group_id}/inventory/assets/lookup`
        """
        raise NotImplementedError

    @capability()
    def create_asset_search_group(self, group_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create an asset search (asynchronous) - Group scope (Early Access).

        `POST /groups/{group_id}/inventory/assets/searches`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_search_results_group(
        self,
        group_id: str,
        search_id: str,
        sort: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        fields: dict[str, Any] | None = None,
    ) -> Any:
        """Retrieve asset search results (asynchronous) - Group scope (Early Access).

        `GET /groups/{group_id}/inventory/assets/searches/{search_id}/results`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_group(
        self, group_id: str, asset_id: str, fields: dict[str, Any] | None = None
    ) -> Any:
        """Get a single asset by ID - Group scope (Early Access).

        `GET /groups/{group_id}/inventory/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability()
    def update_asset_group(self, group_id: str, asset_id: str, body: dict[str, Any]) -> Any:
        """Update asset attributes - Group scope (Early Access).

        `PATCH /groups/{group_id}/inventory/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_asset_projects_group(
        self,
        group_id: str,
        asset_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        canonical: str | None = None,
        target_id: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """List projects for an asset (group scope) (Early Access).

        `GET /groups/{group_id}/inventory/assets/{asset_id}/relationships/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_asset_targets_group(
        self,
        group_id: str,
        asset_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List targets for an asset (group scope) (Early Access).

        `GET /groups/{group_id}/inventory/assets/{asset_id}/relationships/targets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_group_issues(
        self,
        group_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        scan_item_id: str | None = None,
        scan_item_type: str | None = None,
        type: str | None = None,
        updated_before: str | None = None,
        updated_after: str | None = None,
        created_before: str | None = None,
        created_after: str | None = None,
        source_types: list[str] | None = None,
        project_status: str | None = None,
        effective_severity_level: list[str] | None = None,
        status: list[str] | None = None,
        ignored: bool | None = None,
        include_code_flows: bool | None = None,
    ) -> Any:
        """Get issues by group ID.

        `GET /groups/{group_id}/issues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group_issue_by_issue_id(
        self, group_id: str, issue_id: str, include_code_flows: bool | None = None
    ) -> Any:
        """Get an issue.

        `GET /groups/{group_id}/issues/{issue_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group_export_job_status(self, group_id: str, export_id: str) -> Any:
        """Get export status.

        `GET /groups/{group_id}/jobs/export/{export_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_group_memberships(
        self,
        group_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        sort_by: str | None = None,
        sort_order: str | None = None,
        email: str | None = None,
        user_id: str | None = None,
        username: str | None = None,
        role_name: str | None = None,
        include_group_membership_count: bool | None = None,
    ) -> Any:
        """Get all memberships of the group.

        `GET /groups/{group_id}/memberships`
        """
        raise NotImplementedError

    @capability()
    def create_group_membership(self, group_id: str, body: dict[str, Any]) -> Any:
        """Create a group membership for a user with role.

        `POST /groups/{group_id}/memberships`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_group_membership(
        self, group_id: str, membership_id: str, cascade: bool | None = None
    ) -> Any:
        """Delete a membership from a group.

        `DELETE /groups/{group_id}/memberships/{membership_id}`
        """
        raise NotImplementedError

    @capability()
    def update_group_user_membership(
        self, group_id: str, membership_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a role from a group membership.

        `PATCH /groups/{group_id}/memberships/{membership_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_group_user_org_memberships(
        self,
        group_id: str,
        user_id: str,
        org_name: str | None = None,
        role_name: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get list of org memberships of a group user.

        `GET /groups/{group_id}/org_memberships`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_orgs_in_group(
        self,
        group_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        name: str | None = None,
        slug: str | None = None,
        expand: str | None = None,
    ) -> Any:
        """List all organizations in group.

        `GET /groups/{group_id}/orgs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_group_policies(
        self,
        group_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get group level policies (Early Access).

        `GET /groups/{group_id}/policies`
        """
        raise NotImplementedError

    @capability()
    def create_group_policy(self, group_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create a new group level policy (Early Access).

        `POST /groups/{group_id}/policies`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_group_policy(self, group_id: str, policy_id: str) -> Any:
        """Delete an group-level policy (Early Access).

        `DELETE /groups/{group_id}/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability()
    def update_group_policy(
        self, group_id: str, policy_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a group-level policy (Early Access).

        `PATCH /groups/{group_id}/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_assignments(
        self, group_id: str, id: list[str] | None = None, rule_extension_id: str | None = None
    ) -> Any:
        """Delete assignments for Rule Extensions.

        `DELETE /groups/{group_id}/rule_extensions/assignments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_assignments(
        self,
        group_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        rule_extension_id: list[str] | None = None,
        org_id: str | None = None,
        group_id_query: str | None = None,
    ) -> Any:
        """List all assignments for a group.

        `GET /groups/{group_id}/rule_extensions/assignments`
        """
        raise NotImplementedError

    @capability()
    def create_assignments(self, group_id: str, body: dict[str, Any]) -> Any:
        """Create bulk assignments for Rule Extensions.

        `POST /groups/{group_id}/rule_extensions/assignments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_sast_rule_extensions_by_group(
        self,
        group_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of all the SAST Rule Extensions for the requested Group.

        `GET /groups/{group_id}/sast/rule_extensions`
        """
        raise NotImplementedError

    @capability()
    def create_sast_rule_extension(self, group_id: str, body: dict[str, Any]) -> Any:
        """Create a SAST Rule Extension.

        `POST /groups/{group_id}/sast/rule_extensions`
        """
        raise NotImplementedError

    @capability()
    def create_sast_impact_test(self, group_id: str, body: dict[str, Any]) -> Any:
        """Trigger a SAST Rule Extension impact test.

        `POST /groups/{group_id}/sast/rule_extensions/tests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sast_impact_test_status(self, group_id: str, test_id: str) -> Any:
        """Retrieve the SAST Rule Extension impact test status.

        `GET /groups/{group_id}/sast/rule_extensions/tests/{test_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sast_impact_test_result(self, group_id: str, test_id: str) -> Any:
        """Retrieve the impact test result for a SAST Rule Extension.

        `GET /groups/{group_id}/sast/rule_extensions/tests/{test_id}/results`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_sast_rule_extension(self, group_id: str, rule_extension_id: str) -> Any:
        """Delete a SAST Rule Extension by SAST Rule Extension ID.

        `DELETE /groups/{group_id}/sast/rule_extensions/{rule_extension_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sast_rule_extension(self, group_id: str, rule_extension_id: str) -> Any:
        """Get a SAST Rule Extension by SAST Rule Extension ID.

        `GET /groups/{group_id}/sast/rule_extensions/{rule_extension_id}`
        """
        raise NotImplementedError

    @capability()
    def update_sast_rule_extension(
        self, group_id: str, rule_extension_id: str, body: dict[str, Any]
    ) -> Any:
        """Update a SAST Rule Extension by SAST Rule Extension ID.

        `PATCH /groups/{group_id}/sast/rule_extensions/{rule_extension_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_secrets_rule_extensions(
        self,
        group_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of all Secrets Rule Extensions for the requested Group.

        `GET /groups/{group_id}/secrets/rule_extensions`
        """
        raise NotImplementedError

    @capability()
    def create_secrets_rule_extension(self, group_id: str, body: dict[str, Any]) -> Any:
        """Create a Secrets Rule Extension.

        `POST /groups/{group_id}/secrets/rule_extensions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_secrets_rule_extension(self, group_id: str, rule_extension_id: str) -> Any:
        """Delete a Secrets Rule Extension by Rule Extension ID.

        `DELETE /groups/{group_id}/secrets/rule_extensions/{rule_extension_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_secrets_rule_extension(self, group_id: str, rule_extension_id: str) -> Any:
        """Get a Secrets Rule Extension by Rule Extension ID.

        `GET /groups/{group_id}/secrets/rule_extensions/{rule_extension_id}`
        """
        raise NotImplementedError

    @capability()
    def update_secrets_rule_extension(
        self, group_id: str, rule_extension_id: str, body: dict[str, Any]
    ) -> Any:
        """Update a Secrets Rule Extension by Rule Extension ID.

        `PATCH /groups/{group_id}/secrets/rule_extensions/{rule_extension_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_many_group_service_account(
        self,
        group_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of group service accounts.

        `GET /groups/{group_id}/service_accounts`
        """
        raise NotImplementedError

    @capability()
    def create_group_service_account(self, group_id: str, body: dict[str, Any]) -> Any:
        """Create a service account for a group.

        `POST /groups/{group_id}/service_accounts`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_one_group_service_account(self, group_id: str, serviceaccount_id: str) -> Any:
        """Delete a group service account.

        `DELETE /groups/{group_id}/service_accounts/{serviceaccount_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_one_group_service_account(self, group_id: str, serviceaccount_id: str) -> Any:
        """Get a group service account.

        `GET /groups/{group_id}/service_accounts/{serviceaccount_id}`
        """
        raise NotImplementedError

    @capability()
    def update_group_service_account(
        self, group_id: str, serviceaccount_id: str, body: dict[str, Any]
    ) -> Any:
        """Update a group service account.

        `PATCH /groups/{group_id}/service_accounts/{serviceaccount_id}`
        """
        raise NotImplementedError

    @capability()
    def update_service_account_secret(
        self, group_id: str, serviceaccount_id: str, body: dict[str, Any]
    ) -> Any:
        """Manage a group service account's client secret.

        `POST /groups/{group_id}/service_accounts/{serviceaccount_id}/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_iac_settings_for_group(self, group_id: str) -> Any:
        """Get the Infrastructure as Code Settings for a group.

        `GET /groups/{group_id}/settings/iac`
        """
        raise NotImplementedError

    @capability()
    def update_iac_settings_for_group(
        self, group_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update the Infrastructure as Code Settings for a group.

        `PATCH /groups/{group_id}/settings/iac`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_opensource_broker_setting_for_group(self, group_id: str) -> Any:
        """Delete opensource broker setting for group.

        `DELETE /groups/{group_id}/settings/opensource/broker`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_opensource_broker_setting_for_group(self, group_id: str) -> Any:
        """Get opensource broker setting for group.

        `GET /groups/{group_id}/settings/opensource/broker`
        """
        raise NotImplementedError

    @capability()
    def enable_opensource_broker_for_group(
        self, group_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Enable opensource broker for group.

        `POST /groups/{group_id}/settings/opensource/broker`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_pull_request_template(self, group_id: str) -> Any:
        """Delete pull request template for group.

        `DELETE /groups/{group_id}/settings/pull_request_template`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_pull_request_template(
        self,
        group_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get pull request template for group.

        `GET /groups/{group_id}/settings/pull_request_template`
        """
        raise NotImplementedError

    @capability()
    def create_or_update_pull_request_template(self, group_id: str, body: dict[str, Any]) -> Any:
        """Create or update pull request template for group.

        `POST /groups/{group_id}/settings/pull_request_template`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_group_sso_connections(
        self,
        group_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get all SSO connections for a group (Early Access).

        `GET /groups/{group_id}/sso_connections`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_group_sso_connection_users(
        self,
        group_id: str,
        sso_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get all users using a given SSO connection (Early Access).

        `GET /groups/{group_id}/sso_connections/{sso_id}/users`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_user(self, group_id: str, sso_id: str, user_id: str) -> Any:
        """Delete a user from a Group SSO connection (Early Access).

        `DELETE /groups/{group_id}/sso_connections/{sso_id}/users/{user_id}`
        """
        raise NotImplementedError

    @capability()
    def update_user(self, group_id: str, id: str, body: dict[str, Any]) -> Any:
        """Update a user's role in a group (Early Access).

        `PATCH /groups/{group_id}/users/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_learn_catalog(
        self,
        content_source: str | None = None,
        source: str | None = None,
        cwes: list[str] | None = None,
        cves: list[str] | None = None,
        rules: list[str] | None = None,
        ecosystem: str | None = None,
        best_match: bool | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """List and filter Snyk Learn catalog resources (Early Access). Deprecated.

        `GET /learn/catalog`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_api_versions(self) -> Any:
        """List api versions.

        `GET /openapi`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_api_version(self, version: str) -> Any:
        """Get api version.

        `GET /openapi/{version}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_orgs(
        self,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        group_id: str | None = None,
        is_personal: bool | None = None,
        slug: str | None = None,
        name: str | None = None,
        expand: list[str] | None = None,
    ) -> Any:
        """List accessible organizations.

        `GET /orgs`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org(self, org_id: str, expand: list[str] | None = None) -> Any:
        """Get organization.

        `GET /orgs/{org_id}`
        """
        raise NotImplementedError

    @capability()
    def update_org(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Update organization.

        `PATCH /orgs/{org_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_ai_bom_job(self, org_id: str, job_id: str) -> Any:
        """Get an AI-BOM job status (Early Access).

        `GET /orgs/{org_id}/ai_bom_jobs/{job_id}`
        """
        raise NotImplementedError

    @capability()
    def create_ai_bom(
        self, org_id: str, enriched: bool | None = None, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a new AI-BOM (Early Access).

        `POST /orgs/{org_id}/ai_boms`
        """
        raise NotImplementedError

    @capability()
    def create_and_upload_ai_bom(
        self, org_id: str, enriched: bool | None = None, body: dict[str, Any] | None = None
    ) -> Any:
        """Create and upload an AI-BOM (Early Access).

        `POST /orgs/{org_id}/ai_boms/upload`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_ai_bom(self, org_id: str, ai_bom_id: str) -> Any:
        """Get an AI-BOM. (Early Access).

        `GET /orgs/{org_id}/ai_boms/{ai_bom_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_app_bots(
        self,
        org_id: str,
        expand: list[str] | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of app bots authorized to an organization. Deprecated.

        `GET /orgs/{org_id}/app_bots`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_app_bot(self, org_id: str, bot_id: str) -> Any:
        """Revoke app bot authorization. Deprecated.

        `DELETE /orgs/{org_id}/app_bots/{bot_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_apps(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of Snyk Apps created by an Organization. Deprecated.

        `GET /orgs/{org_id}/apps`
        """
        raise NotImplementedError

    @capability()
    def create_app(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create a new app for an organization. Deprecated.

        `POST /orgs/{org_id}/apps`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_apps(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of Snyk Apps created by an Organization.

        `GET /orgs/{org_id}/apps/creations`
        """
        raise NotImplementedError

    @capability()
    def create_org_app(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create a new Snyk App for an organization.

        `POST /orgs/{org_id}/apps/creations`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_app_by_id(self, org_id: str, app_id: str) -> Any:
        """Delete a Snyk App by app ID.

        `DELETE /orgs/{org_id}/apps/creations/{app_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_app_by_id(self, org_id: str, app_id: str) -> Any:
        """Get a Snyk App by app ID.

        `GET /orgs/{org_id}/apps/creations/{app_id}`
        """
        raise NotImplementedError

    @capability()
    def update_app_creation_by_id(
        self, org_id: str, app_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update app creation attributes such as name, redirect URIs, and access token time to live using the App ID.

        `PATCH /orgs/{org_id}/apps/creations/{app_id}`
        """
        raise NotImplementedError

    @capability()
    def manage_app_creation_secret(
        self, org_id: str, app_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Manage client secret for a Snyk App.

        `POST /orgs/{org_id}/apps/creations/{app_id}/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_app_installs_for_org(
        self,
        org_id: str,
        expand: list[str] | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of Snyk Apps installed for an Organization.

        `GET /orgs/{org_id}/apps/installs`
        """
        raise NotImplementedError

    @capability()
    def create_org_app_install(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Install a Snyk App for an Organization.

        `POST /orgs/{org_id}/apps/installs`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_app_org_install_by_id(self, org_id: str, install_id: str) -> Any:
        """Revoke app authorization for a Snyk organization with install ID.

        `DELETE /orgs/{org_id}/apps/installs/{install_id}`
        """
        raise NotImplementedError

    @capability()
    def update_org_app_install_secret(
        self, org_id: str, install_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Manage client secret for non-interactive Snyk App installations.

        `POST /orgs/{org_id}/apps/installs/{install_id}/secrets`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_app(self, org_id: str, client_id: str) -> Any:
        """Delete an app. Deprecated.

        `DELETE /orgs/{org_id}/apps/{client_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_app(self, org_id: str, client_id: str) -> Any:
        """Get an app by client id. Deprecated.

        `GET /orgs/{org_id}/apps/{client_id}`
        """
        raise NotImplementedError

    @capability()
    def update_app(self, org_id: str, client_id: str, body: dict[str, Any] | None = None) -> Any:
        """Update app attributes that are name, redirect URIs, and access token time to live. Deprecated.

        `PATCH /orgs/{org_id}/apps/{client_id}`
        """
        raise NotImplementedError

    @capability()
    def manage_secrets(
        self, org_id: str, client_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Manage client secrets for an app. Deprecated.

        `POST /orgs/{org_id}/apps/{client_id}/secrets`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_aliases_in_org(self, org_id: str, body: dict[str, Any]) -> Any:
        """Bulk remove aliases from repository assets in org (Early Access).

        `DELETE /orgs/{org_id}/assets/repository/aliases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_repository_aliases_in_org(
        self,
        org_id: str,
        url: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """List repository aliases in org (Early Access).

        `GET /orgs/{org_id}/assets/repository/aliases`
        """
        raise NotImplementedError

    @capability()
    def create_alias_in_org(self, org_id: str, body: dict[str, Any]) -> Any:
        """Add alias for a repository asset in org (Early Access).

        `POST /orgs/{org_id}/assets/repository/aliases`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_org_audit_logs(
        self,
        org_id: str,
        cursor: str | None = None,
        from_: str | None = None,
        to: str | None = None,
        size: int | None = None,
        sort_order: str | None = None,
        user_id: str | None = None,
        project_id: str | None = None,
        events: list[str] | None = None,
        exclude_events: list[str] | None = None,
    ) -> Any:
        """Search Organization audit logs.

        `GET /orgs/{org_id}/audit_logs/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_broker_connections_for_org(
        self,
        org_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Broker connections for a given organization.

        `GET /orgs/{org_id}/brokers/connections`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_environments(
        self,
        org_id: str,
        created_after: str | None = None,
        created_before: str | None = None,
        updated_after: str | None = None,
        updated_before: str | None = None,
        name: str | None = None,
        kind: str | None = None,
        status: str | None = None,
        id: str | None = None,
        project_id: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Environments (Early Access).

        `GET /orgs/{org_id}/cloud/environments`
        """
        raise NotImplementedError

    @capability()
    def create_environment(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create New Environment (Early Access).

        `POST /orgs/{org_id}/cloud/environments`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_environment(self, org_id: str, environment_id: str) -> Any:
        """Delete Environment (Early Access).

        `DELETE /orgs/{org_id}/cloud/environments/{environment_id}`
        """
        raise NotImplementedError

    @capability()
    def update_environment(
        self, org_id: str, environment_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update Environment (Early Access).

        `PATCH /orgs/{org_id}/cloud/environments/{environment_id}`
        """
        raise NotImplementedError

    @capability()
    def get_permissions(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Generate Cloud Provider Permissions (Early Access).

        `POST /orgs/{org_id}/cloud/permissions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_resources(
        self,
        org_id: str,
        environment_id: str | None = None,
        resource_type: str | None = None,
        resource_id: str | None = None,
        native_id: str | None = None,
        id: str | None = None,
        platform: str | None = None,
        name: str | None = None,
        kind: str | None = None,
        location: str | None = None,
        removed: bool | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Resources (Early Access).

        `GET /orgs/{org_id}/cloud/resources`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_scan(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Scans (Early Access).

        `GET /orgs/{org_id}/cloud/scans`
        """
        raise NotImplementedError

    @capability()
    def create_scan(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create Scan (Early Access).

        `POST /orgs/{org_id}/cloud/scans`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_scan(self, org_id: str, scan_id: str) -> Any:
        """Get scan (Early Access).

        `GET /orgs/{org_id}/cloud/scans/{scan_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_collections(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
        name: str | None = None,
        is_generated: bool | None = None,
    ) -> Any:
        """Get collections.

        `GET /orgs/{org_id}/collections`
        """
        raise NotImplementedError

    @capability()
    def create_collection(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create a collection.

        `POST /orgs/{org_id}/collections`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_collection(self, org_id: str, collection_id: str) -> Any:
        """Delete a collection.

        `DELETE /orgs/{org_id}/collections/{collection_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_collection(self, org_id: str, collection_id: str) -> Any:
        """Get a collection.

        `GET /orgs/{org_id}/collections/{collection_id}`
        """
        raise NotImplementedError

    @capability()
    def update_collection(
        self, org_id: str, collection_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit a collection.

        `PATCH /orgs/{org_id}/collections/{collection_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_projects_collection(
        self, org_id: str, collection_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Remove projects from a collection.

        `DELETE /orgs/{org_id}/collections/{collection_id}/relationships/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_projects_of_collection(
        self,
        org_id: str,
        collection_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        sort: str | None = None,
        direction: str | None = None,
        target_id: list[str] | None = None,
        show: list[str] | None = None,
        integration: list[str] | None = None,
    ) -> Any:
        """Get projects from the specified collection.

        `GET /orgs/{org_id}/collections/{collection_id}/relationships/projects`
        """
        raise NotImplementedError

    @capability()
    def update_collection_with_projects(
        self, org_id: str, collection_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Add projects to a collection.

        `POST /orgs/{org_id}/collections/{collection_id}/relationships/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_container_image(
        self,
        org_id: str,
        image_ids: list[str] | None = None,
        platform: str | None = None,
        names: list[str] | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """List instances of container image.

        `GET /orgs/{org_id}/container_images`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_container_image(self, org_id: str, image_id: str) -> Any:
        """Get instance of container image.

        `GET /orgs/{org_id}/container_images/{image_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_image_target_refs(
        self,
        org_id: str,
        image_id: str,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """List instances of image target references for a container image.

        `GET /orgs/{org_id}/container_images/{image_id}/relationships/image_target_refs`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_container_registry_import_policy(self, org_id: str, integration_id: str) -> Any:
        """Delete a container registry import policy.

        `DELETE /orgs/{org_id}/container_import/{integration_id}/policy`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_container_registry_import_policy(self, org_id: str, integration_id: str) -> Any:
        """Get a container registry import policy.

        `GET /orgs/{org_id}/container_import/{integration_id}/policy`
        """
        raise NotImplementedError

    @capability()
    def update_container_registry_import_policy(
        self, org_id: str, integration_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a container registry import policy.

        `PATCH /orgs/{org_id}/container_import/{integration_id}/policy`
        """
        raise NotImplementedError

    @capability()
    def create_container_registry_import_policy(
        self, org_id: str, integration_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a container registry import policy.

        `POST /orgs/{org_id}/container_import/{integration_id}/policy`
        """
        raise NotImplementedError

    @capability()
    def create_container_registry_import_policy_dry_run(
        self, org_id: str, integration_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a dry run job for a container registry import policy.

        `POST /orgs/{org_id}/container_import/{integration_id}/policy/dry_run`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_dry_run_job(self, org_id: str, integration_id: str, job_id: str) -> Any:
        """Get a dry run job.

        `GET /orgs/{org_id}/container_import/{integration_id}/policy/dry_run/{job_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_findings_document_job(
        self,
        org_id: str,
        job_id: str,
        snyk_request_id: str | None = None,
        snyk_interaction_id: str | None = None,
    ) -> Any:
        """Get a findings-document job. (Early Access).

        `GET /orgs/{org_id}/document_jobs/{job_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_document(
        self,
        org_id: str,
        document_id: str,
        snyk_request_id: str | None = None,
        snyk_interaction_id: str | None = None,
    ) -> Any:
        """Get a completed findings document. (Early Access).

        `GET /orgs/{org_id}/documents/{document_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_package(self, org_id: str, ecosystem: str, package_name: str) -> Any:
        """Get a package (Early Access).

        `GET /orgs/{org_id}/ecosystems/{ecosystem}/packages/{package_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_package_version(
        self, org_id: str, ecosystem: str, package_name: str, package_version: str
    ) -> Any:
        """Get a package version (Early Access).

        `GET /orgs/{org_id}/ecosystems/{ecosystem}/packages/{package_name}/versions/{package_version}`
        """
        raise NotImplementedError

    @capability()
    def create_export(
        self,
        org_id: str,
        include_deleted: str | None = None,
        include_deactivated: str | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Start an export.

        `POST /orgs/{org_id}/export`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_export(self, org_id: str, export_id: str) -> Any:
        """Get export results.

        `GET /orgs/{org_id}/export/{export_id}`
        """
        raise NotImplementedError

    @capability()
    def create_test_findings_doc(
        self,
        org_id: str,
        body: dict[str, Any],
        snyk_request_id: str | None = None,
        snyk_interaction_id: str | None = None,
    ) -> Any:
        """Create a new findings document. (Early Access).

        `POST /orgs/{org_id}/findings/documents`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_assets_org(
        self,
        org_id: str,
        filter: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        fields: dict[str, Any] | None = None,
        meta_count: str | None = None,
    ) -> Any:
        """List or search all assets (synchronous) - Org scope (Early Access).

        `GET /orgs/{org_id}/inventory/assets`
        """
        raise NotImplementedError

    @capability()
    def update_assets_bulk_org(self, org_id: str, body: dict[str, Any]) -> Any:
        """Bulk update asset attributes - Org scope (Early Access).

        `PATCH /orgs/{org_id}/inventory/assets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_filter_fields_org(
        self,
        org_id: str,
        asset_types: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """Get available filter fields - Org scope (Early Access).

        `GET /orgs/{org_id}/inventory/assets/filters`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_filter_values_org(
        self,
        org_id: str,
        filter_id: str,
        q: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        keys_only: bool | None = None,
        key: str | None = None,
    ) -> Any:
        """Get filter value suggestions (autocomplete) - Org scope (Early Access).

        `GET /orgs/{org_id}/inventory/assets/filters/{filter_id}/values`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group_fields_org(
        self,
        org_id: str,
        asset_types: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """Get available group fields - Org scope (Early Access).

        `GET /orgs/{org_id}/inventory/assets/groups`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group_values_org(
        self,
        org_id: str,
        group_field_id: str,
        asset_types: str | None = None,
        filter: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        meta_fields: list[str] | None = None,
        aggregate: dict[str, Any] | None = None,
    ) -> Any:
        """Get group value aggregation - Org scope (Early Access).

        `GET /orgs/{org_id}/inventory/assets/groups/{group_field_id}/values`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_id_by_key_org(
        self, org_id: str, type: str, key: str, subtype: str | None = None
    ) -> Any:
        """Get an asset id by natural key or alias - Org scope (Early Access).

        `GET /orgs/{org_id}/inventory/assets/id`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_by_key_org(
        self,
        org_id: str,
        type: str,
        key: str,
        subtype: str | None = None,
        fields: dict[str, Any] | None = None,
    ) -> Any:
        """Look up an asset by natural key or alias - Org scope (Early Access).

        `GET /orgs/{org_id}/inventory/assets/lookup`
        """
        raise NotImplementedError

    @capability()
    def create_asset_search_org(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create an asset search (asynchronous) - Org scope (Early Access).

        `POST /orgs/{org_id}/inventory/assets/searches`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_search_results_org(
        self,
        org_id: str,
        search_id: str,
        sort: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        fields: dict[str, Any] | None = None,
    ) -> Any:
        """Retrieve asset search results (asynchronous) - Org scope (Early Access).

        `GET /orgs/{org_id}/inventory/assets/searches/{search_id}/results`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_org(
        self, org_id: str, asset_id: str, fields: dict[str, Any] | None = None
    ) -> Any:
        """Get a single asset by ID - Org scope (Early Access).

        `GET /orgs/{org_id}/inventory/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability()
    def update_asset_org(self, org_id: str, asset_id: str, body: dict[str, Any]) -> Any:
        """Update asset attributes - Org scope (Early Access).

        `PATCH /orgs/{org_id}/inventory/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_asset_projects_org(
        self,
        org_id: str,
        asset_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        canonical: str | None = None,
        target_id: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """List projects for an asset (org scope) (Early Access).

        `GET /orgs/{org_id}/inventory/assets/{asset_id}/relationships/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_asset_targets_org(
        self,
        org_id: str,
        asset_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List targets for an asset (org scope) (Early Access).

        `GET /orgs/{org_id}/inventory/assets/{asset_id}/relationships/targets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_org_invitation(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List pending user invitations to an organization.

        `GET /orgs/{org_id}/invites`
        """
        raise NotImplementedError

    @capability()
    def create_org_invitation(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Invite a user to an organization.

        `POST /orgs/{org_id}/invites`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_org_invitation(self, org_id: str, invite_id: str) -> Any:
        """Cancel a pending user invitations to an organization.

        `DELETE /orgs/{org_id}/invites/{invite_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_org_issues(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        scan_item_id: str | None = None,
        scan_item_type: str | None = None,
        type: str | None = None,
        updated_before: str | None = None,
        updated_after: str | None = None,
        created_before: str | None = None,
        created_after: str | None = None,
        source_types: list[str] | None = None,
        project_status: str | None = None,
        effective_severity_level: list[str] | None = None,
        status: list[str] | None = None,
        ignored: bool | None = None,
        include_code_flows: bool | None = None,
    ) -> Any:
        """Get issues by org ID.

        `GET /orgs/{org_id}/issues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_issue_by_issue_id(
        self, org_id: str, issue_id: str, include_code_flows: bool | None = None
    ) -> Any:
        """Get an issue.

        `GET /orgs/{org_id}/issues/{issue_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_export_job_status(self, org_id: str, export_id: str) -> Any:
        """Get export status.

        `GET /orgs/{org_id}/jobs/export/{export_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_org_assignments(self, org_id: str, body: dict[str, Any]) -> Any:
        """Bulk deletion of assignments in an organization (Early Access). Deprecated.

        `DELETE /orgs/{org_id}/learn/assignments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_org_assignments(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Retrieve a list of assignments for an organization (Early Access). Deprecated.

        `GET /orgs/{org_id}/learn/assignments`
        """
        raise NotImplementedError

    @capability()
    def update_org_assignments(self, org_id: str, body: dict[str, Any]) -> Any:
        """Update due date for assignments in an organization. (Early Access). Deprecated.

        `PATCH /orgs/{org_id}/learn/assignments`
        """
        raise NotImplementedError

    @capability()
    def create_org_assignments(self, org_id: str, body: dict[str, Any]) -> Any:
        """Bulk creation of assignments for users in an organization. (Early Access). Deprecated.

        `POST /orgs/{org_id}/learn/assignments`
        """
        raise NotImplementedError

    @capability()
    def delete_org_assignments_bulk(self, org_id: str, body: dict[str, Any]) -> Any:
        """Bulk deletion of assignments in an organization (Early Access). Deprecated.

        `POST /orgs/{org_id}/learn/assignments/bulk_delete`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_catalog_progress(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        type: str | None = None,
        title: str | None = None,
        cwes: list[str] | None = None,
        cves: list[str] | None = None,
    ) -> Any:
        """Get collective learning progress (Early Access). Deprecated.

        `GET /orgs/{org_id}/learn/progress/catalog`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users_progress(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        type: str | None = None,
        title: str | None = None,
        titles: list[str] | None = None,
        status: str | None = None,
        emails: list[str] | None = None,
        completion_interval: str | None = None,
    ) -> Any:
        """Get individual user learning progress (Early Access). Deprecated.

        `GET /orgs/{org_id}/learn/progress/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_org_memberships(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        sort_by: str | None = None,
        sort_order: str | None = None,
        email: str | None = None,
        user_id: str | None = None,
        username: str | None = None,
        role_name: str | None = None,
    ) -> Any:
        """Get all memberships of the org.

        `GET /orgs/{org_id}/memberships`
        """
        raise NotImplementedError

    @capability()
    def create_org_membership(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create a org membership for a user with role.

        `POST /orgs/{org_id}/memberships`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_org_membership(self, org_id: str, membership_id: str) -> Any:
        """Remove user's org membership.

        `DELETE /orgs/{org_id}/memberships/{membership_id}`
        """
        raise NotImplementedError

    @capability()
    def update_org_membership(
        self, org_id: str, membership_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a org membership for a user with role.

        `PATCH /orgs/{org_id}/memberships/{membership_id}`
        """
        raise NotImplementedError

    @capability()
    def list_issues_for_many_purls(
        self, org_id: str, body: dict[str, Any], ignore_case: bool | None = None
    ) -> Any:
        """List issues for a given set of packages (Currently not available to all customers).

        `POST /orgs/{org_id}/packages/issues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issues_per_purl(
        self,
        org_id: str,
        purl: str,
        offset: int | None = None,
        limit: int | None = None,
        ignore_case: bool | None = None,
    ) -> Any:
        """List issues for a package.

        `GET /orgs/{org_id}/packages/{purl}/issues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_policies(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        search: str | None = None,
        order_by: str | None = None,
        order_direction: str | None = None,
        review: list[str] | None = None,
        expires_before: str | None = None,
        expires_after: str | None = None,
        expires_never: bool | None = None,
    ) -> Any:
        """Get org-level policies.

        `GET /orgs/{org_id}/policies`
        """
        raise NotImplementedError

    @capability()
    def create_org_policy(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create a new org-level policy.

        `POST /orgs/{org_id}/policies`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_org_policy(self, org_id: str, policy_id: str) -> Any:
        """Delete an org-level policy.

        `DELETE /orgs/{org_id}/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_policy(self, org_id: str, policy_id: str) -> Any:
        """Get an org-level policy.

        `GET /orgs/{org_id}/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability()
    def update_org_policy(
        self, org_id: str, policy_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an org-level policy.

        `PATCH /orgs/{org_id}/policies/{policy_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_policy_events(
        self,
        org_id: str,
        policy_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List org policy events (Early Access).

        `GET /orgs/{org_id}/policies/{policy_id}/events`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_org_projects(
        self,
        org_id: str,
        target_id: list[str] | None = None,
        target_reference: str | None = None,
        target_file: str | None = None,
        target_runtime: str | None = None,
        meta_count: str | None = None,
        ids: list[str] | None = None,
        names: list[str] | None = None,
        names_start_with: list[str] | None = None,
        origins: list[str] | None = None,
        types: list[str] | None = None,
        expand: list[str] | None = None,
        meta_latest_issue_counts: bool | None = None,
        meta_latest_dependency_total: bool | None = None,
        cli_monitored_before: str | None = None,
        cli_monitored_after: str | None = None,
        importing_user_public_id: list[str] | None = None,
        tags: list[str] | None = None,
        business_criticality: list[str] | None = None,
        environment: list[str] | None = None,
        lifecycle: list[str] | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List all Projects for an Org with the given Org ID.

        `GET /orgs/{org_id}/projects`
        """
        raise NotImplementedError

    @capability()
    def delete_org_projects(self, org_id: str, body: dict[str, Any]) -> Any:
        """Delete several projects in one request.

        `POST /orgs/{org_id}/projects/bulk-delete`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_org_project(self, org_id: str, project_id: str) -> Any:
        """Delete project by project ID.

        `DELETE /orgs/{org_id}/projects/{project_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_project(
        self,
        org_id: str,
        project_id: str,
        expand: list[str] | None = None,
        meta_latest_issue_counts: bool | None = None,
        meta_latest_dependency_total: bool | None = None,
    ) -> Any:
        """Get project by project ID.

        `GET /orgs/{org_id}/projects/{project_id}`
        """
        raise NotImplementedError

    @capability()
    def update_org_project(
        self,
        org_id: str,
        project_id: str,
        expand: list[str] | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Updates project by project ID.

        `PATCH /orgs/{org_id}/projects/{project_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sbom(
        self,
        org_id: str,
        project_id: str,
        format: str | None = None,
        exclude: list[str] | None = None,
        go_module_level: bool | None = None,
    ) -> Any:
        """Get a project’s SBOM document.

        `GET /orgs/{org_id}/projects/{project_id}/sbom`
        """
        raise NotImplementedError

    @capability()
    def create_sbom_test_run(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create an SBOM test run (Early Access).

        `POST /orgs/{org_id}/sbom_tests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sbom_test_status(self, org_id: str, job_id: str) -> Any:
        """Gets an SBOM test run status (Early Access).

        `GET /orgs/{org_id}/sbom_tests/{job_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sbom_test_result(
        self,
        org_id: str,
        job_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Gets an SBOM test run result (Early Access).

        `GET /orgs/{org_id}/sbom_tests/{job_id}/results`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_many_org_service_accounts(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of organization service accounts.

        `GET /orgs/{org_id}/service_accounts`
        """
        raise NotImplementedError

    @capability()
    def create_org_service_account(self, org_id: str, body: dict[str, Any]) -> Any:
        """Create a service account for an organization.

        `POST /orgs/{org_id}/service_accounts`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_service_account(self, org_id: str, serviceaccount_id: str) -> Any:
        """Delete a service account in an organization.

        `DELETE /orgs/{org_id}/service_accounts/{serviceaccount_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_one_org_service_account(self, org_id: str, serviceaccount_id: str) -> Any:
        """Get an organization service account.

        `GET /orgs/{org_id}/service_accounts/{serviceaccount_id}`
        """
        raise NotImplementedError

    @capability()
    def update_org_service_account(
        self, org_id: str, serviceaccount_id: str, body: dict[str, Any]
    ) -> Any:
        """Update an organization service account.

        `PATCH /orgs/{org_id}/service_accounts/{serviceaccount_id}`
        """
        raise NotImplementedError

    @capability()
    def update_org_service_account_secret(
        self, org_id: str, serviceaccount_id: str, body: dict[str, Any]
    ) -> Any:
        """Manage an organization service account's client secret.

        `POST /orgs/{org_id}/service_accounts/{serviceaccount_id}/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_iac_settings_for_org(self, org_id: str) -> Any:
        """Get the Infrastructure as Code Settings for an org.

        `GET /orgs/{org_id}/settings/iac`
        """
        raise NotImplementedError

    @capability()
    def update_iac_settings_for_org(self, org_id: str, body: dict[str, Any] | None = None) -> Any:
        """Update the Infrastructure as Code Settings for an org.

        `PATCH /orgs/{org_id}/settings/iac`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_org_languages_settings(
        self,
        org_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get language settings for an organization (Early Access).

        `GET /orgs/{org_id}/settings/open_source/languages`
        """
        raise NotImplementedError

    @capability()
    def update_org_languages_settings(
        self, org_id: str, language: str, body: dict[str, Any]
    ) -> Any:
        """Update language settings for an organization (Early Access).

        `PATCH /orgs/{org_id}/settings/open_source/languages/{language}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_open_source_settings_for_org(self, org_id: str) -> Any:
        """Get the Open Source Settings for an Org. (Early Access).

        `GET /orgs/{org_id}/settings/opensource`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_opensource_broker_setting_for_org(self, org_id: str) -> Any:
        """Delete opensource broker setting for organization.

        `DELETE /orgs/{org_id}/settings/opensource/broker`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_opensource_broker_setting(self, org_id: str) -> Any:
        """Get opensource broker setting for organization.

        `GET /orgs/{org_id}/settings/opensource/broker`
        """
        raise NotImplementedError

    @capability()
    def enable_opensource_broker_for_org(
        self, org_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Enable opensource broker for organization.

        `POST /orgs/{org_id}/settings/opensource/broker`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_opensource_broker_ecosystem_settings_for_org(self, org_id: str, ecosystem: str) -> Any:
        """Get opensource broker settings of ecosystem for organization.

        `GET /orgs/{org_id}/settings/opensource/{ecosystem}/broker`
        """
        raise NotImplementedError

    @capability()
    def update_opensource_broker_ecosystem_settings_for_org(
        self, org_id: str, ecosystem: str, body: dict[str, Any]
    ) -> Any:
        """Update opensource broker settings of ecosystem for organization.

        `PATCH /orgs/{org_id}/settings/opensource/{ecosystem}/broker`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_opensource_private_registry_ecosystem_settings_for_org(
        self, org_id: str, ecosystem: str
    ) -> Any:
        """Get opensource private registry settings of ecosystem for organization.

        `GET /orgs/{org_id}/settings/opensource/{ecosystem}/private-registries`
        """
        raise NotImplementedError

    @capability()
    def update_opensource_private_registry_ecosystem_settings_for_org(
        self, org_id: str, ecosystem: str, body: dict[str, Any]
    ) -> Any:
        """Update opensource private registry settings of ecosystem for organization.

        `PATCH /orgs/{org_id}/settings/opensource/{ecosystem}/private-registries`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sast_settings(self, org_id: str) -> Any:
        """Retrieves the SAST settings for an org.

        `GET /orgs/{org_id}/settings/sast`
        """
        raise NotImplementedError

    @capability()
    def update_org_sast_settings(self, org_id: str, body: dict[str, Any]) -> Any:
        """Enable/Disable the Snyk Code settings for an org.

        `PATCH /orgs/{org_id}/settings/sast`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_secrets_settings(self, org_id: str) -> Any:
        """Retrieves the Secrets settings for an org (Early Access).

        `GET /orgs/{org_id}/settings/secrets`
        """
        raise NotImplementedError

    @capability()
    def update_org_secrets_settings(self, org_id: str, body: dict[str, Any]) -> Any:
        """Update the Secrets settings for an org (Early Access).

        `PATCH /orgs/{org_id}/settings/secrets`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_slack_default_notification_settings(self, org_id: str, bot_id: str) -> Any:
        """Remove the given Slack App integration.

        `DELETE /orgs/{org_id}/slack_app/{bot_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_slack_default_notification_settings(self, org_id: str, bot_id: str) -> Any:
        """Get Slack integration default notification settings.

        `GET /orgs/{org_id}/slack_app/{bot_id}`
        """
        raise NotImplementedError

    @capability()
    def create_slack_default_notification_settings(
        self, org_id: str, bot_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create new Slack notification default settings.

        `POST /orgs/{org_id}/slack_app/{bot_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_slack_project_notification_settings_collection(
        self,
        org_id: str,
        bot_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Slack notification settings overrides for projects.

        `GET /orgs/{org_id}/slack_app/{bot_id}/projects`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_slack_project_notification_settings(
        self, org_id: str, bot_id: str, project_id: str
    ) -> Any:
        """Remove Slack settings override for a project.

        `DELETE /orgs/{org_id}/slack_app/{bot_id}/projects/{project_id}`
        """
        raise NotImplementedError

    @capability()
    def update_slack_project_notification_settings(
        self, org_id: str, bot_id: str, project_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update Slack notification settings for a project.

        `PATCH /orgs/{org_id}/slack_app/{bot_id}/projects/{project_id}`
        """
        raise NotImplementedError

    @capability()
    def create_slack_project_notification_settings(
        self, org_id: str, bot_id: str, project_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a new Slack settings override for a given project.

        `POST /orgs/{org_id}/slack_app/{bot_id}/projects/{project_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_channels(
        self,
        org_id: str,
        tenant_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of Slack channels.

        `GET /orgs/{org_id}/slack_app/{tenant_id}/channels`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_channel_name_by_id(self, org_id: str, tenant_id: str, channel_id: str) -> Any:
        """Get Slack Channel name by Slack Channel ID.

        `GET /orgs/{org_id}/slack_app/{tenant_id}/channels/{channel_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_orgs_targets(
        self,
        org_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        count: bool | None = None,
        limit: int | None = None,
        is_private: bool | None = None,
        exclude_empty: bool | None = None,
        url: str | None = None,
        source_types: list[str] | None = None,
        display_name: str | None = None,
        created_gte: str | None = None,
    ) -> Any:
        """Get targets by org ID.

        `GET /orgs/{org_id}/targets`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_orgs_target(self, org_id: str, target_id: str) -> Any:
        """Delete target by target ID.

        `DELETE /orgs/{org_id}/targets/{target_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_orgs_target(self, org_id: str, target_id: str) -> Any:
        """Get target by target ID.

        `GET /orgs/{org_id}/targets/{target_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_job(
        self,
        org_id: str,
        job_id: str,
        snyk_request_id: str | None = None,
        snyk_interaction_id: str | None = None,
    ) -> Any:
        """Get a test job. (Early Access).

        `GET /orgs/{org_id}/test_jobs/{job_id}`
        """
        raise NotImplementedError

    @capability()
    def create_test(
        self,
        org_id: str,
        body: dict[str, Any],
        snyk_request_id: str | None = None,
        snyk_interaction_id: str | None = None,
    ) -> Any:
        """Create a new test. (Early Access).

        `POST /orgs/{org_id}/tests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_test(
        self,
        org_id: str,
        test_id: str,
        snyk_request_id: str | None = None,
        snyk_interaction_id: str | None = None,
    ) -> Any:
        """Get a test. (Early Access).

        `GET /orgs/{org_id}/tests/{test_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_component_findings(
        self,
        org_id: str,
        test_id: str,
        component_id: str,
        snyk_request_id: str | None = None,
        snyk_interaction_id: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List findings for a component. (Early Access).

        `GET /orgs/{org_id}/tests/{test_id}/components/{component_id}/findings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_findings(
        self,
        org_id: str,
        test_id: str,
        snyk_request_id: str | None = None,
        snyk_interaction_id: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List findings for a test. (Early Access).

        `GET /orgs/{org_id}/tests/{test_id}/findings`
        """
        raise NotImplementedError

    @capability()
    def create_upload_revision(
        self,
        org_id: str,
        user_agent: str,
        snyk_request_id: str | None = None,
        content_encoding: str | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Create a new upload revision.

        `POST /orgs/{org_id}/upload_revisions`
        """
        raise NotImplementedError

    @capability()
    def update_upload_revision(
        self,
        org_id: str,
        upload_revision_id: str,
        user_agent: str,
        snyk_request_id: str | None = None,
        content_encoding: str | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Update an upload revision.

        `PATCH /orgs/{org_id}/upload_revisions/{upload_revision_id}`
        """
        raise NotImplementedError

    @capability()
    def create_upload_revision_files(
        self,
        org_id: str,
        upload_revision_id: str,
        user_agent: str,
        snyk_request_id: str | None = None,
        content_encoding: str | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Populate an upload revision.

        `POST /orgs/{org_id}/upload_revisions/{upload_revision_id}/files`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user(self, org_id: str, id: str) -> Any:
        """Get user by ID (Early Access).

        `GET /orgs/{org_id}/users/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_self(self) -> Any:
        """My User Details.

        `GET /self`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_access_requests(
        self,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        org_id: list[str] | None = None,
    ) -> Any:
        """Get access requests (Early Access).

        `GET /self/access_requests`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_installed_apps(
        self,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of Snyk Apps that can act on your behalf.

        `GET /self/apps`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_app_installs_for_user(
        self,
        expand: list[str] | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of Snyk Apps installed for a user.

        `GET /self/apps/installs`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_user_app_install_by_id(self, install_id: str) -> Any:
        """Revoke a Snyk App by install ID.

        `DELETE /self/apps/installs/{install_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def revoke_user_installed_app(self, app_id: str) -> Any:
        """Revoke a Snyk App by app ID.

        `DELETE /self/apps/{app_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_app_sessions(
        self,
        app_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of active OAuth sessions by app ID.

        `GET /self/apps/{app_id}/sessions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def revoke_user_app_session(self, app_id: str, session_id: str) -> Any:
        """Revoke the Snyk App session of an active user.

        `DELETE /self/apps/{app_id}/sessions/{session_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_personal_access_token(
        self,
        ending_before: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
    ) -> Any:
        """List personal access tokens.

        `GET /self/personal_access_tokens`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_personal_access_token(self, personal_access_token_id: str) -> Any:
        """Deletes a personal access token.

        `DELETE /self/personal_access_tokens/{personal_access_token_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_tenants(
        self,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        name: str | None = None,
    ) -> Any:
        """Get a list of all accessible Tenants.

        `GET /tenants`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_tenant(self, tenant_id: str) -> Any:
        """Get a single Tenant by ID.

        `GET /tenants/{tenant_id}`
        """
        raise NotImplementedError

    @capability()
    def update_tenant(self, tenant_id: str, body: dict[str, Any] | None = None) -> Any:
        """Update tenant.

        `PATCH /tenants/{tenant_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_app_installs_for_tenant(
        self,
        tenant_id: str,
        expand: list[str] | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get a list of Snyk Apps installed for a Tenant (Early Access).

        `GET /tenants/{tenant_id}/apps/installs`
        """
        raise NotImplementedError

    @capability()
    def create_tenant_app_install(self, tenant_id: str, body: dict[str, Any] | None = None) -> Any:
        """Install a Snyk App for a Tenant (Early Access).

        `POST /tenants/{tenant_id}/apps/installs`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_tenant_app_install_by_id(self, tenant_id: str, install_id: str) -> Any:
        """Revoke app authorization for a Snyk tenant with install ID (Early Access).

        `DELETE /tenants/{tenant_id}/apps/installs/{install_id}`
        """
        raise NotImplementedError

    @capability()
    def update_tenant_app_install_secret(
        self, tenant_id: str, install_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Manage client secret for non-interactive Snyk App installations (Early Access).

        `POST /tenants/{tenant_id}/apps/installs/{install_id}/secrets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_broker_connection_integrations(
        self,
        tenant_id: str,
        connection_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get Integrations using the current Broker connection.

        `GET /tenants/{tenant_id}/brokers/connections/{connection_id}/integrations`
        """
        raise NotImplementedError

    @capability()
    def create_broker_connection_integration(
        self, tenant_id: str, connection_id: str, org_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Creates Broker connection Integration Configuration.

        `POST /tenants/{tenant_id}/brokers/connections/{connection_id}/orgs/{org_id}/integration`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_broker_connection_integration(
        self, tenant_id: str, connection_id: str, org_id: str, integration_id: str
    ) -> Any:
        """Deletes an Integration for a Broker connection.

        `DELETE /tenants/{tenant_id}/brokers/connections/{connection_id}/orgs/{org_id}/integrations/{integration_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_broker_deployments_for_tenant(
        self,
        tenant_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Broker deployments for tenant.

        `GET /tenants/{tenant_id}/brokers/deployments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_connection_contexts(
        self,
        tenant_id: str,
        install_id: str,
        connection_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Connection contexts.

        `GET /tenants/{tenant_id}/brokers/installs/{install_id}/connections/{connection_id}/contexts`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_broker_context(self, tenant_id: str, install_id: str, context_id: str) -> Any:
        """Deletes broker context.

        `DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_connection_context(
        self,
        tenant_id: str,
        install_id: str,
        context_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Connection context.

        `GET /tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}`
        """
        raise NotImplementedError

    @capability()
    def update_broker_context(
        self, tenant_id: str, install_id: str, context_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Updates Broker Context.

        `PATCH /tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}`
        """
        raise NotImplementedError

    @capability()
    def update_broker_context_integration(
        self, tenant_id: str, install_id: str, context_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Updates an integration to be associated with a Broker context.

        `PATCH /tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}/integration`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_broker_context_integration(
        self, tenant_id: str, install_id: str, context_id: str, integration_id: str
    ) -> Any:
        """Deletes the Broker context association with an Integration.

        `DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/contexts/{context_id}/integrations/{integration_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_broker_deployments(
        self,
        tenant_id: str,
        install_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Broker deployments.

        `GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments`
        """
        raise NotImplementedError

    @capability()
    def create_broker_deployment(
        self, tenant_id: str, install_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Creates Broker Deployment.

        `POST /tenants/{tenant_id}/brokers/installs/{install_id}/deployments`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_broker_deployment(self, tenant_id: str, install_id: str, deployment_id: str) -> Any:
        """Deletes Broker deployment.

        `DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}`
        """
        raise NotImplementedError

    @capability()
    def update_broker_deployment(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Updates Broker deployment.

        `PATCH /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_broker_connections(self, tenant_id: str, install_id: str, deployment_id: str) -> Any:
        """Deletes Broker connections.

        `DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_broker_connections(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Broker connections.

        `GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections`
        """
        raise NotImplementedError

    @capability()
    def create_broker_connection(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Creates Broker connection.

        `POST /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_broker_connection(
        self, tenant_id: str, install_id: str, deployment_id: str, connection_id: str
    ) -> Any:
        """Deletes Broker connection.

        `DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_broker_connection(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        connection_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get Broker connection.

        `GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}`
        """
        raise NotImplementedError

    @capability()
    def update_broker_connection(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        connection_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Updates Broker connection.

        `PATCH /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_broker_orgs_for_bulk_migration(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        connection_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List organizations for bulk migration.

        `GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}/bulk_migration`
        """
        raise NotImplementedError

    @capability()
    def create_broker_orgs_for_bulk_migration(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        connection_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Performs bulk migration integrations to universal broker.

        `POST /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/connections/{connection_id}/bulk_migration`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_deployment_contexts(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Deployment contexts.

        `GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/contexts`
        """
        raise NotImplementedError

    @capability()
    def create_broker_context(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Create broker Context.

        `POST /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/contexts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_deployment_credentials(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List Deployment credentials.

        `GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials`
        """
        raise NotImplementedError

    @capability()
    def create_deployment_credential(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Create deployment credential.

        `POST /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_deployment_credential(
        self, tenant_id: str, install_id: str, deployment_id: str, credential_id: str
    ) -> Any:
        """Deletes Deployment credential.

        `DELETE /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials/{credential_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_deployment_credential(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        credential_id: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """Get Deployment credential.

        `GET /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials/{credential_id}`
        """
        raise NotImplementedError

    @capability()
    def update_deployment_credential(
        self,
        tenant_id: str,
        install_id: str,
        deployment_id: str,
        credential_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Updates Deployment credential.

        `PATCH /tenants/{tenant_id}/brokers/installs/{install_id}/deployments/{deployment_id}/credentials/{credential_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_assets_tenant(
        self,
        tenant_id: str,
        filter: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        fields: dict[str, Any] | None = None,
        meta_count: str | None = None,
    ) -> Any:
        """List or search all assets (synchronous) (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets`
        """
        raise NotImplementedError

    @capability()
    def update_assets_bulk_tenant(self, tenant_id: str, body: dict[str, Any]) -> Any:
        """Bulk update asset attributes (Early Access).

        `PATCH /tenants/{tenant_id}/inventory/assets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_filter_fields_tenant(
        self,
        tenant_id: str,
        asset_types: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """Get available filter fields (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets/filters`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_filter_values_tenant(
        self,
        tenant_id: str,
        filter_id: str,
        q: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        keys_only: bool | None = None,
        key: str | None = None,
    ) -> Any:
        """Get filter value suggestions (autocomplete) (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets/filters/{filter_id}/values`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group_fields_tenant(
        self,
        tenant_id: str,
        asset_types: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
    ) -> Any:
        """Get available group fields (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets/groups`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group_values_tenant(
        self,
        tenant_id: str,
        group_field_id: str,
        asset_types: str | None = None,
        filter: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        meta_fields: list[str] | None = None,
        aggregate: dict[str, Any] | None = None,
    ) -> Any:
        """Get group value aggregation (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets/groups/{group_field_id}/values`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_id_by_key_tenant(
        self, tenant_id: str, type: str, key: str, subtype: str | None = None
    ) -> Any:
        """Get an asset id by natural key or alias (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets/id`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_by_key_tenant(
        self,
        tenant_id: str,
        type: str,
        key: str,
        subtype: str | None = None,
        fields: dict[str, Any] | None = None,
    ) -> Any:
        """Look up an asset by natural key or alias (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets/lookup`
        """
        raise NotImplementedError

    @capability()
    def create_asset_search_tenant(self, tenant_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create an asset search (asynchronous) (Early Access).

        `POST /tenants/{tenant_id}/inventory/assets/searches`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_search_results_tenant(
        self,
        tenant_id: str,
        search_id: str,
        sort: str | None = None,
        limit: int | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        fields: dict[str, Any] | None = None,
    ) -> Any:
        """Retrieve asset search results (asynchronous) (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets/searches/{search_id}/results`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_asset_tenant(
        self, tenant_id: str, asset_id: str, fields: dict[str, Any] | None = None
    ) -> Any:
        """Get a single asset by ID (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability()
    def update_asset_tenant(self, tenant_id: str, asset_id: str, body: dict[str, Any]) -> Any:
        """Update asset attributes (Early Access).

        `PATCH /tenants/{tenant_id}/inventory/assets/{asset_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_asset_projects_tenant(
        self,
        tenant_id: str,
        asset_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        canonical: str | None = None,
        target_id: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """List projects for an asset (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets/{asset_id}/relationships/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_asset_targets_tenant(
        self,
        tenant_id: str,
        asset_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List targets for an asset (Early Access).

        `GET /tenants/{tenant_id}/inventory/assets/{asset_id}/relationships/targets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_tenant_memberships(
        self,
        tenant_id: str,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        sort_by: str | None = None,
        sort_order: str | None = None,
        email: str | None = None,
        user_id: str | None = None,
        name: str | None = None,
        username: str | None = None,
        connection_type: str | None = None,
        role_name: str | None = None,
        account_type: str | None = None,
    ) -> Any:
        """Get all memberships of the tenant (Early Access).

        `GET /tenants/{tenant_id}/memberships`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_tenant_membership(self, tenant_id: str, membership_id: str) -> Any:
        """Delete an individual tenant membership for a single user. (Early Access).

        `DELETE /tenants/{tenant_id}/memberships/{membership_id}`
        """
        raise NotImplementedError

    @capability()
    def update_tenant_membership(
        self, tenant_id: str, membership_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update tenant membership (Early Access).

        `PATCH /tenants/{tenant_id}/memberships/{membership_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_models(
        self,
        tenant_id: str,
        provider: list[str] | None = None,
        has_risk_assessment: bool | None = None,
        risk_assessment_complete: bool | None = None,
        last_updated_after: str | None = None,
        model_name: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
        meta_count: str | None = None,
    ) -> Any:
        """List models (Early Access).

        `GET /tenants/{tenant_id}/risk_db/models`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_model(self, tenant_id: str, model_id: str) -> Any:
        """Get a model (Early Access).

        `GET /tenants/{tenant_id}/risk_db/models/{model_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_tenant_roles(
        self,
        tenant_id: str,
        name: str | None = None,
        custom: bool | None = None,
        assignable_by_me: bool | None = None,
        expand_permissions: bool | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        limit: int | None = None,
    ) -> Any:
        """List all available roles for a given tenant (Early Access).

        `GET /tenants/{tenant_id}/roles`
        """
        raise NotImplementedError

    @capability()
    def create_tenant_role(self, tenant_id: str, body: dict[str, Any] | None = None) -> Any:
        """Create a custom tenant role for a given tenant (Early Access).

        `POST /tenants/{tenant_id}/roles`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_tenant_role(self, tenant_id: str, role_id: str) -> Any:
        """Delete a specific tenant role by its id and its tenant id. (Early Access).

        `DELETE /tenants/{tenant_id}/roles/{role_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_tenant_role(
        self, tenant_id: str, role_id: str, has_users_assigned: bool | None = None
    ) -> Any:
        """Return a specific role by its id and its tenant id. (Early Access).

        `GET /tenants/{tenant_id}/roles/{role_id}`
        """
        raise NotImplementedError

    @capability()
    def update_tenant_role(
        self,
        tenant_id: str,
        role_id: str,
        force: bool | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Update a specific tenant role by its id and its tenant id. (Early Access).

        `PATCH /tenants/{tenant_id}/roles/{role_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Send one `GET` request to any path."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_head(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Send one `HEAD` request to any path."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_put(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `PUT` request to any path."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_delete(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `DELETE` request to any path."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `POST` request to any path."""
        raise NotImplementedError

    @capability()
    def api_patch(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `PATCH` request to any path."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_download(
        self, path: str, to: str, query: dict[str, Any] | None = None, sha256: str | None = None
    ) -> Any:
        """Save what `api_get` would read into the file `to`, and give its `path`, `size` and
        `sha256`. A relative `to` stays in the project's folder.
        """
        raise NotImplementedError
