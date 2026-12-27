"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class Jira(Driver):
    """The Jira Cloud platform REST API, version 1001.0.0-SNAPSHOT-b645a4b125af27868e93be51f0205cb9f3c1026d.

    632 operations, by tag, and a raw call for each method:

    - Agents: start_batch, start_uniform, search_agent_sessions, get_repositories
    - Announcement banner: get_banner, set_banner
    - Issue custom field configuration (apps): get_custom_fields_configurations,
      get_custom_field_configuration, update_custom_field_configuration
    - Issue custom field values (apps): update_multiple_custom_field_values,
      update_custom_field_value
    - Jira settings: get_application_property, get_advanced_settings,
      set_application_property, get_configuration
    - Application roles: get_all_application_roles, get_application_role
    - Issue attachments: get_attachment_content, get_attachment_meta,
      get_attachment_thumbnail, remove_attachment, get_attachment,
      expand_attachment_for_humans, expand_attachment_for_machines, add_attachment
    - Audit records: get_audit_records
    - Avatars: get_all_system_avatars, get_avatars, store_avatar, delete_avatar,
      get_avatar_image_by_type, get_avatar_image_by_id, get_avatar_image_by_owner
    - Issue bulk operations: submit_bulk_delete, get_bulk_editable_fields, submit_bulk_edit,
      submit_bulk_move, get_available_transitions, submit_bulk_transition,
      submit_bulk_unwatch, submit_bulk_watch, get_bulk_operation_progress
    - Issues: get_bulk_changelogs, get_events, create_issue, archive_issues_async,
      archive_issues, create_issues, bulk_fetch_issues, get_create_issue_meta,
      get_create_issue_meta_issue_types, get_create_issue_meta_issue_type_id,
      get_issue_adf_limit_report, get_issue_limit_report, unarchive_issues, delete_issue,
      get_issue, edit_issue, assign_issue, get_change_logs, get_change_logs_by_ids,
      get_edit_issue_meta, notify, get_transitions, do_transition, export_archived_issues
    - Classification levels: get_all_user_data_classification_levels
    - Issue comments: get_comments_by_ids, get_comments, add_comment, delete_comment,
      get_comment, update_comment
    - Issue comment properties: get_comment_property_keys, delete_comment_property,
      get_comment_property, set_comment_property
    - Project components: find_components_for_projects, create_component, delete_component,
      get_component, update_component, get_component_related_issues,
      get_project_components_paginated, get_project_components
    - Field schemes: get_field_association_schemes, create_field_association_scheme,
      remove_fields_associated_with_schemes, update_fields_associated_with_schemes,
      remove_field_association_scheme_item_parameters,
      update_field_association_scheme_item_parameters, get_projects_with_field_schemes,
      associate_projects_to_field_association_schemes, delete_field_association_scheme,
      get_field_association_scheme_by_id, update_field_association_scheme,
      clone_field_association_scheme, search_field_association_scheme_fields,
      get_field_association_scheme_item_parameters, search_field_association_scheme_projects
    - Time tracking: get_selected_time_tracking_implementation,
      select_time_tracking_implementation, get_available_time_tracking_implementations,
      get_shared_time_tracking_configuration, set_shared_time_tracking_configuration
    - Issue custom field options: get_custom_field_option, get_options_for_context,
      create_custom_field_option, update_custom_field_option, reorder_custom_field_options,
      delete_custom_field_option, replace_custom_field_option
    - Dashboards: get_all_dashboards, create_dashboard, bulk_edit_dashboards,
      get_all_available_dashboard_gadgets, get_dashboards_paginated, get_all_gadgets,
      add_gadget, remove_gadget, update_gadget, get_dashboard_item_property_keys,
      delete_dashboard_item_property, get_dashboard_item_property,
      set_dashboard_item_property, delete_dashboard, get_dashboard, update_dashboard,
      copy_dashboard
    - App data policies: get_policy, get_policies
    - Jira expressions: analyse_expression, evaluate_jira_expression,
      evaluate_jsis_jira_expression
    - Issue fields: get_fields, create_custom_field, get_fields_paginated,
      get_trashed_fields_paginated, update_custom_field, get_field_project_associations,
      get_contexts_for_field_deprecated, delete_custom_field, restore_custom_field,
      trash_custom_field, get_project_fields
    - Issue custom field associations: remove_associations, create_associations
    - Issue custom field contexts: get_contexts_for_field, create_custom_field_context,
      get_default_values, set_default_values, get_context_default_values,
      set_context_default_values, get_issue_type_mappings_for_contexts,
      get_custom_field_contexts_for_projects_and_issue_types, get_project_context_mapping,
      delete_custom_field_context, update_custom_field_context, add_issue_types_to_context,
      remove_issue_types_from_context, assign_projects_to_custom_field_context,
      remove_custom_field_context_from_projects
    - Screens: get_screens_for_field, get_screens, create_screen,
      add_field_to_default_screen, delete_screen, update_screen, get_available_screen_fields
    - Issue custom field options (apps): get_all_issue_field_options,
      create_issue_field_option, get_selectable_issue_field_options,
      get_visible_issue_field_options, delete_issue_field_option, get_issue_field_option,
      update_issue_field_option, replace_issue_field_option
    - Issue field configurations: get_all_field_configurations, create_field_configuration,
      delete_field_configuration, update_field_configuration, get_field_configuration_items,
      update_field_configuration_items, get_all_field_configuration_schemes,
      create_field_configuration_scheme, get_field_configuration_scheme_mappings,
      get_field_configuration_scheme_project_mapping,
      assign_field_configuration_scheme_to_project, delete_field_configuration_scheme,
      update_field_configuration_scheme, set_field_configuration_scheme_mapping,
      remove_issue_types_from_global_field_configuration_scheme
    - Filters: create_filter, get_favourite_filters, get_my_filters, get_filters_paginated,
      delete_filter, get_filter, update_filter, reset_columns, get_columns, set_columns,
      delete_favourite_for_filter, set_favourite_for_filter, change_filter_owner
    - Filter sharing: get_default_share_scope, set_default_share_scope,
      get_share_permissions, add_share_permission, delete_share_permission,
      get_share_permission
    - Issue panels: bulk_pin_unpin_projects_async, get_bulk_pin_status
    - Groups: remove_group, get_group, create_group, bulk_get_groups, get_users_from_group,
      remove_user_from_group, add_user_to_group, find_groups
    - Group and user picker: find_users_and_groups
    - License metrics: get_license, get_approximate_license_count,
      get_approximate_application_license_count
    - JQL: get_audit_entries, get_auto_complete, get_auto_complete_post,
      get_field_auto_complete_for_query_string, parse_jql_queries, migrate_queries,
      sanitise_jql_queries
    - Issue search: get_issue_picker_resource, match_issues, search_for_issues_using_jql,
      search_for_issues_using_jql_post, count_issues, search_and_reconsile_issues_using_jql,
      search_and_reconsile_issues_using_jql_post
    - Issue properties: bulk_set_issues_properties_list, bulk_set_issue_properties_by_issue,
      bulk_delete_issue_property, bulk_set_issue_property, get_issue_property_keys,
      delete_issue_property, get_issue_property, set_issue_property
    - Issue watchers: get_is_watching_issue_bulk, remove_watcher, get_issue_watchers,
      add_watcher
    - Issue remote links: delete_remote_issue_link_by_global_id, get_remote_issue_links,
      create_or_update_remote_issue_link, delete_remote_issue_link_by_id,
      get_remote_issue_link_by_id, update_remote_issue_link
    - Issue votes: remove_vote, get_votes, add_vote
    - Issue worklogs: bulk_delete_worklogs, get_issue_worklog, add_worklog,
      bulk_move_worklogs, delete_worklog, get_worklog, update_worklog,
      get_ids_of_worklogs_deleted_since, get_worklogs_for_ids,
      get_ids_of_worklogs_modified_since
    - Issue worklog properties: get_worklog_property_keys, delete_worklog_property,
      get_worklog_property, set_worklog_property
    - Issue links: link_issues, delete_issue_link, get_issue_link
    - Issue link types: get_issue_link_types, create_issue_link_type,
      delete_issue_link_type, get_issue_link_type, update_issue_link_type
    - Issue security schemes: get_issue_security_schemes, create_issue_security_scheme,
      get_security_levels, set_default_levels, get_security_level_members,
      search_projects_using_security_schemes, associate_schemes_to_projects,
      search_security_schemes, get_issue_security_scheme, update_issue_security_scheme,
      delete_security_scheme, add_security_level, remove_level, update_security_level,
      add_security_level_members, remove_member_from_security_level
    - Issue security level: get_issue_security_level_members, get_issue_security_level
    - Issue types: get_issue_all_types, create_issue_type, get_issue_types_for_project,
      delete_issue_type, get_issue_type, update_issue_type, get_alternative_issue_types,
      create_issue_type_avatar
    - Issue type properties: get_issue_type_property_keys, delete_issue_type_property,
      get_issue_type_property, set_issue_type_property
    - Issue type schemes: get_all_issue_type_schemes, create_issue_type_scheme,
      get_issue_type_schemes_mapping, get_issue_type_scheme_for_projects,
      assign_issue_type_scheme_to_project, delete_issue_type_scheme,
      update_issue_type_scheme, add_issue_types_to_issue_type_scheme,
      reorder_issue_types_in_issue_type_scheme, remove_issue_type_from_issue_type_scheme
    - Issue type screen schemes: get_issue_type_screen_schemes,
      create_issue_type_screen_scheme, get_issue_type_screen_scheme_mappings,
      get_issue_type_screen_scheme_project_associations,
      assign_issue_type_screen_scheme_to_project, delete_issue_type_screen_scheme,
      update_issue_type_screen_scheme, append_mappings_for_issue_type_screen_scheme,
      update_default_screen_scheme, remove_mappings_from_issue_type_screen_scheme,
      get_projects_for_issue_type_screen_scheme
    - JQL functions (apps): get_precomputations, update_precomputations,
      get_precomputations_by_id
    - Labels: get_all_labels
    - Permissions: get_my_permissions, get_all_permissions, get_bulk_permissions,
      get_permitted_projects
    - Myself: remove_preference, get_preference, set_preference, get_locale, set_locale,
      get_current_user
    - Issue notification schemes: get_notification_schemes, create_notification_scheme,
      get_notification_scheme_to_project_mappings, get_notification_scheme,
      update_notification_scheme, add_notifications, delete_notification_scheme,
      remove_notification_from_notification_scheme
    - Permission schemes: get_all_permission_schemes, create_permission_scheme,
      delete_permission_scheme, get_permission_scheme, update_permission_scheme,
      get_permission_scheme_grants, create_permission_grant,
      delete_permission_scheme_entity, get_permission_scheme_grant
    - Plans: get_plans, create_plan, get_plan, update_plan, archive_plan, duplicate_plan,
      trash_plan
    - Teams in plan: get_teams, add_atlassian_team, remove_atlassian_team,
      get_atlassian_team, update_atlassian_team, create_plan_only_team,
      delete_plan_only_team, get_plan_only_team, update_plan_only_team
    - Policies: list_policies, get_policy_state, set_project_policies, get_project_rules,
      validate_policy_application, add_policy_to_projects, remove_policy_from_projects
    - Issue priorities: get_priorities, create_priority, set_default_priority,
      move_priorities, search_priorities, delete_priority, get_priority, update_priority
    - Priority schemes: get_priority_schemes, create_priority_scheme,
      suggested_priorities_for_mappings, get_available_priorities_by_priority_scheme,
      delete_priority_scheme, update_priority_scheme, get_priorities_by_priority_scheme,
      get_projects_by_priority_scheme
    - Projects: get_all_projects, create_project, get_recent, search_projects,
      delete_project, get_project, update_project, archive_project,
      delete_project_asynchronously, restore, get_all_statuses, get_hierarchy,
      get_notification_scheme_for_project
    - Project templates: create_project_with_custom_template, edit_template, live_template,
      remove_template, save_template
    - Project types: get_all_project_types, get_all_accessible_project_types,
      get_project_type_by_key, get_accessible_project_type_by_key
    - Project avatars: update_project_avatar, delete_project_avatar, create_project_avatar,
      get_all_project_avatars
    - Project classification levels: get_project_classification_config,
      remove_default_project_classification, get_default_project_classification,
      update_default_project_classification
    - Project features: get_features_for_project, toggle_feature_for_project
    - Project properties: get_project_property_keys, delete_project_property,
      get_project_property, set_project_property
    - Project roles: get_project_roles, get_project_role, get_project_role_details,
      get_all_project_roles, create_project_role, delete_project_role,
      get_project_role_by_id, partial_update_project_role, fully_update_project_role
    - Project role actors: delete_actor, add_actor_users, set_actors,
      delete_project_role_actors_from_role, get_project_role_actors_for_role,
      add_project_role_actors_to_role
    - Project versions: get_project_versions_paginated, get_project_versions,
      create_version, delete_version, get_version, update_version, merge_versions,
      move_version, get_version_related_issues, get_related_work, create_related_work,
      update_related_work, delete_and_replace_version, get_version_unresolved_issues,
      delete_related_work
    - Project email: get_project_email, update_project_email
    - Project permission schemes: get_project_issue_security_scheme,
      get_assigned_permission_scheme, assign_permission_scheme,
      get_security_levels_for_project
    - Project categories: get_all_project_categories, create_project_category,
      remove_project_category, get_project_category_by_id, update_project_category
    - Project key and name validation: validate_project_key, get_valid_project_key,
      get_valid_project_name
    - Issue redaction: redact, get_redaction_status
    - Issue resolutions: get_resolutions, create_resolution, set_default_resolution,
      move_resolutions, search_resolutions, delete_resolution, get_resolution,
      update_resolution
    - Screen tabs: get_bulk_screen_tabs, get_all_screen_tabs, add_screen_tab,
      delete_screen_tab, rename_screen_tab, move_screen_tab
    - Screen tab fields: get_all_screen_tab_fields, add_screen_tab_field,
      remove_screen_tab_field, move_screen_tab_field
    - Screen schemes: get_screen_schemes, create_screen_scheme, delete_screen_scheme,
      update_screen_scheme
    - Server info: get_server_info
    - Issue navigator settings: get_issue_navigator_default_columns,
      set_issue_navigator_default_columns
    - Workflow statuses: get_statuses, get_status
    - Workflow status categories: get_status_categories, get_status_category
    - Status: delete_statuses_by_id, get_statuses_by_id, create_statuses, update_statuses,
      get_statuses_by_name, search, get_project_issue_type_usages_for_status,
      get_project_usages_for_status, get_workflow_usages_for_status
    - Tasks: get_task, cancel_task
    - UI modifications (apps): get_ui_modifications, create_ui_modification,
      delete_ui_modification, update_ui_modification
    - Users: remove_user, get_user, create_user, bulk_get_users, bulk_get_users_migration,
      reset_user_columns, get_user_default_columns, set_user_columns, get_user_email,
      get_user_email_bulk, get_user_groups, get_all_users_default, get_all_users
    - User search: find_bulk_assignable_users, find_assignable_users,
      find_users_with_all_permissions, find_users_for_picker, find_users,
      find_users_by_query, find_user_keys_by_query, find_users_with_browse_permission
    - User properties: get_user_property_keys, delete_user_property, get_user_property,
      set_user_property
    - Webhooks: delete_webhook_by_id, get_dynamic_webhooks_for_app,
      register_dynamic_webhooks, get_failed_webhooks, refresh_webhooks
    - Workflows: read_workflow_from_history, list_workflow_history, get_workflows_paginated,
      delete_inactive_workflow, get_workflow_project_issue_type_usages,
      get_project_usages_for_workflow, get_workflow_scheme_usages_for_workflow,
      read_workflows, workflow_capabilities, copy_workflow, create_workflows,
      validate_create_workflows, get_default_editor, read_workflow_previews,
      search_workflows, update_workflows, validate_update_workflows
    - Workflow transition rules: get_workflow_transition_rule_configurations,
      update_workflow_transition_rule_configurations,
      delete_workflow_transition_rule_configurations
    - Workflow schemes: get_all_workflow_schemes, create_workflow_scheme,
      switch_workflow_scheme_for_project, read_workflow_schemes, update_schemes,
      get_required_workflow_scheme_mappings, delete_workflow_scheme, get_workflow_scheme,
      update_workflow_scheme, delete_default_workflow, get_default_workflow,
      update_default_workflow, delete_workflow_scheme_issue_type,
      get_workflow_scheme_issue_type, set_workflow_scheme_issue_type,
      delete_workflow_mapping, get_workflow, update_workflow_mapping,
      get_project_usages_for_workflow_scheme
    - Workflow scheme project associations: get_workflow_scheme_project_associations,
      assign_scheme_to_project
    - Workflow scheme drafts: create_workflow_scheme_draft_from_parent,
      delete_workflow_scheme_draft, get_workflow_scheme_draft, update_workflow_scheme_draft,
      delete_draft_default_workflow, get_draft_default_workflow,
      update_draft_default_workflow, delete_workflow_scheme_draft_issue_type,
      get_workflow_scheme_draft_issue_type, set_workflow_scheme_draft_issue_type,
      publish_draft_workflow_scheme, delete_draft_workflow_mapping, get_draft_workflow,
      update_draft_workflow_mapping
    - App properties: addon_properties_resource_get_addon_properties_get,
      addon_properties_resource_delete_addon_property_delete,
      addon_properties_resource_get_addon_property_get,
      addon_properties_resource_put_addon_property_put, get_forge_app_property_keys,
      delete_forge_app_property, get_forge_app_property, put_forge_app_property
    - Dynamic modules: dynamic_modules_resource_remove_modules_delete,
      dynamic_modules_resource_get_modules_get,
      dynamic_modules_resource_register_modules_post
    - App migration: app_issue_field_value_update_resource_update_issue_fields_put,
      migration_resource_update_entity_properties_value_put,
      migration_resource_workflow_rule_search_post
    - Migration of Connect modules to Forge:
      connect_to_forge_migration_fetch_task_resource_fetch_migration_task_get,
      connect_to_forge_migration_task_submission_resource_submit_task_post
    - Service Registry: service_registry_resource_services_get
    - other: get_worklogs_by_issue_id_and_worklog_id
    """

    server: ClassVar[str] = "https://your-domain.atlassian.net"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "start_batch": {
            "method": "POST",
            "path": "/rest/api/3/agents/bulk/invoke/batch",
            "body": "application/json",
        },
        "start_uniform": {
            "method": "POST",
            "path": "/rest/api/3/agents/bulk/invoke/uniform",
            "body": "application/json",
        },
        "search_agent_sessions": {
            "method": "POST",
            "path": "/rest/api/3/agents/sessions/search",
            "body": "application/json",
        },
        "get_banner": {"method": "GET", "path": "/rest/api/3/announcementBanner"},
        "set_banner": {
            "method": "PUT",
            "path": "/rest/api/3/announcementBanner",
            "body": "application/json",
        },
        "get_custom_fields_configurations": {
            "method": "POST",
            "path": "/rest/api/3/app/field/context/configuration/list",
            "params": {
                "id": "query id",
                "field_context_id": "query fieldContextId",
                "issue_id": "query issueId",
                "project_key_or_id": "query projectKeyOrId",
                "issue_type_id": "query issueTypeId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
            "body": "application/json",
        },
        "update_multiple_custom_field_values": {
            "method": "POST",
            "path": "/rest/api/3/app/field/value",
            "params": {
                "generate_changelog": "query generateChangelog",
                "generate_app_events": "query generateAppEvents",
            },
            "body": "application/json",
        },
        "get_custom_field_configuration": {
            "method": "GET",
            "path": "/rest/api/3/app/field/{fieldIdOrKey}/context/configuration",
            "params": {
                "field_id_or_key": "path fieldIdOrKey",
                "id": "query id",
                "field_context_id": "query fieldContextId",
                "issue_id": "query issueId",
                "project_key_or_id": "query projectKeyOrId",
                "issue_type_id": "query issueTypeId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "update_custom_field_configuration": {
            "method": "PUT",
            "path": "/rest/api/3/app/field/{fieldIdOrKey}/context/configuration",
            "params": {"field_id_or_key": "path fieldIdOrKey"},
            "body": "application/json",
        },
        "update_custom_field_value": {
            "method": "PUT",
            "path": "/rest/api/3/app/field/{fieldIdOrKey}/value",
            "params": {
                "field_id_or_key": "path fieldIdOrKey",
                "generate_changelog": "query generateChangelog",
                "generate_app_events": "query generateAppEvents",
            },
            "body": "application/json",
        },
        "get_application_property": {
            "method": "GET",
            "path": "/rest/api/3/application-properties",
            "params": {
                "key": "query key",
                "permission_level": "query permissionLevel",
                "key_filter": "query keyFilter",
            },
        },
        "get_advanced_settings": {
            "method": "GET",
            "path": "/rest/api/3/application-properties/advanced-settings",
        },
        "set_application_property": {
            "method": "PUT",
            "path": "/rest/api/3/application-properties/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_all_application_roles": {"method": "GET", "path": "/rest/api/3/applicationrole"},
        "get_application_role": {
            "method": "GET",
            "path": "/rest/api/3/applicationrole/{key}",
            "params": {"key": "path key"},
        },
        "get_attachment_content": {
            "method": "GET",
            "path": "/rest/api/3/attachment/content/{id}",
            "params": {"id": "path id", "redirect": "query redirect"},
        },
        "get_attachment_meta": {"method": "GET", "path": "/rest/api/3/attachment/meta"},
        "get_attachment_thumbnail": {
            "method": "GET",
            "path": "/rest/api/3/attachment/thumbnail/{id}",
            "params": {
                "id": "path id",
                "redirect": "query redirect",
                "fallback_to_default": "query fallbackToDefault",
                "width": "query width",
                "height": "query height",
            },
        },
        "remove_attachment": {
            "method": "DELETE",
            "path": "/rest/api/3/attachment/{id}",
            "params": {"id": "path id"},
        },
        "get_attachment": {
            "method": "GET",
            "path": "/rest/api/3/attachment/{id}",
            "params": {"id": "path id"},
        },
        "expand_attachment_for_humans": {
            "method": "GET",
            "path": "/rest/api/3/attachment/{id}/expand/human",
            "params": {"id": "path id"},
        },
        "expand_attachment_for_machines": {
            "method": "GET",
            "path": "/rest/api/3/attachment/{id}/expand/raw",
            "params": {"id": "path id"},
        },
        "get_audit_records": {
            "method": "GET",
            "path": "/rest/api/3/auditing/record",
            "params": {
                "offset": "query offset",
                "limit": "query limit",
                "filter": "query filter",
                "from_": "query from",
                "to": "query to",
            },
        },
        "get_all_system_avatars": {
            "method": "GET",
            "path": "/rest/api/3/avatar/{type}/system",
            "params": {"type": "path type"},
        },
        "submit_bulk_delete": {
            "method": "POST",
            "path": "/rest/api/3/bulk/issues/delete",
            "body": "application/json",
        },
        "get_bulk_editable_fields": {
            "method": "GET",
            "path": "/rest/api/3/bulk/issues/fields",
            "params": {
                "issue_ids_or_keys": "query issueIdsOrKeys",
                "search_text": "query searchText",
                "ending_before": "query endingBefore",
                "starting_after": "query startingAfter",
            },
        },
        "submit_bulk_edit": {
            "method": "POST",
            "path": "/rest/api/3/bulk/issues/fields",
            "body": "application/json",
        },
        "submit_bulk_move": {
            "method": "POST",
            "path": "/rest/api/3/bulk/issues/move",
            "body": "application/json",
        },
        "get_available_transitions": {
            "method": "GET",
            "path": "/rest/api/3/bulk/issues/transition",
            "params": {
                "issue_ids_or_keys": "query issueIdsOrKeys",
                "ending_before": "query endingBefore",
                "starting_after": "query startingAfter",
            },
        },
        "submit_bulk_transition": {
            "method": "POST",
            "path": "/rest/api/3/bulk/issues/transition",
            "body": "application/json",
        },
        "submit_bulk_unwatch": {
            "method": "POST",
            "path": "/rest/api/3/bulk/issues/unwatch",
            "body": "application/json",
        },
        "submit_bulk_watch": {
            "method": "POST",
            "path": "/rest/api/3/bulk/issues/watch",
            "body": "application/json",
        },
        "get_bulk_operation_progress": {
            "method": "GET",
            "path": "/rest/api/3/bulk/queue/{taskId}",
            "params": {"task_id": "path taskId"},
        },
        "get_bulk_changelogs": {
            "method": "POST",
            "path": "/rest/api/3/changelog/bulkfetch",
            "body": "application/json",
        },
        "get_all_user_data_classification_levels": {
            "method": "GET",
            "path": "/rest/api/3/classification-levels",
            "params": {"status": "query status", "order_by": "query orderBy"},
        },
        "get_comments_by_ids": {
            "method": "POST",
            "path": "/rest/api/3/comment/list",
            "params": {"expand": "query expand"},
            "body": "application/json",
        },
        "get_comment_property_keys": {
            "method": "GET",
            "path": "/rest/api/3/comment/{commentId}/properties",
            "params": {"comment_id": "path commentId"},
        },
        "delete_comment_property": {
            "method": "DELETE",
            "path": "/rest/api/3/comment/{commentId}/properties/{propertyKey}",
            "params": {"comment_id": "path commentId", "property_key": "path propertyKey"},
        },
        "get_comment_property": {
            "method": "GET",
            "path": "/rest/api/3/comment/{commentId}/properties/{propertyKey}",
            "params": {"comment_id": "path commentId", "property_key": "path propertyKey"},
        },
        "set_comment_property": {
            "method": "PUT",
            "path": "/rest/api/3/comment/{commentId}/properties/{propertyKey}",
            "params": {"comment_id": "path commentId", "property_key": "path propertyKey"},
            "body": "application/json",
        },
        "find_components_for_projects": {
            "method": "GET",
            "path": "/rest/api/3/component",
            "params": {
                "project_ids_or_keys": "query projectIdsOrKeys",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "order_by": "query orderBy",
                "query": "query query",
            },
        },
        "create_component": {
            "method": "POST",
            "path": "/rest/api/3/component",
            "body": "application/json",
        },
        "delete_component": {
            "method": "DELETE",
            "path": "/rest/api/3/component/{id}",
            "params": {"id": "path id", "move_issues_to": "query moveIssuesTo"},
        },
        "get_component": {
            "method": "GET",
            "path": "/rest/api/3/component/{id}",
            "params": {"id": "path id"},
        },
        "update_component": {
            "method": "PUT",
            "path": "/rest/api/3/component/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_component_related_issues": {
            "method": "GET",
            "path": "/rest/api/3/component/{id}/relatedIssueCounts",
            "params": {"id": "path id"},
        },
        "get_field_association_schemes": {
            "method": "GET",
            "path": "/rest/api/3/config/fieldschemes",
            "params": {
                "project_id": "query projectId",
                "query": "query query",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "create_field_association_scheme": {
            "method": "POST",
            "path": "/rest/api/3/config/fieldschemes",
            "body": "application/json",
        },
        "remove_fields_associated_with_schemes": {
            "method": "DELETE",
            "path": "/rest/api/3/config/fieldschemes/fields",
            "body": "application/json",
        },
        "update_fields_associated_with_schemes": {
            "method": "PUT",
            "path": "/rest/api/3/config/fieldschemes/fields",
            "body": "application/json",
        },
        "remove_field_association_scheme_item_parameters": {
            "method": "DELETE",
            "path": "/rest/api/3/config/fieldschemes/fields/parameters",
            "body": "application/json",
        },
        "update_field_association_scheme_item_parameters": {
            "method": "PUT",
            "path": "/rest/api/3/config/fieldschemes/fields/parameters",
            "body": "application/json",
        },
        "get_projects_with_field_schemes": {
            "method": "GET",
            "path": "/rest/api/3/config/fieldschemes/projects",
            "params": {
                "project_id": "query projectId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "associate_projects_to_field_association_schemes": {
            "method": "PUT",
            "path": "/rest/api/3/config/fieldschemes/projects",
            "body": "application/json",
        },
        "delete_field_association_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/config/fieldschemes/{id}",
            "params": {"id": "path id"},
        },
        "get_field_association_scheme_by_id": {
            "method": "GET",
            "path": "/rest/api/3/config/fieldschemes/{id}",
            "params": {"id": "path id"},
        },
        "update_field_association_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/config/fieldschemes/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "clone_field_association_scheme": {
            "method": "POST",
            "path": "/rest/api/3/config/fieldschemes/{id}/clone",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "search_field_association_scheme_fields": {
            "method": "GET",
            "path": "/rest/api/3/config/fieldschemes/{id}/fields",
            "params": {
                "id": "path id",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "field_id": "query fieldId",
            },
        },
        "get_field_association_scheme_item_parameters": {
            "method": "GET",
            "path": "/rest/api/3/config/fieldschemes/{id}/fields/{fieldId}/parameters",
            "params": {"id": "path id", "field_id": "path fieldId"},
        },
        "search_field_association_scheme_projects": {
            "method": "GET",
            "path": "/rest/api/3/config/fieldschemes/{id}/projects",
            "params": {
                "id": "path id",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "project_id": "query projectId",
                "query": "query query",
            },
        },
        "get_configuration": {"method": "GET", "path": "/rest/api/3/configuration"},
        "get_selected_time_tracking_implementation": {
            "method": "GET",
            "path": "/rest/api/3/configuration/timetracking",
        },
        "select_time_tracking_implementation": {
            "method": "PUT",
            "path": "/rest/api/3/configuration/timetracking",
            "body": "application/json",
        },
        "get_available_time_tracking_implementations": {
            "method": "GET",
            "path": "/rest/api/3/configuration/timetracking/list",
        },
        "get_shared_time_tracking_configuration": {
            "method": "GET",
            "path": "/rest/api/3/configuration/timetracking/options",
        },
        "set_shared_time_tracking_configuration": {
            "method": "PUT",
            "path": "/rest/api/3/configuration/timetracking/options",
            "body": "application/json",
        },
        "get_custom_field_option": {
            "method": "GET",
            "path": "/rest/api/3/customFieldOption/{id}",
            "params": {"id": "path id"},
        },
        "get_all_dashboards": {
            "method": "GET",
            "path": "/rest/api/3/dashboard",
            "params": {
                "filter": "query filter",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "create_dashboard": {
            "method": "POST",
            "path": "/rest/api/3/dashboard",
            "params": {"extend_admin_permissions": "query extendAdminPermissions"},
            "body": "application/json",
        },
        "bulk_edit_dashboards": {
            "method": "PUT",
            "path": "/rest/api/3/dashboard/bulk/edit",
            "body": "application/json",
        },
        "get_all_available_dashboard_gadgets": {
            "method": "GET",
            "path": "/rest/api/3/dashboard/gadgets",
        },
        "get_dashboards_paginated": {
            "method": "GET",
            "path": "/rest/api/3/dashboard/search",
            "params": {
                "dashboard_name": "query dashboardName",
                "account_id": "query accountId",
                "owner": "query owner",
                "groupname": "query groupname",
                "group_id": "query groupId",
                "project_id": "query projectId",
                "order_by": "query orderBy",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "status": "query status",
                "expand": "query expand",
            },
        },
        "get_all_gadgets": {
            "method": "GET",
            "path": "/rest/api/3/dashboard/{dashboardId}/gadget",
            "params": {
                "dashboard_id": "path dashboardId",
                "module_key": "query moduleKey",
                "uri": "query uri",
                "gadget_id": "query gadgetId",
            },
        },
        "add_gadget": {
            "method": "POST",
            "path": "/rest/api/3/dashboard/{dashboardId}/gadget",
            "params": {"dashboard_id": "path dashboardId"},
            "body": "application/json",
        },
        "remove_gadget": {
            "method": "DELETE",
            "path": "/rest/api/3/dashboard/{dashboardId}/gadget/{gadgetId}",
            "params": {"dashboard_id": "path dashboardId", "gadget_id": "path gadgetId"},
        },
        "update_gadget": {
            "method": "PUT",
            "path": "/rest/api/3/dashboard/{dashboardId}/gadget/{gadgetId}",
            "params": {"dashboard_id": "path dashboardId", "gadget_id": "path gadgetId"},
            "body": "application/json",
        },
        "get_dashboard_item_property_keys": {
            "method": "GET",
            "path": "/rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties",
            "params": {"dashboard_id": "path dashboardId", "item_id": "path itemId"},
        },
        "delete_dashboard_item_property": {
            "method": "DELETE",
            "path": "/rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties/{propertyKey}",
            "params": {
                "dashboard_id": "path dashboardId",
                "item_id": "path itemId",
                "property_key": "path propertyKey",
            },
        },
        "get_dashboard_item_property": {
            "method": "GET",
            "path": "/rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties/{propertyKey}",
            "params": {
                "dashboard_id": "path dashboardId",
                "item_id": "path itemId",
                "property_key": "path propertyKey",
            },
        },
        "set_dashboard_item_property": {
            "method": "PUT",
            "path": "/rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties/{propertyKey}",
            "params": {
                "dashboard_id": "path dashboardId",
                "item_id": "path itemId",
                "property_key": "path propertyKey",
            },
            "body": "application/json",
        },
        "delete_dashboard": {
            "method": "DELETE",
            "path": "/rest/api/3/dashboard/{id}",
            "params": {"id": "path id"},
        },
        "get_dashboard": {
            "method": "GET",
            "path": "/rest/api/3/dashboard/{id}",
            "params": {"id": "path id"},
        },
        "update_dashboard": {
            "method": "PUT",
            "path": "/rest/api/3/dashboard/{id}",
            "params": {"id": "path id", "extend_admin_permissions": "query extendAdminPermissions"},
            "body": "application/json",
        },
        "copy_dashboard": {
            "method": "POST",
            "path": "/rest/api/3/dashboard/{id}/copy",
            "params": {"id": "path id", "extend_admin_permissions": "query extendAdminPermissions"},
            "body": "application/json",
        },
        "get_policy": {"method": "GET", "path": "/rest/api/3/data-policy"},
        "get_policies": {
            "method": "GET",
            "path": "/rest/api/3/data-policy/project",
            "params": {"ids": "query ids"},
        },
        "get_events": {"method": "GET", "path": "/rest/api/3/events"},
        "analyse_expression": {
            "method": "POST",
            "path": "/rest/api/3/expression/analyse",
            "params": {"check": "query check"},
            "body": "application/json",
        },
        "evaluate_jira_expression": {
            "method": "POST",
            "path": "/rest/api/3/expression/eval",
            "params": {"expand": "query expand"},
            "body": "application/json",
        },
        "evaluate_jsis_jira_expression": {
            "method": "POST",
            "path": "/rest/api/3/expression/evaluate",
            "params": {"expand": "query expand"},
            "body": "application/json",
        },
        "get_fields": {"method": "GET", "path": "/rest/api/3/field"},
        "create_custom_field": {
            "method": "POST",
            "path": "/rest/api/3/field",
            "body": "application/json",
        },
        "remove_associations": {
            "method": "DELETE",
            "path": "/rest/api/3/field/association",
            "body": "application/json",
        },
        "create_associations": {
            "method": "PUT",
            "path": "/rest/api/3/field/association",
            "body": "application/json",
        },
        "get_fields_paginated": {
            "method": "GET",
            "path": "/rest/api/3/field/search",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "type": "query type",
                "id": "query id",
                "query": "query query",
                "order_by": "query orderBy",
                "expand": "query expand",
                "project_ids": "query projectIds",
            },
        },
        "get_trashed_fields_paginated": {
            "method": "GET",
            "path": "/rest/api/3/field/search/trashed",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "query": "query query",
                "expand": "query expand",
                "order_by": "query orderBy",
            },
        },
        "update_custom_field": {
            "method": "PUT",
            "path": "/rest/api/3/field/{fieldId}",
            "params": {"field_id": "path fieldId"},
            "body": "application/json",
        },
        "get_field_project_associations": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldId}/association/project",
            "params": {
                "field_id": "path fieldId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "get_contexts_for_field": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldId}/context",
            "params": {
                "field_id": "path fieldId",
                "is_any_issue_type": "query isAnyIssueType",
                "is_global_context": "query isGlobalContext",
                "context_id": "query contextId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "create_custom_field_context": {
            "method": "POST",
            "path": "/rest/api/3/field/{fieldId}/context",
            "params": {"field_id": "path fieldId"},
            "body": "application/json",
        },
        "get_default_values": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldId}/context/defaultValue",
            "params": {
                "field_id": "path fieldId",
                "context_id": "query contextId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "set_default_values": {
            "method": "PUT",
            "path": "/rest/api/3/field/{fieldId}/context/defaultValue",
            "params": {"field_id": "path fieldId"},
            "body": "application/json",
        },
        "get_context_default_values": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldId}/context/defaultValues",
            "params": {
                "field_id": "path fieldId",
                "context_id": "query contextId",
                "issue_type_id": "query issueTypeId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "set_context_default_values": {
            "method": "PUT",
            "path": "/rest/api/3/field/{fieldId}/context/defaultValues",
            "params": {"field_id": "path fieldId"},
            "body": "application/json",
        },
        "get_issue_type_mappings_for_contexts": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldId}/context/issuetypemapping",
            "params": {
                "field_id": "path fieldId",
                "context_id": "query contextId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "get_custom_field_contexts_for_projects_and_issue_types": {
            "method": "POST",
            "path": "/rest/api/3/field/{fieldId}/context/mapping",
            "params": {
                "field_id": "path fieldId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
            "body": "application/json",
        },
        "get_project_context_mapping": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldId}/context/projectmapping",
            "params": {
                "field_id": "path fieldId",
                "context_id": "query contextId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "delete_custom_field_context": {
            "method": "DELETE",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}",
            "params": {"field_id": "path fieldId", "context_id": "path contextId"},
        },
        "update_custom_field_context": {
            "method": "PUT",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}",
            "params": {"field_id": "path fieldId", "context_id": "path contextId"},
            "body": "application/json",
        },
        "add_issue_types_to_context": {
            "method": "PUT",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}/issuetype",
            "params": {"field_id": "path fieldId", "context_id": "path contextId"},
            "body": "application/json",
        },
        "remove_issue_types_from_context": {
            "method": "POST",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}/issuetype/remove",
            "params": {"field_id": "path fieldId", "context_id": "path contextId"},
            "body": "application/json",
        },
        "get_options_for_context": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}/option",
            "params": {
                "field_id": "path fieldId",
                "context_id": "path contextId",
                "option_id": "query optionId",
                "query": "query query",
                "only_options": "query onlyOptions",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "create_custom_field_option": {
            "method": "POST",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}/option",
            "params": {"field_id": "path fieldId", "context_id": "path contextId"},
            "body": "application/json",
        },
        "update_custom_field_option": {
            "method": "PUT",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}/option",
            "params": {"field_id": "path fieldId", "context_id": "path contextId"},
            "body": "application/json",
        },
        "reorder_custom_field_options": {
            "method": "PUT",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}/option/move",
            "params": {"field_id": "path fieldId", "context_id": "path contextId"},
            "body": "application/json",
        },
        "delete_custom_field_option": {
            "method": "DELETE",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}/option/{optionId}",
            "params": {
                "field_id": "path fieldId",
                "context_id": "path contextId",
                "option_id": "path optionId",
            },
        },
        "replace_custom_field_option": {
            "method": "DELETE",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}/option/{optionId}/issue",
            "params": {
                "field_id": "path fieldId",
                "context_id": "path contextId",
                "option_id": "path optionId",
                "replace_with": "query replaceWith",
                "jql": "query jql",
            },
        },
        "assign_projects_to_custom_field_context": {
            "method": "PUT",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}/project",
            "params": {"field_id": "path fieldId", "context_id": "path contextId"},
            "body": "application/json",
        },
        "remove_custom_field_context_from_projects": {
            "method": "POST",
            "path": "/rest/api/3/field/{fieldId}/context/{contextId}/project/remove",
            "params": {"field_id": "path fieldId", "context_id": "path contextId"},
            "body": "application/json",
        },
        "get_contexts_for_field_deprecated": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldId}/contexts",
            "params": {
                "field_id": "path fieldId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "get_screens_for_field": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldId}/screens",
            "params": {
                "field_id": "path fieldId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "expand": "query expand",
            },
        },
        "get_all_issue_field_options": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldKey}/option",
            "params": {
                "field_key": "path fieldKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "create_issue_field_option": {
            "method": "POST",
            "path": "/rest/api/3/field/{fieldKey}/option",
            "params": {"field_key": "path fieldKey"},
            "body": "application/json",
        },
        "get_selectable_issue_field_options": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldKey}/option/suggestions/edit",
            "params": {
                "field_key": "path fieldKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "project_id": "query projectId",
            },
        },
        "get_visible_issue_field_options": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldKey}/option/suggestions/search",
            "params": {
                "field_key": "path fieldKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "project_id": "query projectId",
            },
        },
        "delete_issue_field_option": {
            "method": "DELETE",
            "path": "/rest/api/3/field/{fieldKey}/option/{optionId}",
            "params": {"field_key": "path fieldKey", "option_id": "path optionId"},
        },
        "get_issue_field_option": {
            "method": "GET",
            "path": "/rest/api/3/field/{fieldKey}/option/{optionId}",
            "params": {"field_key": "path fieldKey", "option_id": "path optionId"},
        },
        "update_issue_field_option": {
            "method": "PUT",
            "path": "/rest/api/3/field/{fieldKey}/option/{optionId}",
            "params": {"field_key": "path fieldKey", "option_id": "path optionId"},
            "body": "application/json",
        },
        "replace_issue_field_option": {
            "method": "DELETE",
            "path": "/rest/api/3/field/{fieldKey}/option/{optionId}/issue",
            "params": {
                "field_key": "path fieldKey",
                "option_id": "path optionId",
                "replace_with": "query replaceWith",
                "jql": "query jql",
                "override_screen_security": "query overrideScreenSecurity",
                "override_editable_flag": "query overrideEditableFlag",
            },
        },
        "delete_custom_field": {
            "method": "DELETE",
            "path": "/rest/api/3/field/{id}",
            "params": {"id": "path id"},
        },
        "restore_custom_field": {
            "method": "POST",
            "path": "/rest/api/3/field/{id}/restore",
            "params": {"id": "path id"},
        },
        "trash_custom_field": {
            "method": "POST",
            "path": "/rest/api/3/field/{id}/trash",
            "params": {"id": "path id"},
        },
        "get_all_field_configurations": {
            "method": "GET",
            "path": "/rest/api/3/fieldconfiguration",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "is_default": "query isDefault",
                "query": "query query",
            },
        },
        "create_field_configuration": {
            "method": "POST",
            "path": "/rest/api/3/fieldconfiguration",
            "body": "application/json",
        },
        "delete_field_configuration": {
            "method": "DELETE",
            "path": "/rest/api/3/fieldconfiguration/{id}",
            "params": {"id": "path id"},
        },
        "update_field_configuration": {
            "method": "PUT",
            "path": "/rest/api/3/fieldconfiguration/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_field_configuration_items": {
            "method": "GET",
            "path": "/rest/api/3/fieldconfiguration/{id}/fields",
            "params": {
                "id": "path id",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "update_field_configuration_items": {
            "method": "PUT",
            "path": "/rest/api/3/fieldconfiguration/{id}/fields",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_all_field_configuration_schemes": {
            "method": "GET",
            "path": "/rest/api/3/fieldconfigurationscheme",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
            },
        },
        "create_field_configuration_scheme": {
            "method": "POST",
            "path": "/rest/api/3/fieldconfigurationscheme",
            "body": "application/json",
        },
        "get_field_configuration_scheme_mappings": {
            "method": "GET",
            "path": "/rest/api/3/fieldconfigurationscheme/mapping",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "field_configuration_scheme_id": "query fieldConfigurationSchemeId",
            },
        },
        "get_field_configuration_scheme_project_mapping": {
            "method": "GET",
            "path": "/rest/api/3/fieldconfigurationscheme/project",
            "params": {
                "project_id": "query projectId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "assign_field_configuration_scheme_to_project": {
            "method": "PUT",
            "path": "/rest/api/3/fieldconfigurationscheme/project",
            "body": "application/json",
        },
        "delete_field_configuration_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/fieldconfigurationscheme/{id}",
            "params": {"id": "path id"},
        },
        "update_field_configuration_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/fieldconfigurationscheme/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "set_field_configuration_scheme_mapping": {
            "method": "PUT",
            "path": "/rest/api/3/fieldconfigurationscheme/{id}/mapping",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "remove_issue_types_from_global_field_configuration_scheme": {
            "method": "POST",
            "path": "/rest/api/3/fieldconfigurationscheme/{id}/mapping/delete",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "create_filter": {
            "method": "POST",
            "path": "/rest/api/3/filter",
            "params": {
                "expand": "query expand",
                "override_share_permissions": "query overrideSharePermissions",
            },
            "body": "application/json",
        },
        "get_default_share_scope": {
            "method": "GET",
            "path": "/rest/api/3/filter/defaultShareScope",
        },
        "set_default_share_scope": {
            "method": "PUT",
            "path": "/rest/api/3/filter/defaultShareScope",
            "body": "application/json",
        },
        "get_favourite_filters": {
            "method": "GET",
            "path": "/rest/api/3/filter/favourite",
            "params": {"expand": "query expand"},
        },
        "get_my_filters": {
            "method": "GET",
            "path": "/rest/api/3/filter/my",
            "params": {"expand": "query expand", "include_favourites": "query includeFavourites"},
        },
        "get_filters_paginated": {
            "method": "GET",
            "path": "/rest/api/3/filter/search",
            "params": {
                "filter_name": "query filterName",
                "account_id": "query accountId",
                "owner": "query owner",
                "groupname": "query groupname",
                "group_id": "query groupId",
                "project_id": "query projectId",
                "id": "query id",
                "order_by": "query orderBy",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "expand": "query expand",
                "override_share_permissions": "query overrideSharePermissions",
                "is_substring_match": "query isSubstringMatch",
            },
        },
        "delete_filter": {
            "method": "DELETE",
            "path": "/rest/api/3/filter/{id}",
            "params": {"id": "path id"},
        },
        "get_filter": {
            "method": "GET",
            "path": "/rest/api/3/filter/{id}",
            "params": {
                "id": "path id",
                "expand": "query expand",
                "override_share_permissions": "query overrideSharePermissions",
            },
        },
        "update_filter": {
            "method": "PUT",
            "path": "/rest/api/3/filter/{id}",
            "params": {
                "id": "path id",
                "expand": "query expand",
                "override_share_permissions": "query overrideSharePermissions",
            },
            "body": "application/json",
        },
        "reset_columns": {
            "method": "DELETE",
            "path": "/rest/api/3/filter/{id}/columns",
            "params": {"id": "path id"},
        },
        "get_columns": {
            "method": "GET",
            "path": "/rest/api/3/filter/{id}/columns",
            "params": {"id": "path id"},
        },
        "set_columns": {
            "method": "PUT",
            "path": "/rest/api/3/filter/{id}/columns",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_favourite_for_filter": {
            "method": "DELETE",
            "path": "/rest/api/3/filter/{id}/favourite",
            "params": {"id": "path id", "expand": "query expand"},
        },
        "set_favourite_for_filter": {
            "method": "PUT",
            "path": "/rest/api/3/filter/{id}/favourite",
            "params": {"id": "path id", "expand": "query expand"},
        },
        "change_filter_owner": {
            "method": "PUT",
            "path": "/rest/api/3/filter/{id}/owner",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_share_permissions": {
            "method": "GET",
            "path": "/rest/api/3/filter/{id}/permission",
            "params": {"id": "path id"},
        },
        "add_share_permission": {
            "method": "POST",
            "path": "/rest/api/3/filter/{id}/permission",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_share_permission": {
            "method": "DELETE",
            "path": "/rest/api/3/filter/{id}/permission/{permissionId}",
            "params": {"id": "path id", "permission_id": "path permissionId"},
        },
        "get_share_permission": {
            "method": "GET",
            "path": "/rest/api/3/filter/{id}/permission/{permissionId}",
            "params": {"id": "path id", "permission_id": "path permissionId"},
        },
        "bulk_pin_unpin_projects_async": {
            "method": "POST",
            "path": "/rest/api/3/forge/panel/action/bulk/async",
            "body": "application/json",
        },
        "get_bulk_pin_status": {
            "method": "POST",
            "path": "/rest/api/3/forge/panel/action/bulk/status",
            "body": "application/json",
        },
        "remove_group": {
            "method": "DELETE",
            "path": "/rest/api/3/group",
            "params": {
                "groupname": "query groupname",
                "group_id": "query groupId",
                "swap_group": "query swapGroup",
                "swap_group_id": "query swapGroupId",
            },
        },
        "get_group": {
            "method": "GET",
            "path": "/rest/api/3/group",
            "params": {
                "groupname": "query groupname",
                "group_id": "query groupId",
                "expand": "query expand",
            },
        },
        "create_group": {"method": "POST", "path": "/rest/api/3/group", "body": "application/json"},
        "bulk_get_groups": {
            "method": "GET",
            "path": "/rest/api/3/group/bulk",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "group_id": "query groupId",
                "group_name": "query groupName",
                "access_type": "query accessType",
                "application_key": "query applicationKey",
            },
        },
        "get_users_from_group": {
            "method": "GET",
            "path": "/rest/api/3/group/member",
            "params": {
                "groupname": "query groupname",
                "group_id": "query groupId",
                "include_inactive_users": "query includeInactiveUsers",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "remove_user_from_group": {
            "method": "DELETE",
            "path": "/rest/api/3/group/user",
            "params": {
                "account_id": "query accountId",
                "groupname": "query groupname",
                "group_id": "query groupId",
                "username": "query username",
            },
        },
        "add_user_to_group": {
            "method": "POST",
            "path": "/rest/api/3/group/user",
            "params": {"groupname": "query groupname", "group_id": "query groupId"},
            "body": "application/json",
        },
        "find_groups": {
            "method": "GET",
            "path": "/rest/api/3/groups/picker",
            "params": {
                "account_id": "query accountId",
                "query": "query query",
                "exclude": "query exclude",
                "exclude_id": "query excludeId",
                "max_results": "query maxResults",
                "case_insensitive": "query caseInsensitive",
                "user_name": "query userName",
            },
        },
        "find_users_and_groups": {
            "method": "GET",
            "path": "/rest/api/3/groupuserpicker",
            "params": {
                "query": "query query",
                "max_results": "query maxResults",
                "show_avatar": "query showAvatar",
                "field_id": "query fieldId",
                "project_id": "query projectId",
                "issue_type_id": "query issueTypeId",
                "avatar_size": "query avatarSize",
                "case_insensitive": "query caseInsensitive",
                "exclude_connect_addons": "query excludeConnectAddons",
                "include_ai_agents": "query includeAiAgents",
            },
        },
        "get_license": {"method": "GET", "path": "/rest/api/3/instance/license"},
        "get_audit_entries": {
            "method": "GET",
            "path": "/rest/api/3/invalid-jqls-access-log",
            "params": {
                "user_account_id": "query userAccountId",
                "next_page_token": "query nextPageToken",
                "max_results": "query maxResults",
            },
        },
        "create_issue": {
            "method": "POST",
            "path": "/rest/api/3/issue",
            "params": {
                "update_history": "query updateHistory",
                "prefer_field_associated_errors": "query preferFieldAssociatedErrors",
            },
            "body": "application/json",
        },
        "archive_issues_async": {
            "method": "POST",
            "path": "/rest/api/3/issue/archive",
            "body": "application/json",
        },
        "archive_issues": {
            "method": "PUT",
            "path": "/rest/api/3/issue/archive",
            "body": "application/json",
        },
        "create_issues": {
            "method": "POST",
            "path": "/rest/api/3/issue/bulk",
            "body": "application/json",
        },
        "bulk_fetch_issues": {
            "method": "POST",
            "path": "/rest/api/3/issue/bulkfetch",
            "body": "application/json",
        },
        "get_create_issue_meta": {
            "method": "GET",
            "path": "/rest/api/3/issue/createmeta",
            "params": {
                "project_ids": "query projectIds",
                "project_keys": "query projectKeys",
                "issuetype_ids": "query issuetypeIds",
                "issuetype_names": "query issuetypeNames",
                "expand": "query expand",
            },
        },
        "get_create_issue_meta_issue_types": {
            "method": "GET",
            "path": "/rest/api/3/issue/createmeta/{projectIdOrKey}/issuetypes",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "get_create_issue_meta_issue_type_id": {
            "method": "GET",
            "path": "/rest/api/3/issue/createmeta/{projectIdOrKey}/issuetypes/{issueTypeId}",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "issue_type_id": "path issueTypeId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "get_issue_adf_limit_report": {
            "method": "GET",
            "path": "/rest/api/3/issue/limit/adf/report",
            "params": {
                "is_returning_keys": "query isReturningKeys",
                "field_type": "query fieldType",
            },
        },
        "get_issue_limit_report": {
            "method": "GET",
            "path": "/rest/api/3/issue/limit/report",
            "params": {"is_returning_keys": "query isReturningKeys"},
        },
        "get_issue_picker_resource": {
            "method": "GET",
            "path": "/rest/api/3/issue/picker",
            "params": {
                "query": "query query",
                "current_jql": "query currentJQL",
                "current_issue_key": "query currentIssueKey",
                "current_project_id": "query currentProjectId",
                "show_sub_tasks": "query showSubTasks",
                "show_sub_task_parent": "query showSubTaskParent",
            },
        },
        "bulk_set_issues_properties_list": {
            "method": "POST",
            "path": "/rest/api/3/issue/properties",
            "body": "application/json",
        },
        "bulk_set_issue_properties_by_issue": {
            "method": "POST",
            "path": "/rest/api/3/issue/properties/multi",
            "body": "application/json",
        },
        "bulk_delete_issue_property": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/properties/{propertyKey}",
            "params": {"property_key": "path propertyKey"},
            "body": "application/json",
        },
        "bulk_set_issue_property": {
            "method": "PUT",
            "path": "/rest/api/3/issue/properties/{propertyKey}",
            "params": {"property_key": "path propertyKey"},
            "body": "application/json",
        },
        "unarchive_issues": {
            "method": "PUT",
            "path": "/rest/api/3/issue/unarchive",
            "body": "application/json",
        },
        "get_is_watching_issue_bulk": {
            "method": "POST",
            "path": "/rest/api/3/issue/watching",
            "body": "application/json",
        },
        "delete_issue": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/{issueIdOrKey}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "delete_subtasks": "query deleteSubtasks",
            },
        },
        "get_issue": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "fields": "query fields",
                "fields_by_keys": "query fieldsByKeys",
                "expand": "query expand",
                "properties": "query properties",
                "update_history": "query updateHistory",
                "fail_fast": "query failFast",
            },
        },
        "edit_issue": {
            "method": "PUT",
            "path": "/rest/api/3/issue/{issueIdOrKey}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "notify_users": "query notifyUsers",
                "override_screen_security": "query overrideScreenSecurity",
                "override_editable_flag": "query overrideEditableFlag",
                "return_issue": "query returnIssue",
                "expand": "query expand",
            },
            "body": "application/json",
            "unsafe": True,
        },
        "get_repositories": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/agents/sessions/{conversationId}/repositories",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "conversation_id": "path conversationId",
                "repository_search": "query repositorySearch",
                "selected_repository_id": "query selectedRepositoryId",
            },
        },
        "assign_issue": {
            "method": "PUT",
            "path": "/rest/api/3/issue/{issueIdOrKey}/assignee",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
            "body": "application/json",
        },
        "add_attachment": {
            "method": "POST",
            "path": "/rest/api/3/issue/{issueIdOrKey}/attachments",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
            "body": "multipart/form-data",
        },
        "get_change_logs": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/changelog",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "get_change_logs_by_ids": {
            "method": "POST",
            "path": "/rest/api/3/issue/{issueIdOrKey}/changelog/list",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
            "body": "application/json",
        },
        "get_comments": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/comment",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "order_by": "query orderBy",
                "expand": "query expand",
            },
        },
        "add_comment": {
            "method": "POST",
            "path": "/rest/api/3/issue/{issueIdOrKey}/comment",
            "params": {"issue_id_or_key": "path issueIdOrKey", "expand": "query expand"},
            "body": "application/json",
        },
        "delete_comment": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/{issueIdOrKey}/comment/{id}",
            "params": {"issue_id_or_key": "path issueIdOrKey", "id": "path id"},
        },
        "get_comment": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/comment/{id}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "id": "path id",
                "expand": "query expand",
            },
        },
        "update_comment": {
            "method": "PUT",
            "path": "/rest/api/3/issue/{issueIdOrKey}/comment/{id}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "id": "path id",
                "notify_users": "query notifyUsers",
                "override_editable_flag": "query overrideEditableFlag",
                "expand": "query expand",
            },
            "body": "application/json",
        },
        "get_edit_issue_meta": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/editmeta",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "override_screen_security": "query overrideScreenSecurity",
                "override_editable_flag": "query overrideEditableFlag",
            },
        },
        "notify": {
            "method": "POST",
            "path": "/rest/api/3/issue/{issueIdOrKey}/notify",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
            "body": "application/json",
        },
        "get_issue_property_keys": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/properties",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
        },
        "delete_issue_property": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/{issueIdOrKey}/properties/{propertyKey}",
            "params": {"issue_id_or_key": "path issueIdOrKey", "property_key": "path propertyKey"},
        },
        "get_issue_property": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/properties/{propertyKey}",
            "params": {"issue_id_or_key": "path issueIdOrKey", "property_key": "path propertyKey"},
        },
        "set_issue_property": {
            "method": "PUT",
            "path": "/rest/api/3/issue/{issueIdOrKey}/properties/{propertyKey}",
            "params": {"issue_id_or_key": "path issueIdOrKey", "property_key": "path propertyKey"},
            "body": "application/json",
        },
        "delete_remote_issue_link_by_global_id": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/{issueIdOrKey}/remotelink",
            "params": {"issue_id_or_key": "path issueIdOrKey", "global_id": "query globalId"},
        },
        "get_remote_issue_links": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/remotelink",
            "params": {"issue_id_or_key": "path issueIdOrKey", "global_id": "query globalId"},
        },
        "create_or_update_remote_issue_link": {
            "method": "POST",
            "path": "/rest/api/3/issue/{issueIdOrKey}/remotelink",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
            "body": "application/json",
        },
        "delete_remote_issue_link_by_id": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/{issueIdOrKey}/remotelink/{linkId}",
            "params": {"issue_id_or_key": "path issueIdOrKey", "link_id": "path linkId"},
        },
        "get_remote_issue_link_by_id": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/remotelink/{linkId}",
            "params": {"issue_id_or_key": "path issueIdOrKey", "link_id": "path linkId"},
        },
        "update_remote_issue_link": {
            "method": "PUT",
            "path": "/rest/api/3/issue/{issueIdOrKey}/remotelink/{linkId}",
            "params": {"issue_id_or_key": "path issueIdOrKey", "link_id": "path linkId"},
            "body": "application/json",
        },
        "get_transitions": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/transitions",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "expand": "query expand",
                "transition_id": "query transitionId",
                "skip_remote_only_condition": "query skipRemoteOnlyCondition",
                "include_unavailable_transitions": "query includeUnavailableTransitions",
                "sort_by_ops_bar_and_status": "query sortByOpsBarAndStatus",
            },
        },
        "do_transition": {
            "method": "POST",
            "path": "/rest/api/3/issue/{issueIdOrKey}/transitions",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "prefer_field_associated_errors": "query preferFieldAssociatedErrors",
            },
            "body": "application/json",
        },
        "remove_vote": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/{issueIdOrKey}/votes",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
        },
        "get_votes": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/votes",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
        },
        "add_vote": {
            "method": "POST",
            "path": "/rest/api/3/issue/{issueIdOrKey}/votes",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
        },
        "remove_watcher": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/{issueIdOrKey}/watchers",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "username": "query username",
                "account_id": "query accountId",
            },
        },
        "get_issue_watchers": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/watchers",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
        },
        "add_watcher": {
            "method": "POST",
            "path": "/rest/api/3/issue/{issueIdOrKey}/watchers",
            "params": {"issue_id_or_key": "path issueIdOrKey"},
            "body": "application/json",
        },
        "bulk_delete_worklogs": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "adjust_estimate": "query adjustEstimate",
                "override_editable_flag": "query overrideEditableFlag",
            },
            "body": "application/json",
        },
        "get_issue_worklog": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "started_after": "query startedAfter",
                "started_before": "query startedBefore",
                "expand": "query expand",
            },
        },
        "add_worklog": {
            "method": "POST",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "notify_users": "query notifyUsers",
                "adjust_estimate": "query adjustEstimate",
                "new_estimate": "query newEstimate",
                "reduce_by": "query reduceBy",
                "expand": "query expand",
                "override_editable_flag": "query overrideEditableFlag",
            },
            "body": "application/json",
        },
        "bulk_move_worklogs": {
            "method": "POST",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog/move",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "adjust_estimate": "query adjustEstimate",
                "override_editable_flag": "query overrideEditableFlag",
            },
            "body": "application/json",
        },
        "delete_worklog": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog/{id}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "id": "path id",
                "notify_users": "query notifyUsers",
                "adjust_estimate": "query adjustEstimate",
                "new_estimate": "query newEstimate",
                "increase_by": "query increaseBy",
                "override_editable_flag": "query overrideEditableFlag",
            },
        },
        "get_worklog": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog/{id}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "id": "path id",
                "expand": "query expand",
            },
        },
        "update_worklog": {
            "method": "PUT",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog/{id}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "id": "path id",
                "notify_users": "query notifyUsers",
                "adjust_estimate": "query adjustEstimate",
                "new_estimate": "query newEstimate",
                "expand": "query expand",
                "override_editable_flag": "query overrideEditableFlag",
            },
            "body": "application/json",
        },
        "get_worklog_property_keys": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties",
            "params": {"issue_id_or_key": "path issueIdOrKey", "worklog_id": "path worklogId"},
        },
        "delete_worklog_property": {
            "method": "DELETE",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties/{propertyKey}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "worklog_id": "path worklogId",
                "property_key": "path propertyKey",
            },
        },
        "get_worklog_property": {
            "method": "GET",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties/{propertyKey}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "worklog_id": "path worklogId",
                "property_key": "path propertyKey",
            },
        },
        "set_worklog_property": {
            "method": "PUT",
            "path": "/rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties/{propertyKey}",
            "params": {
                "issue_id_or_key": "path issueIdOrKey",
                "worklog_id": "path worklogId",
                "property_key": "path propertyKey",
            },
            "body": "application/json",
        },
        "link_issues": {
            "method": "POST",
            "path": "/rest/api/3/issueLink",
            "body": "application/json",
        },
        "delete_issue_link": {
            "method": "DELETE",
            "path": "/rest/api/3/issueLink/{linkId}",
            "params": {"link_id": "path linkId"},
        },
        "get_issue_link": {
            "method": "GET",
            "path": "/rest/api/3/issueLink/{linkId}",
            "params": {"link_id": "path linkId"},
        },
        "get_issue_link_types": {"method": "GET", "path": "/rest/api/3/issueLinkType"},
        "create_issue_link_type": {
            "method": "POST",
            "path": "/rest/api/3/issueLinkType",
            "body": "application/json",
        },
        "delete_issue_link_type": {
            "method": "DELETE",
            "path": "/rest/api/3/issueLinkType/{issueLinkTypeId}",
            "params": {"issue_link_type_id": "path issueLinkTypeId"},
        },
        "get_issue_link_type": {
            "method": "GET",
            "path": "/rest/api/3/issueLinkType/{issueLinkTypeId}",
            "params": {"issue_link_type_id": "path issueLinkTypeId"},
        },
        "update_issue_link_type": {
            "method": "PUT",
            "path": "/rest/api/3/issueLinkType/{issueLinkTypeId}",
            "params": {"issue_link_type_id": "path issueLinkTypeId"},
            "body": "application/json",
        },
        "export_archived_issues": {
            "method": "PUT",
            "path": "/rest/api/3/issues/archive/export",
            "body": "application/json",
        },
        "get_issue_security_schemes": {"method": "GET", "path": "/rest/api/3/issuesecurityschemes"},
        "create_issue_security_scheme": {
            "method": "POST",
            "path": "/rest/api/3/issuesecurityschemes",
            "body": "application/json",
        },
        "get_security_levels": {
            "method": "GET",
            "path": "/rest/api/3/issuesecurityschemes/level",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "scheme_id": "query schemeId",
                "only_default": "query onlyDefault",
            },
        },
        "set_default_levels": {
            "method": "PUT",
            "path": "/rest/api/3/issuesecurityschemes/level/default",
            "body": "application/json",
        },
        "get_security_level_members": {
            "method": "GET",
            "path": "/rest/api/3/issuesecurityschemes/level/member",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "scheme_id": "query schemeId",
                "level_id": "query levelId",
                "expand": "query expand",
            },
        },
        "search_projects_using_security_schemes": {
            "method": "GET",
            "path": "/rest/api/3/issuesecurityschemes/project",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "issue_security_scheme_id": "query issueSecuritySchemeId",
                "project_id": "query projectId",
            },
        },
        "associate_schemes_to_projects": {
            "method": "PUT",
            "path": "/rest/api/3/issuesecurityschemes/project",
            "body": "application/json",
        },
        "search_security_schemes": {
            "method": "GET",
            "path": "/rest/api/3/issuesecurityschemes/search",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "project_id": "query projectId",
            },
        },
        "get_issue_security_scheme": {
            "method": "GET",
            "path": "/rest/api/3/issuesecurityschemes/{id}",
            "params": {"id": "path id"},
        },
        "update_issue_security_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/issuesecurityschemes/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_issue_security_level_members": {
            "method": "GET",
            "path": "/rest/api/3/issuesecurityschemes/{issueSecuritySchemeId}/members",
            "params": {
                "issue_security_scheme_id": "path issueSecuritySchemeId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "issue_security_level_id": "query issueSecurityLevelId",
                "expand": "query expand",
            },
        },
        "delete_security_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/issuesecurityschemes/{schemeId}",
            "params": {"scheme_id": "path schemeId"},
        },
        "add_security_level": {
            "method": "PUT",
            "path": "/rest/api/3/issuesecurityschemes/{schemeId}/level",
            "params": {"scheme_id": "path schemeId"},
            "body": "application/json",
        },
        "remove_level": {
            "method": "DELETE",
            "path": "/rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}",
            "params": {
                "scheme_id": "path schemeId",
                "level_id": "path levelId",
                "replace_with": "query replaceWith",
            },
        },
        "update_security_level": {
            "method": "PUT",
            "path": "/rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}",
            "params": {"scheme_id": "path schemeId", "level_id": "path levelId"},
            "body": "application/json",
        },
        "add_security_level_members": {
            "method": "PUT",
            "path": "/rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}/member",
            "params": {"scheme_id": "path schemeId", "level_id": "path levelId"},
            "body": "application/json",
        },
        "remove_member_from_security_level": {
            "method": "DELETE",
            "path": "/rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}/member/{memberId}",
            "params": {
                "scheme_id": "path schemeId",
                "level_id": "path levelId",
                "member_id": "path memberId",
            },
        },
        "get_issue_all_types": {"method": "GET", "path": "/rest/api/3/issuetype"},
        "create_issue_type": {
            "method": "POST",
            "path": "/rest/api/3/issuetype",
            "body": "application/json",
        },
        "get_issue_types_for_project": {
            "method": "GET",
            "path": "/rest/api/3/issuetype/project",
            "params": {"project_id": "query projectId", "level": "query level"},
        },
        "delete_issue_type": {
            "method": "DELETE",
            "path": "/rest/api/3/issuetype/{id}",
            "params": {
                "id": "path id",
                "alternative_issue_type_id": "query alternativeIssueTypeId",
            },
        },
        "get_issue_type": {
            "method": "GET",
            "path": "/rest/api/3/issuetype/{id}",
            "params": {"id": "path id"},
        },
        "update_issue_type": {
            "method": "PUT",
            "path": "/rest/api/3/issuetype/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_alternative_issue_types": {
            "method": "GET",
            "path": "/rest/api/3/issuetype/{id}/alternatives",
            "params": {"id": "path id"},
        },
        "create_issue_type_avatar": {
            "method": "POST",
            "path": "/rest/api/3/issuetype/{id}/avatar2",
            "params": {"id": "path id", "size": "query size", "x": "query x", "y": "query y"},
            "body": "application/octet-stream",
        },
        "get_issue_type_property_keys": {
            "method": "GET",
            "path": "/rest/api/3/issuetype/{issueTypeId}/properties",
            "params": {"issue_type_id": "path issueTypeId"},
        },
        "delete_issue_type_property": {
            "method": "DELETE",
            "path": "/rest/api/3/issuetype/{issueTypeId}/properties/{propertyKey}",
            "params": {"issue_type_id": "path issueTypeId", "property_key": "path propertyKey"},
        },
        "get_issue_type_property": {
            "method": "GET",
            "path": "/rest/api/3/issuetype/{issueTypeId}/properties/{propertyKey}",
            "params": {"issue_type_id": "path issueTypeId", "property_key": "path propertyKey"},
        },
        "set_issue_type_property": {
            "method": "PUT",
            "path": "/rest/api/3/issuetype/{issueTypeId}/properties/{propertyKey}",
            "params": {"issue_type_id": "path issueTypeId", "property_key": "path propertyKey"},
            "body": "application/json",
        },
        "get_all_issue_type_schemes": {
            "method": "GET",
            "path": "/rest/api/3/issuetypescheme",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "order_by": "query orderBy",
                "expand": "query expand",
                "query_string": "query queryString",
            },
        },
        "create_issue_type_scheme": {
            "method": "POST",
            "path": "/rest/api/3/issuetypescheme",
            "body": "application/json",
        },
        "get_issue_type_schemes_mapping": {
            "method": "GET",
            "path": "/rest/api/3/issuetypescheme/mapping",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "issue_type_scheme_id": "query issueTypeSchemeId",
            },
        },
        "get_issue_type_scheme_for_projects": {
            "method": "GET",
            "path": "/rest/api/3/issuetypescheme/project",
            "params": {
                "project_id": "query projectId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "assign_issue_type_scheme_to_project": {
            "method": "PUT",
            "path": "/rest/api/3/issuetypescheme/project",
            "body": "application/json",
        },
        "delete_issue_type_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/issuetypescheme/{issueTypeSchemeId}",
            "params": {"issue_type_scheme_id": "path issueTypeSchemeId"},
        },
        "update_issue_type_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/issuetypescheme/{issueTypeSchemeId}",
            "params": {"issue_type_scheme_id": "path issueTypeSchemeId"},
            "body": "application/json",
        },
        "add_issue_types_to_issue_type_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/issuetypescheme/{issueTypeSchemeId}/issuetype",
            "params": {"issue_type_scheme_id": "path issueTypeSchemeId"},
            "body": "application/json",
        },
        "reorder_issue_types_in_issue_type_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/issuetypescheme/{issueTypeSchemeId}/issuetype/move",
            "params": {"issue_type_scheme_id": "path issueTypeSchemeId"},
            "body": "application/json",
        },
        "remove_issue_type_from_issue_type_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/issuetypescheme/{issueTypeSchemeId}/issuetype/{issueTypeId}",
            "params": {
                "issue_type_scheme_id": "path issueTypeSchemeId",
                "issue_type_id": "path issueTypeId",
            },
        },
        "get_issue_type_screen_schemes": {
            "method": "GET",
            "path": "/rest/api/3/issuetypescreenscheme",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "query_string": "query queryString",
                "order_by": "query orderBy",
                "expand": "query expand",
            },
        },
        "create_issue_type_screen_scheme": {
            "method": "POST",
            "path": "/rest/api/3/issuetypescreenscheme",
            "body": "application/json",
        },
        "get_issue_type_screen_scheme_mappings": {
            "method": "GET",
            "path": "/rest/api/3/issuetypescreenscheme/mapping",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "issue_type_screen_scheme_id": "query issueTypeScreenSchemeId",
            },
        },
        "get_issue_type_screen_scheme_project_associations": {
            "method": "GET",
            "path": "/rest/api/3/issuetypescreenscheme/project",
            "params": {
                "project_id": "query projectId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "assign_issue_type_screen_scheme_to_project": {
            "method": "PUT",
            "path": "/rest/api/3/issuetypescreenscheme/project",
            "body": "application/json",
        },
        "delete_issue_type_screen_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}",
            "params": {"issue_type_screen_scheme_id": "path issueTypeScreenSchemeId"},
        },
        "update_issue_type_screen_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}",
            "params": {"issue_type_screen_scheme_id": "path issueTypeScreenSchemeId"},
            "body": "application/json",
        },
        "append_mappings_for_issue_type_screen_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/mapping",
            "params": {"issue_type_screen_scheme_id": "path issueTypeScreenSchemeId"},
            "body": "application/json",
        },
        "update_default_screen_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/mapping/default",
            "params": {"issue_type_screen_scheme_id": "path issueTypeScreenSchemeId"},
            "body": "application/json",
        },
        "remove_mappings_from_issue_type_screen_scheme": {
            "method": "POST",
            "path": "/rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/mapping/remove",
            "params": {"issue_type_screen_scheme_id": "path issueTypeScreenSchemeId"},
            "body": "application/json",
        },
        "get_projects_for_issue_type_screen_scheme": {
            "method": "GET",
            "path": "/rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/project",
            "params": {
                "issue_type_screen_scheme_id": "path issueTypeScreenSchemeId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "query": "query query",
            },
        },
        "get_auto_complete": {"method": "GET", "path": "/rest/api/3/jql/autocompletedata"},
        "get_auto_complete_post": {
            "method": "POST",
            "path": "/rest/api/3/jql/autocompletedata",
            "body": "application/json",
        },
        "get_field_auto_complete_for_query_string": {
            "method": "GET",
            "path": "/rest/api/3/jql/autocompletedata/suggestions",
            "params": {
                "field_name": "query fieldName",
                "field_value": "query fieldValue",
                "predicate_name": "query predicateName",
                "predicate_value": "query predicateValue",
                "max_results": "query maxResults",
            },
        },
        "get_precomputations": {
            "method": "GET",
            "path": "/rest/api/3/jql/function/computation",
            "params": {
                "function_key": "query functionKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "order_by": "query orderBy",
            },
        },
        "update_precomputations": {
            "method": "POST",
            "path": "/rest/api/3/jql/function/computation",
            "params": {"skip_not_found_precomputations": "query skipNotFoundPrecomputations"},
            "body": "application/json",
        },
        "get_precomputations_by_id": {
            "method": "POST",
            "path": "/rest/api/3/jql/function/computation/search",
            "params": {"order_by": "query orderBy"},
            "body": "application/json",
        },
        "match_issues": {
            "method": "POST",
            "path": "/rest/api/3/jql/match",
            "body": "application/json",
        },
        "parse_jql_queries": {
            "method": "POST",
            "path": "/rest/api/3/jql/parse",
            "params": {"validation": "query validation"},
            "body": "application/json",
        },
        "migrate_queries": {
            "method": "POST",
            "path": "/rest/api/3/jql/pdcleaner",
            "body": "application/json",
        },
        "sanitise_jql_queries": {
            "method": "POST",
            "path": "/rest/api/3/jql/sanitize",
            "body": "application/json",
        },
        "get_all_labels": {
            "method": "GET",
            "path": "/rest/api/3/label",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "query": "query query",
                "scope": "query scope",
            },
        },
        "get_approximate_license_count": {
            "method": "GET",
            "path": "/rest/api/3/license/approximateLicenseCount",
        },
        "get_approximate_application_license_count": {
            "method": "GET",
            "path": "/rest/api/3/license/approximateLicenseCount/product/{applicationKey}",
            "params": {"application_key": "path applicationKey"},
        },
        "get_my_permissions": {
            "method": "GET",
            "path": "/rest/api/3/mypermissions",
            "params": {
                "project_key": "query projectKey",
                "project_id": "query projectId",
                "issue_key": "query issueKey",
                "issue_id": "query issueId",
                "permissions": "query permissions",
                "project_uuid": "query projectUuid",
                "project_configuration_uuid": "query projectConfigurationUuid",
                "comment_id": "query commentId",
            },
        },
        "remove_preference": {
            "method": "DELETE",
            "path": "/rest/api/3/mypreferences",
            "params": {"key": "query key"},
        },
        "get_preference": {
            "method": "GET",
            "path": "/rest/api/3/mypreferences",
            "params": {"key": "query key"},
        },
        "set_preference": {
            "method": "PUT",
            "path": "/rest/api/3/mypreferences",
            "params": {"key": "query key"},
            "body": "application/json",
        },
        "get_locale": {"method": "GET", "path": "/rest/api/3/mypreferences/locale"},
        "set_locale": {
            "method": "PUT",
            "path": "/rest/api/3/mypreferences/locale",
            "body": "application/json",
        },
        "get_current_user": {
            "method": "GET",
            "path": "/rest/api/3/myself",
            "params": {"expand": "query expand"},
        },
        "get_notification_schemes": {
            "method": "GET",
            "path": "/rest/api/3/notificationscheme",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "project_id": "query projectId",
                "only_default": "query onlyDefault",
                "expand": "query expand",
            },
        },
        "create_notification_scheme": {
            "method": "POST",
            "path": "/rest/api/3/notificationscheme",
            "body": "application/json",
        },
        "get_notification_scheme_to_project_mappings": {
            "method": "GET",
            "path": "/rest/api/3/notificationscheme/project",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "notification_scheme_id": "query notificationSchemeId",
                "project_id": "query projectId",
            },
        },
        "get_notification_scheme": {
            "method": "GET",
            "path": "/rest/api/3/notificationscheme/{id}",
            "params": {"id": "path id", "expand": "query expand"},
        },
        "update_notification_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/notificationscheme/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "add_notifications": {
            "method": "PUT",
            "path": "/rest/api/3/notificationscheme/{id}/notification",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_notification_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/notificationscheme/{notificationSchemeId}",
            "params": {"notification_scheme_id": "path notificationSchemeId"},
        },
        "remove_notification_from_notification_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/notificationscheme/{notificationSchemeId}/notification/{notificationId}",
            "params": {
                "notification_scheme_id": "path notificationSchemeId",
                "notification_id": "path notificationId",
            },
        },
        "get_all_permissions": {"method": "GET", "path": "/rest/api/3/permissions"},
        "get_bulk_permissions": {
            "method": "POST",
            "path": "/rest/api/3/permissions/check",
            "body": "application/json",
        },
        "get_permitted_projects": {
            "method": "POST",
            "path": "/rest/api/3/permissions/project",
            "body": "application/json",
        },
        "get_all_permission_schemes": {
            "method": "GET",
            "path": "/rest/api/3/permissionscheme",
            "params": {"expand": "query expand"},
        },
        "create_permission_scheme": {
            "method": "POST",
            "path": "/rest/api/3/permissionscheme",
            "params": {"expand": "query expand"},
            "body": "application/json",
        },
        "delete_permission_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/permissionscheme/{schemeId}",
            "params": {"scheme_id": "path schemeId"},
        },
        "get_permission_scheme": {
            "method": "GET",
            "path": "/rest/api/3/permissionscheme/{schemeId}",
            "params": {"scheme_id": "path schemeId", "expand": "query expand"},
        },
        "update_permission_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/permissionscheme/{schemeId}",
            "params": {"scheme_id": "path schemeId", "expand": "query expand"},
            "body": "application/json",
        },
        "get_permission_scheme_grants": {
            "method": "GET",
            "path": "/rest/api/3/permissionscheme/{schemeId}/permission",
            "params": {"scheme_id": "path schemeId", "expand": "query expand"},
        },
        "create_permission_grant": {
            "method": "POST",
            "path": "/rest/api/3/permissionscheme/{schemeId}/permission",
            "params": {"scheme_id": "path schemeId", "expand": "query expand"},
            "body": "application/json",
        },
        "delete_permission_scheme_entity": {
            "method": "DELETE",
            "path": "/rest/api/3/permissionscheme/{schemeId}/permission/{permissionId}",
            "params": {"scheme_id": "path schemeId", "permission_id": "path permissionId"},
        },
        "get_permission_scheme_grant": {
            "method": "GET",
            "path": "/rest/api/3/permissionscheme/{schemeId}/permission/{permissionId}",
            "params": {
                "scheme_id": "path schemeId",
                "permission_id": "path permissionId",
                "expand": "query expand",
            },
        },
        "get_plans": {
            "method": "GET",
            "path": "/rest/api/3/plans/plan",
            "params": {
                "include_trashed": "query includeTrashed",
                "include_archived": "query includeArchived",
                "cursor": "query cursor",
                "max_results": "query maxResults",
            },
        },
        "create_plan": {
            "method": "POST",
            "path": "/rest/api/3/plans/plan",
            "params": {"use_group_id": "query useGroupId"},
            "body": "application/json",
        },
        "get_plan": {
            "method": "GET",
            "path": "/rest/api/3/plans/plan/{planId}",
            "params": {"plan_id": "path planId", "use_group_id": "query useGroupId"},
        },
        "update_plan": {
            "method": "PUT",
            "path": "/rest/api/3/plans/plan/{planId}",
            "params": {"plan_id": "path planId", "use_group_id": "query useGroupId"},
            "body": "application/json-patch+json",
        },
        "archive_plan": {
            "method": "PUT",
            "path": "/rest/api/3/plans/plan/{planId}/archive",
            "params": {"plan_id": "path planId"},
        },
        "duplicate_plan": {
            "method": "POST",
            "path": "/rest/api/3/plans/plan/{planId}/duplicate",
            "params": {"plan_id": "path planId"},
            "body": "application/json",
        },
        "get_teams": {
            "method": "GET",
            "path": "/rest/api/3/plans/plan/{planId}/team",
            "params": {
                "plan_id": "path planId",
                "cursor": "query cursor",
                "max_results": "query maxResults",
            },
        },
        "add_atlassian_team": {
            "method": "POST",
            "path": "/rest/api/3/plans/plan/{planId}/team/atlassian",
            "params": {"plan_id": "path planId"},
            "body": "application/json",
        },
        "remove_atlassian_team": {
            "method": "DELETE",
            "path": "/rest/api/3/plans/plan/{planId}/team/atlassian/{atlassianTeamId}",
            "params": {"plan_id": "path planId", "atlassian_team_id": "path atlassianTeamId"},
        },
        "get_atlassian_team": {
            "method": "GET",
            "path": "/rest/api/3/plans/plan/{planId}/team/atlassian/{atlassianTeamId}",
            "params": {"plan_id": "path planId", "atlassian_team_id": "path atlassianTeamId"},
        },
        "update_atlassian_team": {
            "method": "PUT",
            "path": "/rest/api/3/plans/plan/{planId}/team/atlassian/{atlassianTeamId}",
            "params": {"plan_id": "path planId", "atlassian_team_id": "path atlassianTeamId"},
            "body": "application/json-patch+json",
        },
        "create_plan_only_team": {
            "method": "POST",
            "path": "/rest/api/3/plans/plan/{planId}/team/planonly",
            "params": {"plan_id": "path planId"},
            "body": "application/json",
        },
        "delete_plan_only_team": {
            "method": "DELETE",
            "path": "/rest/api/3/plans/plan/{planId}/team/planonly/{planOnlyTeamId}",
            "params": {"plan_id": "path planId", "plan_only_team_id": "path planOnlyTeamId"},
        },
        "get_plan_only_team": {
            "method": "GET",
            "path": "/rest/api/3/plans/plan/{planId}/team/planonly/{planOnlyTeamId}",
            "params": {"plan_id": "path planId", "plan_only_team_id": "path planOnlyTeamId"},
        },
        "update_plan_only_team": {
            "method": "PUT",
            "path": "/rest/api/3/plans/plan/{planId}/team/planonly/{planOnlyTeamId}",
            "params": {"plan_id": "path planId", "plan_only_team_id": "path planOnlyTeamId"},
            "body": "application/json-patch+json",
        },
        "trash_plan": {
            "method": "PUT",
            "path": "/rest/api/3/plans/plan/{planId}/trash",
            "params": {"plan_id": "path planId"},
        },
        "list_policies": {
            "method": "GET",
            "path": "/rest/api/3/policies",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "cursor": "query cursor",
            },
        },
        "get_policy_state": {
            "method": "GET",
            "path": "/rest/api/3/policies/project/{projectIdOrKey}",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "set_project_policies": {
            "method": "PUT",
            "path": "/rest/api/3/policies/project/{projectIdOrKey}/policies",
            "params": {"project_id_or_key": "path projectIdOrKey"},
            "body": "application/json",
        },
        "get_project_rules": {
            "method": "GET",
            "path": "/rest/api/3/policies/project/{projectIdOrKey}/rules",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "rule_type_ids": "query ruleTypeIds",
            },
        },
        "validate_policy_application": {
            "method": "POST",
            "path": "/rest/api/3/policies/project/{projectIdOrKey}/validate",
            "params": {"project_id_or_key": "path projectIdOrKey"},
            "body": "application/json",
        },
        "add_policy_to_projects": {
            "method": "POST",
            "path": "/rest/api/3/policies/{policyId}/apply",
            "params": {"policy_id": "path policyId"},
            "body": "application/json",
        },
        "remove_policy_from_projects": {
            "method": "POST",
            "path": "/rest/api/3/policies/{policyId}/remove",
            "params": {"policy_id": "path policyId"},
            "body": "application/json",
        },
        "get_priorities": {"method": "GET", "path": "/rest/api/3/priority"},
        "create_priority": {
            "method": "POST",
            "path": "/rest/api/3/priority",
            "body": "application/json",
        },
        "set_default_priority": {
            "method": "PUT",
            "path": "/rest/api/3/priority/default",
            "body": "application/json",
        },
        "move_priorities": {
            "method": "PUT",
            "path": "/rest/api/3/priority/move",
            "body": "application/json",
        },
        "search_priorities": {
            "method": "GET",
            "path": "/rest/api/3/priority/search",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "project_id": "query projectId",
                "priority_name": "query priorityName",
                "only_default": "query onlyDefault",
                "expand": "query expand",
            },
        },
        "delete_priority": {
            "method": "DELETE",
            "path": "/rest/api/3/priority/{id}",
            "params": {"id": "path id"},
        },
        "get_priority": {
            "method": "GET",
            "path": "/rest/api/3/priority/{id}",
            "params": {"id": "path id"},
        },
        "update_priority": {
            "method": "PUT",
            "path": "/rest/api/3/priority/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_priority_schemes": {
            "method": "GET",
            "path": "/rest/api/3/priorityscheme",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "priority_id": "query priorityId",
                "scheme_id": "query schemeId",
                "scheme_name": "query schemeName",
                "only_default": "query onlyDefault",
                "order_by": "query orderBy",
                "expand": "query expand",
            },
        },
        "create_priority_scheme": {
            "method": "POST",
            "path": "/rest/api/3/priorityscheme",
            "body": "application/json",
        },
        "suggested_priorities_for_mappings": {
            "method": "POST",
            "path": "/rest/api/3/priorityscheme/mappings",
            "body": "application/json",
        },
        "get_available_priorities_by_priority_scheme": {
            "method": "GET",
            "path": "/rest/api/3/priorityscheme/priorities/available",
            "params": {
                "scheme_id": "query schemeId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "query": "query query",
                "exclude": "query exclude",
            },
        },
        "delete_priority_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/priorityscheme/{schemeId}",
            "params": {"scheme_id": "path schemeId"},
        },
        "update_priority_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/priorityscheme/{schemeId}",
            "params": {"scheme_id": "path schemeId"},
            "body": "application/json",
        },
        "get_priorities_by_priority_scheme": {
            "method": "GET",
            "path": "/rest/api/3/priorityscheme/{schemeId}/priorities",
            "params": {
                "scheme_id": "path schemeId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "get_projects_by_priority_scheme": {
            "method": "GET",
            "path": "/rest/api/3/priorityscheme/{schemeId}/projects",
            "params": {
                "scheme_id": "path schemeId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "project_id": "query projectId",
                "query": "query query",
            },
        },
        "get_all_projects": {
            "method": "GET",
            "path": "/rest/api/3/project",
            "params": {
                "expand": "query expand",
                "recent": "query recent",
                "properties": "query properties",
            },
        },
        "create_project": {
            "method": "POST",
            "path": "/rest/api/3/project",
            "body": "application/json",
        },
        "create_project_with_custom_template": {
            "method": "POST",
            "path": "/rest/api/3/project-template",
            "body": "application/json",
        },
        "edit_template": {
            "method": "PUT",
            "path": "/rest/api/3/project-template/edit-template",
            "body": "application/json",
        },
        "live_template": {
            "method": "GET",
            "path": "/rest/api/3/project-template/live-template",
            "params": {"project_id": "query projectId", "template_key": "query templateKey"},
        },
        "remove_template": {
            "method": "DELETE",
            "path": "/rest/api/3/project-template/remove-template",
            "params": {"template_key": "query templateKey"},
        },
        "save_template": {
            "method": "POST",
            "path": "/rest/api/3/project-template/save-template",
            "body": "application/json",
        },
        "get_recent": {
            "method": "GET",
            "path": "/rest/api/3/project/recent",
            "params": {"expand": "query expand", "properties": "query properties"},
        },
        "search_projects": {
            "method": "GET",
            "path": "/rest/api/3/project/search",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "order_by": "query orderBy",
                "id": "query id",
                "keys": "query keys",
                "query": "query query",
                "type_key": "query typeKey",
                "category_id": "query categoryId",
                "action": "query action",
                "expand": "query expand",
                "status": "query status",
                "properties": "query properties",
                "property_query": "query propertyQuery",
                "nulls_last": "query nullsLast",
            },
        },
        "get_all_project_types": {"method": "GET", "path": "/rest/api/3/project/type"},
        "get_all_accessible_project_types": {
            "method": "GET",
            "path": "/rest/api/3/project/type/accessible",
        },
        "get_project_type_by_key": {
            "method": "GET",
            "path": "/rest/api/3/project/type/{projectTypeKey}",
            "params": {"project_type_key": "path projectTypeKey"},
        },
        "get_accessible_project_type_by_key": {
            "method": "GET",
            "path": "/rest/api/3/project/type/{projectTypeKey}/accessible",
            "params": {"project_type_key": "path projectTypeKey"},
        },
        "delete_project": {
            "method": "DELETE",
            "path": "/rest/api/3/project/{projectIdOrKey}",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "enable_undo": "query enableUndo",
            },
        },
        "get_project": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "expand": "query expand",
                "properties": "query properties",
            },
        },
        "update_project": {
            "method": "PUT",
            "path": "/rest/api/3/project/{projectIdOrKey}",
            "params": {"project_id_or_key": "path projectIdOrKey", "expand": "query expand"},
            "body": "application/json",
        },
        "archive_project": {
            "method": "POST",
            "path": "/rest/api/3/project/{projectIdOrKey}/archive",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "update_project_avatar": {
            "method": "PUT",
            "path": "/rest/api/3/project/{projectIdOrKey}/avatar",
            "params": {"project_id_or_key": "path projectIdOrKey"},
            "body": "application/json",
        },
        "delete_project_avatar": {
            "method": "DELETE",
            "path": "/rest/api/3/project/{projectIdOrKey}/avatar/{id}",
            "params": {"project_id_or_key": "path projectIdOrKey", "id": "path id"},
        },
        "create_project_avatar": {
            "method": "POST",
            "path": "/rest/api/3/project/{projectIdOrKey}/avatar2",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "x": "query x",
                "y": "query y",
                "size": "query size",
            },
            "body": "application/octet-stream",
        },
        "get_all_project_avatars": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/avatars",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "get_project_classification_config": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/classification-config",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "remove_default_project_classification": {
            "method": "DELETE",
            "path": "/rest/api/3/project/{projectIdOrKey}/classification-level/default",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "get_default_project_classification": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/classification-level/default",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "update_default_project_classification": {
            "method": "PUT",
            "path": "/rest/api/3/project/{projectIdOrKey}/classification-level/default",
            "params": {"project_id_or_key": "path projectIdOrKey"},
            "body": "application/json",
        },
        "get_project_components_paginated": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/component",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "order_by": "query orderBy",
                "component_source": "query componentSource",
                "query": "query query",
            },
        },
        "get_project_components": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/components",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "component_source": "query componentSource",
            },
        },
        "delete_project_asynchronously": {
            "method": "POST",
            "path": "/rest/api/3/project/{projectIdOrKey}/delete",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "get_features_for_project": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/features",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "toggle_feature_for_project": {
            "method": "PUT",
            "path": "/rest/api/3/project/{projectIdOrKey}/features/{featureKey}",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "feature_key": "path featureKey",
            },
            "body": "application/json",
        },
        "get_project_property_keys": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/properties",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "delete_project_property": {
            "method": "DELETE",
            "path": "/rest/api/3/project/{projectIdOrKey}/properties/{propertyKey}",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "property_key": "path propertyKey",
            },
        },
        "get_project_property": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/properties/{propertyKey}",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "property_key": "path propertyKey",
            },
        },
        "set_project_property": {
            "method": "PUT",
            "path": "/rest/api/3/project/{projectIdOrKey}/properties/{propertyKey}",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "property_key": "path propertyKey",
            },
            "body": "application/json",
        },
        "restore": {
            "method": "POST",
            "path": "/rest/api/3/project/{projectIdOrKey}/restore",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "get_project_roles": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/role",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "delete_actor": {
            "method": "DELETE",
            "path": "/rest/api/3/project/{projectIdOrKey}/role/{id}",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "id": "path id",
                "user": "query user",
                "group": "query group",
                "group_id": "query groupId",
            },
        },
        "get_project_role": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/role/{id}",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "id": "path id",
                "exclude_inactive_users": "query excludeInactiveUsers",
            },
        },
        "add_actor_users": {
            "method": "POST",
            "path": "/rest/api/3/project/{projectIdOrKey}/role/{id}",
            "params": {"project_id_or_key": "path projectIdOrKey", "id": "path id"},
            "body": "application/json",
        },
        "set_actors": {
            "method": "PUT",
            "path": "/rest/api/3/project/{projectIdOrKey}/role/{id}",
            "params": {"project_id_or_key": "path projectIdOrKey", "id": "path id"},
            "body": "application/json",
        },
        "get_project_role_details": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/roledetails",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "current_member": "query currentMember",
                "exclude_connect_addons": "query excludeConnectAddons",
                "exclude_other_service_roles": "query excludeOtherServiceRoles",
            },
        },
        "get_all_statuses": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/statuses",
            "params": {"project_id_or_key": "path projectIdOrKey"},
        },
        "get_project_versions_paginated": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/version",
            "params": {
                "project_id_or_key": "path projectIdOrKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "order_by": "query orderBy",
                "query": "query query",
                "status": "query status",
                "expand": "query expand",
            },
        },
        "get_project_versions": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectIdOrKey}/versions",
            "params": {"project_id_or_key": "path projectIdOrKey", "expand": "query expand"},
        },
        "get_project_email": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectId}/email",
            "params": {"project_id": "path projectId"},
        },
        "update_project_email": {
            "method": "PUT",
            "path": "/rest/api/3/project/{projectId}/email",
            "params": {"project_id": "path projectId"},
            "body": "application/json",
        },
        "get_hierarchy": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectId}/hierarchy",
            "params": {"project_id": "path projectId"},
        },
        "get_project_issue_security_scheme": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectKeyOrId}/issuesecuritylevelscheme",
            "params": {"project_key_or_id": "path projectKeyOrId"},
        },
        "get_notification_scheme_for_project": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectKeyOrId}/notificationscheme",
            "params": {"project_key_or_id": "path projectKeyOrId", "expand": "query expand"},
        },
        "get_assigned_permission_scheme": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectKeyOrId}/permissionscheme",
            "params": {"project_key_or_id": "path projectKeyOrId", "expand": "query expand"},
        },
        "assign_permission_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/project/{projectKeyOrId}/permissionscheme",
            "params": {"project_key_or_id": "path projectKeyOrId", "expand": "query expand"},
            "body": "application/json",
        },
        "get_security_levels_for_project": {
            "method": "GET",
            "path": "/rest/api/3/project/{projectKeyOrId}/securitylevel",
            "params": {"project_key_or_id": "path projectKeyOrId"},
        },
        "get_all_project_categories": {"method": "GET", "path": "/rest/api/3/projectCategory"},
        "create_project_category": {
            "method": "POST",
            "path": "/rest/api/3/projectCategory",
            "body": "application/json",
        },
        "remove_project_category": {
            "method": "DELETE",
            "path": "/rest/api/3/projectCategory/{id}",
            "params": {"id": "path id"},
        },
        "get_project_category_by_id": {
            "method": "GET",
            "path": "/rest/api/3/projectCategory/{id}",
            "params": {"id": "path id"},
        },
        "update_project_category": {
            "method": "PUT",
            "path": "/rest/api/3/projectCategory/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_project_fields": {
            "method": "GET",
            "path": "/rest/api/3/projects/fields",
            "params": {
                "project_id": "query projectId",
                "work_type_id": "query workTypeId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "field_id": "query fieldId",
            },
        },
        "validate_project_key": {
            "method": "GET",
            "path": "/rest/api/3/projectvalidate/key",
            "params": {"key": "query key"},
        },
        "get_valid_project_key": {
            "method": "GET",
            "path": "/rest/api/3/projectvalidate/validProjectKey",
            "params": {"key": "query key"},
        },
        "get_valid_project_name": {
            "method": "GET",
            "path": "/rest/api/3/projectvalidate/validProjectName",
            "params": {"name": "query name"},
        },
        "redact": {"method": "POST", "path": "/rest/api/3/redact", "body": "application/json"},
        "get_redaction_status": {
            "method": "GET",
            "path": "/rest/api/3/redact/status/{jobId}",
            "params": {"job_id": "path jobId"},
        },
        "get_resolutions": {"method": "GET", "path": "/rest/api/3/resolution"},
        "create_resolution": {
            "method": "POST",
            "path": "/rest/api/3/resolution",
            "body": "application/json",
        },
        "set_default_resolution": {
            "method": "PUT",
            "path": "/rest/api/3/resolution/default",
            "body": "application/json",
        },
        "move_resolutions": {
            "method": "PUT",
            "path": "/rest/api/3/resolution/move",
            "body": "application/json",
        },
        "search_resolutions": {
            "method": "GET",
            "path": "/rest/api/3/resolution/search",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "only_default": "query onlyDefault",
            },
        },
        "delete_resolution": {
            "method": "DELETE",
            "path": "/rest/api/3/resolution/{id}",
            "params": {"id": "path id", "replace_with": "query replaceWith"},
        },
        "get_resolution": {
            "method": "GET",
            "path": "/rest/api/3/resolution/{id}",
            "params": {"id": "path id"},
        },
        "update_resolution": {
            "method": "PUT",
            "path": "/rest/api/3/resolution/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_all_project_roles": {"method": "GET", "path": "/rest/api/3/role"},
        "create_project_role": {
            "method": "POST",
            "path": "/rest/api/3/role",
            "body": "application/json",
        },
        "delete_project_role": {
            "method": "DELETE",
            "path": "/rest/api/3/role/{id}",
            "params": {"id": "path id", "swap": "query swap"},
        },
        "get_project_role_by_id": {
            "method": "GET",
            "path": "/rest/api/3/role/{id}",
            "params": {"id": "path id"},
        },
        "partial_update_project_role": {
            "method": "POST",
            "path": "/rest/api/3/role/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "fully_update_project_role": {
            "method": "PUT",
            "path": "/rest/api/3/role/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_project_role_actors_from_role": {
            "method": "DELETE",
            "path": "/rest/api/3/role/{id}/actors",
            "params": {
                "id": "path id",
                "user": "query user",
                "group_id": "query groupId",
                "group": "query group",
            },
        },
        "get_project_role_actors_for_role": {
            "method": "GET",
            "path": "/rest/api/3/role/{id}/actors",
            "params": {"id": "path id"},
        },
        "add_project_role_actors_to_role": {
            "method": "POST",
            "path": "/rest/api/3/role/{id}/actors",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_screens": {
            "method": "GET",
            "path": "/rest/api/3/screens",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "query_string": "query queryString",
                "scope": "query scope",
                "order_by": "query orderBy",
            },
        },
        "create_screen": {
            "method": "POST",
            "path": "/rest/api/3/screens",
            "body": "application/json",
        },
        "add_field_to_default_screen": {
            "method": "POST",
            "path": "/rest/api/3/screens/addToDefault/{fieldId}",
            "params": {"field_id": "path fieldId"},
        },
        "get_bulk_screen_tabs": {
            "method": "GET",
            "path": "/rest/api/3/screens/tabs",
            "params": {
                "screen_id": "query screenId",
                "tab_id": "query tabId",
                "start_at": "query startAt",
                "max_result": "query maxResult",
            },
        },
        "delete_screen": {
            "method": "DELETE",
            "path": "/rest/api/3/screens/{screenId}",
            "params": {"screen_id": "path screenId"},
        },
        "update_screen": {
            "method": "PUT",
            "path": "/rest/api/3/screens/{screenId}",
            "params": {"screen_id": "path screenId"},
            "body": "application/json",
        },
        "get_available_screen_fields": {
            "method": "GET",
            "path": "/rest/api/3/screens/{screenId}/availableFields",
            "params": {"screen_id": "path screenId"},
        },
        "get_all_screen_tabs": {
            "method": "GET",
            "path": "/rest/api/3/screens/{screenId}/tabs",
            "params": {"screen_id": "path screenId", "project_key": "query projectKey"},
        },
        "add_screen_tab": {
            "method": "POST",
            "path": "/rest/api/3/screens/{screenId}/tabs",
            "params": {"screen_id": "path screenId"},
            "body": "application/json",
        },
        "delete_screen_tab": {
            "method": "DELETE",
            "path": "/rest/api/3/screens/{screenId}/tabs/{tabId}",
            "params": {"screen_id": "path screenId", "tab_id": "path tabId"},
        },
        "rename_screen_tab": {
            "method": "PUT",
            "path": "/rest/api/3/screens/{screenId}/tabs/{tabId}",
            "params": {"screen_id": "path screenId", "tab_id": "path tabId"},
            "body": "application/json",
        },
        "get_all_screen_tab_fields": {
            "method": "GET",
            "path": "/rest/api/3/screens/{screenId}/tabs/{tabId}/fields",
            "params": {
                "screen_id": "path screenId",
                "tab_id": "path tabId",
                "project_key": "query projectKey",
            },
        },
        "add_screen_tab_field": {
            "method": "POST",
            "path": "/rest/api/3/screens/{screenId}/tabs/{tabId}/fields",
            "params": {
                "screen_id": "path screenId",
                "tab_id": "path tabId",
                "skip_field_association": "query skipFieldAssociation",
            },
            "body": "application/json",
        },
        "remove_screen_tab_field": {
            "method": "DELETE",
            "path": "/rest/api/3/screens/{screenId}/tabs/{tabId}/fields/{id}",
            "params": {"screen_id": "path screenId", "tab_id": "path tabId", "id": "path id"},
        },
        "move_screen_tab_field": {
            "method": "POST",
            "path": "/rest/api/3/screens/{screenId}/tabs/{tabId}/fields/{id}/move",
            "params": {"screen_id": "path screenId", "tab_id": "path tabId", "id": "path id"},
            "body": "application/json",
        },
        "move_screen_tab": {
            "method": "POST",
            "path": "/rest/api/3/screens/{screenId}/tabs/{tabId}/move/{pos}",
            "params": {"screen_id": "path screenId", "tab_id": "path tabId", "pos": "path pos"},
        },
        "get_screen_schemes": {
            "method": "GET",
            "path": "/rest/api/3/screenscheme",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "id": "query id",
                "expand": "query expand",
                "query_string": "query queryString",
                "order_by": "query orderBy",
            },
        },
        "create_screen_scheme": {
            "method": "POST",
            "path": "/rest/api/3/screenscheme",
            "body": "application/json",
        },
        "delete_screen_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/screenscheme/{screenSchemeId}",
            "params": {"screen_scheme_id": "path screenSchemeId"},
        },
        "update_screen_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/screenscheme/{screenSchemeId}",
            "params": {"screen_scheme_id": "path screenSchemeId"},
            "body": "application/json",
        },
        "search_for_issues_using_jql": {
            "method": "GET",
            "path": "/rest/api/3/search",
            "params": {
                "jql": "query jql",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "validate_query": "query validateQuery",
                "fields": "query fields",
                "expand": "query expand",
                "properties": "query properties",
                "fields_by_keys": "query fieldsByKeys",
                "fail_fast": "query failFast",
            },
        },
        "search_for_issues_using_jql_post": {
            "method": "POST",
            "path": "/rest/api/3/search",
            "body": "application/json",
        },
        "count_issues": {
            "method": "POST",
            "path": "/rest/api/3/search/approximate-count",
            "body": "application/json",
        },
        "search_and_reconsile_issues_using_jql": {
            "method": "GET",
            "path": "/rest/api/3/search/jql",
            "params": {
                "jql": "query jql",
                "next_page_token": "query nextPageToken",
                "max_results": "query maxResults",
                "fields": "query fields",
                "expand": "query expand",
                "properties": "query properties",
                "fields_by_keys": "query fieldsByKeys",
                "fail_fast": "query failFast",
                "reconcile_issues": "query reconcileIssues",
                "include_archived_projects": "query includeArchivedProjects",
            },
        },
        "search_and_reconsile_issues_using_jql_post": {
            "method": "POST",
            "path": "/rest/api/3/search/jql",
            "body": "application/json",
        },
        "get_issue_security_level": {
            "method": "GET",
            "path": "/rest/api/3/securitylevel/{id}",
            "params": {"id": "path id"},
        },
        "get_server_info": {"method": "GET", "path": "/rest/api/3/serverInfo"},
        "get_issue_navigator_default_columns": {
            "method": "GET",
            "path": "/rest/api/3/settings/columns",
        },
        "set_issue_navigator_default_columns": {
            "method": "PUT",
            "path": "/rest/api/3/settings/columns",
            "body": "multipart/form-data",
        },
        "get_statuses": {"method": "GET", "path": "/rest/api/3/status"},
        "get_status": {
            "method": "GET",
            "path": "/rest/api/3/status/{idOrName}",
            "params": {"id_or_name": "path idOrName"},
        },
        "get_status_categories": {"method": "GET", "path": "/rest/api/3/statuscategory"},
        "get_status_category": {
            "method": "GET",
            "path": "/rest/api/3/statuscategory/{idOrKey}",
            "params": {"id_or_key": "path idOrKey"},
        },
        "delete_statuses_by_id": {
            "method": "DELETE",
            "path": "/rest/api/3/statuses",
            "params": {"id": "query id"},
        },
        "get_statuses_by_id": {
            "method": "GET",
            "path": "/rest/api/3/statuses",
            "params": {"id": "query id"},
        },
        "create_statuses": {
            "method": "POST",
            "path": "/rest/api/3/statuses",
            "body": "application/json",
        },
        "update_statuses": {
            "method": "PUT",
            "path": "/rest/api/3/statuses",
            "body": "application/json",
        },
        "get_statuses_by_name": {
            "method": "GET",
            "path": "/rest/api/3/statuses/byNames",
            "params": {"name": "query name", "project_id": "query projectId"},
        },
        "search": {
            "method": "GET",
            "path": "/rest/api/3/statuses/search",
            "params": {
                "project_id": "query projectId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "search_string": "query searchString",
                "status_category": "query statusCategory",
                "include_global_statuses": "query includeGlobalStatuses",
            },
        },
        "get_project_issue_type_usages_for_status": {
            "method": "GET",
            "path": "/rest/api/3/statuses/{statusId}/project/{projectId}/issueTypeUsages",
            "params": {
                "status_id": "path statusId",
                "project_id": "path projectId",
                "next_page_token": "query nextPageToken",
                "max_results": "query maxResults",
            },
        },
        "get_project_usages_for_status": {
            "method": "GET",
            "path": "/rest/api/3/statuses/{statusId}/projectUsages",
            "params": {
                "status_id": "path statusId",
                "next_page_token": "query nextPageToken",
                "max_results": "query maxResults",
            },
        },
        "get_workflow_usages_for_status": {
            "method": "GET",
            "path": "/rest/api/3/statuses/{statusId}/workflowUsages",
            "params": {
                "status_id": "path statusId",
                "next_page_token": "query nextPageToken",
                "max_results": "query maxResults",
            },
        },
        "get_task": {
            "method": "GET",
            "path": "/rest/api/3/task/{taskId}",
            "params": {"task_id": "path taskId"},
        },
        "cancel_task": {
            "method": "POST",
            "path": "/rest/api/3/task/{taskId}/cancel",
            "params": {"task_id": "path taskId"},
        },
        "get_ui_modifications": {
            "method": "GET",
            "path": "/rest/api/3/uiModifications",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "expand": "query expand",
            },
        },
        "create_ui_modification": {
            "method": "POST",
            "path": "/rest/api/3/uiModifications",
            "body": "application/json",
        },
        "delete_ui_modification": {
            "method": "DELETE",
            "path": "/rest/api/3/uiModifications/{uiModificationId}",
            "params": {"ui_modification_id": "path uiModificationId"},
        },
        "update_ui_modification": {
            "method": "PUT",
            "path": "/rest/api/3/uiModifications/{uiModificationId}",
            "params": {"ui_modification_id": "path uiModificationId"},
            "body": "application/json",
        },
        "get_avatars": {
            "method": "GET",
            "path": "/rest/api/3/universal_avatar/type/{type}/owner/{entityId}",
            "params": {"type": "path type", "entity_id": "path entityId"},
        },
        "store_avatar": {
            "method": "POST",
            "path": "/rest/api/3/universal_avatar/type/{type}/owner/{entityId}",
            "params": {
                "type": "path type",
                "entity_id": "path entityId",
                "size": "query size",
                "x": "query x",
                "y": "query y",
            },
            "body": "application/octet-stream",
        },
        "delete_avatar": {
            "method": "DELETE",
            "path": "/rest/api/3/universal_avatar/type/{type}/owner/{owningObjectId}/avatar/{id}",
            "params": {
                "type": "path type",
                "owning_object_id": "path owningObjectId",
                "id": "path id",
            },
        },
        "get_avatar_image_by_type": {
            "method": "GET",
            "path": "/rest/api/3/universal_avatar/view/type/{type}",
            "params": {"type": "path type", "size": "query size", "format": "query format"},
        },
        "get_avatar_image_by_id": {
            "method": "GET",
            "path": "/rest/api/3/universal_avatar/view/type/{type}/avatar/{id}",
            "params": {
                "type": "path type",
                "id": "path id",
                "size": "query size",
                "format": "query format",
            },
        },
        "get_avatar_image_by_owner": {
            "method": "GET",
            "path": "/rest/api/3/universal_avatar/view/type/{type}/owner/{entityId}",
            "params": {
                "type": "path type",
                "entity_id": "path entityId",
                "size": "query size",
                "format": "query format",
            },
        },
        "remove_user": {
            "method": "DELETE",
            "path": "/rest/api/3/user",
            "params": {
                "account_id": "query accountId",
                "username": "query username",
                "key": "query key",
            },
        },
        "get_user": {
            "method": "GET",
            "path": "/rest/api/3/user",
            "params": {
                "account_id": "query accountId",
                "username": "query username",
                "key": "query key",
                "expand": "query expand",
            },
        },
        "create_user": {"method": "POST", "path": "/rest/api/3/user", "body": "application/json"},
        "find_bulk_assignable_users": {
            "method": "GET",
            "path": "/rest/api/3/user/assignable/multiProjectSearch",
            "params": {
                "project_keys": "query projectKeys",
                "query": "query query",
                "username": "query username",
                "account_id": "query accountId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "find_assignable_users": {
            "method": "GET",
            "path": "/rest/api/3/user/assignable/search",
            "params": {
                "query": "query query",
                "session_id": "query sessionId",
                "username": "query username",
                "account_id": "query accountId",
                "project": "query project",
                "issue_key": "query issueKey",
                "issue_id": "query issueId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "action_descriptor_id": "query actionDescriptorId",
                "recommend": "query recommend",
                "account_type": "query accountType",
                "app_type": "query appType",
            },
        },
        "bulk_get_users": {
            "method": "GET",
            "path": "/rest/api/3/user/bulk",
            "params": {
                "account_id": "query accountId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "username": "query username",
                "key": "query key",
            },
        },
        "bulk_get_users_migration": {
            "method": "GET",
            "path": "/rest/api/3/user/bulk/migration",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "username": "query username",
                "key": "query key",
            },
        },
        "reset_user_columns": {
            "method": "DELETE",
            "path": "/rest/api/3/user/columns",
            "params": {"account_id": "query accountId", "username": "query username"},
        },
        "get_user_default_columns": {
            "method": "GET",
            "path": "/rest/api/3/user/columns",
            "params": {"account_id": "query accountId", "username": "query username"},
        },
        "set_user_columns": {
            "method": "PUT",
            "path": "/rest/api/3/user/columns",
            "params": {"account_id": "query accountId"},
            "body": "multipart/form-data",
        },
        "get_user_email": {
            "method": "GET",
            "path": "/rest/api/3/user/email",
            "params": {"account_id": "query accountId"},
        },
        "get_user_email_bulk": {
            "method": "GET",
            "path": "/rest/api/3/user/email/bulk",
            "params": {"account_id": "query accountId"},
        },
        "get_user_groups": {
            "method": "GET",
            "path": "/rest/api/3/user/groups",
            "params": {
                "account_id": "query accountId",
                "username": "query username",
                "key": "query key",
            },
        },
        "find_users_with_all_permissions": {
            "method": "GET",
            "path": "/rest/api/3/user/permission/search",
            "params": {
                "permissions": "query permissions",
                "query": "query query",
                "username": "query username",
                "account_id": "query accountId",
                "issue_key": "query issueKey",
                "project_key": "query projectKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "find_users_for_picker": {
            "method": "GET",
            "path": "/rest/api/3/user/picker",
            "params": {
                "query": "query query",
                "max_results": "query maxResults",
                "show_avatar": "query showAvatar",
                "exclude": "query exclude",
                "exclude_account_ids": "query excludeAccountIds",
                "avatar_size": "query avatarSize",
                "exclude_connect_users": "query excludeConnectUsers",
            },
        },
        "get_user_property_keys": {
            "method": "GET",
            "path": "/rest/api/3/user/properties",
            "params": {
                "account_id": "query accountId",
                "user_key": "query userKey",
                "username": "query username",
            },
        },
        "delete_user_property": {
            "method": "DELETE",
            "path": "/rest/api/3/user/properties/{propertyKey}",
            "params": {
                "property_key": "path propertyKey",
                "account_id": "query accountId",
                "user_key": "query userKey",
                "username": "query username",
            },
        },
        "get_user_property": {
            "method": "GET",
            "path": "/rest/api/3/user/properties/{propertyKey}",
            "params": {
                "property_key": "path propertyKey",
                "account_id": "query accountId",
                "user_key": "query userKey",
                "username": "query username",
            },
        },
        "set_user_property": {
            "method": "PUT",
            "path": "/rest/api/3/user/properties/{propertyKey}",
            "params": {
                "property_key": "path propertyKey",
                "account_id": "query accountId",
                "user_key": "query userKey",
                "username": "query username",
            },
            "body": "application/json",
        },
        "find_users": {
            "method": "GET",
            "path": "/rest/api/3/user/search",
            "params": {
                "query": "query query",
                "username": "query username",
                "account_id": "query accountId",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "property": "query property",
            },
        },
        "find_users_by_query": {
            "method": "GET",
            "path": "/rest/api/3/user/search/query",
            "params": {
                "query": "query query",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "find_user_keys_by_query": {
            "method": "GET",
            "path": "/rest/api/3/user/search/query/key",
            "params": {
                "query": "query query",
                "start_at": "query startAt",
                "max_result": "query maxResult",
            },
        },
        "find_users_with_browse_permission": {
            "method": "GET",
            "path": "/rest/api/3/user/viewissue/search",
            "params": {
                "query": "query query",
                "username": "query username",
                "account_id": "query accountId",
                "issue_key": "query issueKey",
                "project_key": "query projectKey",
                "start_at": "query startAt",
                "max_results": "query maxResults",
            },
        },
        "get_all_users_default": {
            "method": "GET",
            "path": "/rest/api/3/users",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "expand": "query expand",
            },
        },
        "get_all_users": {
            "method": "GET",
            "path": "/rest/api/3/users/search",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "expand": "query expand",
            },
        },
        "create_version": {
            "method": "POST",
            "path": "/rest/api/3/version",
            "body": "application/json",
        },
        "delete_version": {
            "method": "DELETE",
            "path": "/rest/api/3/version/{id}",
            "params": {
                "id": "path id",
                "move_fix_issues_to": "query moveFixIssuesTo",
                "move_affected_issues_to": "query moveAffectedIssuesTo",
            },
        },
        "get_version": {
            "method": "GET",
            "path": "/rest/api/3/version/{id}",
            "params": {"id": "path id", "expand": "query expand"},
        },
        "update_version": {
            "method": "PUT",
            "path": "/rest/api/3/version/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "merge_versions": {
            "method": "PUT",
            "path": "/rest/api/3/version/{id}/mergeto/{moveIssuesTo}",
            "params": {"id": "path id", "move_issues_to": "path moveIssuesTo"},
        },
        "move_version": {
            "method": "POST",
            "path": "/rest/api/3/version/{id}/move",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_version_related_issues": {
            "method": "GET",
            "path": "/rest/api/3/version/{id}/relatedIssueCounts",
            "params": {"id": "path id"},
        },
        "get_related_work": {
            "method": "GET",
            "path": "/rest/api/3/version/{id}/relatedwork",
            "params": {"id": "path id"},
        },
        "create_related_work": {
            "method": "POST",
            "path": "/rest/api/3/version/{id}/relatedwork",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "update_related_work": {
            "method": "PUT",
            "path": "/rest/api/3/version/{id}/relatedwork",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_and_replace_version": {
            "method": "POST",
            "path": "/rest/api/3/version/{id}/removeAndSwap",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "get_version_unresolved_issues": {
            "method": "GET",
            "path": "/rest/api/3/version/{id}/unresolvedIssueCount",
            "params": {"id": "path id"},
        },
        "delete_related_work": {
            "method": "DELETE",
            "path": "/rest/api/3/version/{versionId}/relatedwork/{relatedWorkId}",
            "params": {"version_id": "path versionId", "related_work_id": "path relatedWorkId"},
        },
        "delete_webhook_by_id": {
            "method": "DELETE",
            "path": "/rest/api/3/webhook",
            "body": "application/json",
        },
        "get_dynamic_webhooks_for_app": {
            "method": "GET",
            "path": "/rest/api/3/webhook",
            "params": {"start_at": "query startAt", "max_results": "query maxResults"},
        },
        "register_dynamic_webhooks": {
            "method": "POST",
            "path": "/rest/api/3/webhook",
            "body": "application/json",
        },
        "get_failed_webhooks": {
            "method": "GET",
            "path": "/rest/api/3/webhook/failed",
            "params": {"max_results": "query maxResults", "after": "query after"},
        },
        "refresh_webhooks": {
            "method": "PUT",
            "path": "/rest/api/3/webhook/refresh",
            "body": "application/json",
        },
        "read_workflow_from_history": {
            "method": "POST",
            "path": "/rest/api/3/workflow/history",
            "body": "application/json",
        },
        "list_workflow_history": {
            "method": "POST",
            "path": "/rest/api/3/workflow/history/list",
            "params": {"expand": "query expand"},
            "body": "application/json",
        },
        "get_workflow_transition_rule_configurations": {
            "method": "GET",
            "path": "/rest/api/3/workflow/rule/config",
            "params": {
                "types": "query types",
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "keys": "query keys",
                "workflow_names": "query workflowNames",
                "with_tags": "query withTags",
                "expand": "query expand",
            },
        },
        "update_workflow_transition_rule_configurations": {
            "method": "PUT",
            "path": "/rest/api/3/workflow/rule/config",
            "body": "application/json",
        },
        "delete_workflow_transition_rule_configurations": {
            "method": "PUT",
            "path": "/rest/api/3/workflow/rule/config/delete",
            "body": "application/json",
        },
        "get_workflows_paginated": {
            "method": "GET",
            "path": "/rest/api/3/workflow/search",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "workflow_name": "query workflowName",
                "expand": "query expand",
                "query_string": "query queryString",
                "order_by": "query orderBy",
                "is_active": "query isActive",
            },
        },
        "delete_inactive_workflow": {
            "method": "DELETE",
            "path": "/rest/api/3/workflow/{entityId}",
            "params": {"entity_id": "path entityId"},
        },
        "get_workflow_project_issue_type_usages": {
            "method": "GET",
            "path": "/rest/api/3/workflow/{workflowId}/project/{projectId}/issueTypeUsages",
            "params": {
                "workflow_id": "path workflowId",
                "project_id": "path projectId",
                "next_page_token": "query nextPageToken",
                "max_results": "query maxResults",
            },
        },
        "get_project_usages_for_workflow": {
            "method": "GET",
            "path": "/rest/api/3/workflow/{workflowId}/projectUsages",
            "params": {
                "workflow_id": "path workflowId",
                "next_page_token": "query nextPageToken",
                "max_results": "query maxResults",
            },
        },
        "get_workflow_scheme_usages_for_workflow": {
            "method": "GET",
            "path": "/rest/api/3/workflow/{workflowId}/workflowSchemes",
            "params": {
                "workflow_id": "path workflowId",
                "next_page_token": "query nextPageToken",
                "max_results": "query maxResults",
            },
        },
        "read_workflows": {
            "method": "POST",
            "path": "/rest/api/3/workflows",
            "body": "application/json",
        },
        "workflow_capabilities": {
            "method": "GET",
            "path": "/rest/api/3/workflows/capabilities",
            "params": {
                "workflow_id": "query workflowId",
                "project_id": "query projectId",
                "issue_type_id": "query issueTypeId",
            },
        },
        "copy_workflow": {
            "method": "POST",
            "path": "/rest/api/3/workflows/copy",
            "body": "application/json",
        },
        "create_workflows": {
            "method": "POST",
            "path": "/rest/api/3/workflows/create",
            "body": "application/json",
        },
        "validate_create_workflows": {
            "method": "POST",
            "path": "/rest/api/3/workflows/create/validation",
            "body": "application/json",
        },
        "get_default_editor": {"method": "GET", "path": "/rest/api/3/workflows/defaultEditor"},
        "read_workflow_previews": {
            "method": "POST",
            "path": "/rest/api/3/workflows/preview",
            "body": "application/json",
        },
        "search_workflows": {
            "method": "GET",
            "path": "/rest/api/3/workflows/search",
            "params": {
                "start_at": "query startAt",
                "max_results": "query maxResults",
                "expand": "query expand",
                "query_string": "query queryString",
                "order_by": "query orderBy",
                "scope": "query scope",
                "is_active": "query isActive",
                "project_id": "query projectId",
            },
        },
        "update_workflows": {
            "method": "POST",
            "path": "/rest/api/3/workflows/update",
            "body": "application/json",
        },
        "validate_update_workflows": {
            "method": "POST",
            "path": "/rest/api/3/workflows/update/validation",
            "body": "application/json",
        },
        "get_all_workflow_schemes": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme",
            "params": {"start_at": "query startAt", "max_results": "query maxResults"},
        },
        "create_workflow_scheme": {
            "method": "POST",
            "path": "/rest/api/3/workflowscheme",
            "body": "application/json",
        },
        "get_workflow_scheme_project_associations": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme/project",
            "params": {"project_id": "query projectId"},
        },
        "assign_scheme_to_project": {
            "method": "PUT",
            "path": "/rest/api/3/workflowscheme/project",
            "body": "application/json",
        },
        "switch_workflow_scheme_for_project": {
            "method": "POST",
            "path": "/rest/api/3/workflowscheme/project/switch",
            "body": "application/json",
        },
        "read_workflow_schemes": {
            "method": "POST",
            "path": "/rest/api/3/workflowscheme/read",
            "body": "application/json",
        },
        "update_schemes": {
            "method": "POST",
            "path": "/rest/api/3/workflowscheme/update",
            "body": "application/json",
        },
        "get_required_workflow_scheme_mappings": {
            "method": "POST",
            "path": "/rest/api/3/workflowscheme/update/mappings",
            "body": "application/json",
        },
        "delete_workflow_scheme": {
            "method": "DELETE",
            "path": "/rest/api/3/workflowscheme/{id}",
            "params": {"id": "path id"},
        },
        "get_workflow_scheme": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme/{id}",
            "params": {"id": "path id", "return_draft_if_exists": "query returnDraftIfExists"},
        },
        "update_workflow_scheme": {
            "method": "PUT",
            "path": "/rest/api/3/workflowscheme/{id}",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "create_workflow_scheme_draft_from_parent": {
            "method": "POST",
            "path": "/rest/api/3/workflowscheme/{id}/createdraft",
            "params": {"id": "path id"},
        },
        "delete_default_workflow": {
            "method": "DELETE",
            "path": "/rest/api/3/workflowscheme/{id}/default",
            "params": {"id": "path id", "update_draft_if_needed": "query updateDraftIfNeeded"},
        },
        "get_default_workflow": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme/{id}/default",
            "params": {"id": "path id", "return_draft_if_exists": "query returnDraftIfExists"},
        },
        "update_default_workflow": {
            "method": "PUT",
            "path": "/rest/api/3/workflowscheme/{id}/default",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_workflow_scheme_draft": {
            "method": "DELETE",
            "path": "/rest/api/3/workflowscheme/{id}/draft",
            "params": {"id": "path id"},
        },
        "get_workflow_scheme_draft": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme/{id}/draft",
            "params": {"id": "path id"},
        },
        "update_workflow_scheme_draft": {
            "method": "PUT",
            "path": "/rest/api/3/workflowscheme/{id}/draft",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_draft_default_workflow": {
            "method": "DELETE",
            "path": "/rest/api/3/workflowscheme/{id}/draft/default",
            "params": {"id": "path id"},
        },
        "get_draft_default_workflow": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme/{id}/draft/default",
            "params": {"id": "path id"},
        },
        "update_draft_default_workflow": {
            "method": "PUT",
            "path": "/rest/api/3/workflowscheme/{id}/draft/default",
            "params": {"id": "path id"},
            "body": "application/json",
        },
        "delete_workflow_scheme_draft_issue_type": {
            "method": "DELETE",
            "path": "/rest/api/3/workflowscheme/{id}/draft/issuetype/{issueType}",
            "params": {"id": "path id", "issue_type": "path issueType"},
        },
        "get_workflow_scheme_draft_issue_type": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme/{id}/draft/issuetype/{issueType}",
            "params": {"id": "path id", "issue_type": "path issueType"},
        },
        "set_workflow_scheme_draft_issue_type": {
            "method": "PUT",
            "path": "/rest/api/3/workflowscheme/{id}/draft/issuetype/{issueType}",
            "params": {"id": "path id", "issue_type": "path issueType"},
            "body": "application/json",
        },
        "publish_draft_workflow_scheme": {
            "method": "POST",
            "path": "/rest/api/3/workflowscheme/{id}/draft/publish",
            "params": {"id": "path id", "validate_only": "query validateOnly"},
            "body": "application/json",
        },
        "delete_draft_workflow_mapping": {
            "method": "DELETE",
            "path": "/rest/api/3/workflowscheme/{id}/draft/workflow",
            "params": {"id": "path id", "workflow_name": "query workflowName"},
        },
        "get_draft_workflow": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme/{id}/draft/workflow",
            "params": {"id": "path id", "workflow_name": "query workflowName"},
        },
        "update_draft_workflow_mapping": {
            "method": "PUT",
            "path": "/rest/api/3/workflowscheme/{id}/draft/workflow",
            "params": {"id": "path id", "workflow_name": "query workflowName"},
            "body": "application/json",
        },
        "delete_workflow_scheme_issue_type": {
            "method": "DELETE",
            "path": "/rest/api/3/workflowscheme/{id}/issuetype/{issueType}",
            "params": {
                "id": "path id",
                "issue_type": "path issueType",
                "update_draft_if_needed": "query updateDraftIfNeeded",
            },
        },
        "get_workflow_scheme_issue_type": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme/{id}/issuetype/{issueType}",
            "params": {
                "id": "path id",
                "issue_type": "path issueType",
                "return_draft_if_exists": "query returnDraftIfExists",
            },
        },
        "set_workflow_scheme_issue_type": {
            "method": "PUT",
            "path": "/rest/api/3/workflowscheme/{id}/issuetype/{issueType}",
            "params": {"id": "path id", "issue_type": "path issueType"},
            "body": "application/json",
        },
        "delete_workflow_mapping": {
            "method": "DELETE",
            "path": "/rest/api/3/workflowscheme/{id}/workflow",
            "params": {
                "id": "path id",
                "workflow_name": "query workflowName",
                "update_draft_if_needed": "query updateDraftIfNeeded",
            },
        },
        "get_workflow": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme/{id}/workflow",
            "params": {
                "id": "path id",
                "workflow_name": "query workflowName",
                "return_draft_if_exists": "query returnDraftIfExists",
            },
        },
        "update_workflow_mapping": {
            "method": "PUT",
            "path": "/rest/api/3/workflowscheme/{id}/workflow",
            "params": {"id": "path id", "workflow_name": "query workflowName"},
            "body": "application/json",
        },
        "get_project_usages_for_workflow_scheme": {
            "method": "GET",
            "path": "/rest/api/3/workflowscheme/{workflowSchemeId}/projectUsages",
            "params": {
                "workflow_scheme_id": "path workflowSchemeId",
                "next_page_token": "query nextPageToken",
                "max_results": "query maxResults",
            },
        },
        "get_ids_of_worklogs_deleted_since": {
            "method": "GET",
            "path": "/rest/api/3/worklog/deleted",
            "params": {"since": "query since"},
        },
        "get_worklogs_for_ids": {
            "method": "POST",
            "path": "/rest/api/3/worklog/list",
            "params": {"expand": "query expand"},
            "body": "application/json",
        },
        "get_ids_of_worklogs_modified_since": {
            "method": "GET",
            "path": "/rest/api/3/worklog/updated",
            "params": {"since": "query since", "expand": "query expand"},
        },
        "addon_properties_resource_get_addon_properties_get": {
            "method": "GET",
            "path": "/rest/atlassian-connect/1/addons/{addonKey}/properties",
            "params": {"addon_key": "path addonKey"},
        },
        "addon_properties_resource_delete_addon_property_delete": {
            "method": "DELETE",
            "path": "/rest/atlassian-connect/1/addons/{addonKey}/properties/{propertyKey}",
            "params": {"addon_key": "path addonKey", "property_key": "path propertyKey"},
        },
        "addon_properties_resource_get_addon_property_get": {
            "method": "GET",
            "path": "/rest/atlassian-connect/1/addons/{addonKey}/properties/{propertyKey}",
            "params": {"addon_key": "path addonKey", "property_key": "path propertyKey"},
        },
        "addon_properties_resource_put_addon_property_put": {
            "method": "PUT",
            "path": "/rest/atlassian-connect/1/addons/{addonKey}/properties/{propertyKey}",
            "params": {"addon_key": "path addonKey", "property_key": "path propertyKey"},
            "body": "application/json",
        },
        "dynamic_modules_resource_remove_modules_delete": {
            "method": "DELETE",
            "path": "/rest/atlassian-connect/1/app/module/dynamic",
            "params": {"module_key": "query moduleKey"},
        },
        "dynamic_modules_resource_get_modules_get": {
            "method": "GET",
            "path": "/rest/atlassian-connect/1/app/module/dynamic",
        },
        "dynamic_modules_resource_register_modules_post": {
            "method": "POST",
            "path": "/rest/atlassian-connect/1/app/module/dynamic",
            "body": "application/json",
        },
        "app_issue_field_value_update_resource_update_issue_fields_put": {
            "method": "PUT",
            "path": "/rest/atlassian-connect/1/migration/field",
            "params": {"atlassian_transfer_id": "header Atlassian-Transfer-Id"},
            "body": "application/json",
        },
        "migration_resource_update_entity_properties_value_put": {
            "method": "PUT",
            "path": "/rest/atlassian-connect/1/migration/properties/{entityType}",
            "params": {
                "entity_type": "path entityType",
                "atlassian_transfer_id": "header Atlassian-Transfer-Id",
            },
            "body": "application/json",
        },
        "migration_resource_workflow_rule_search_post": {
            "method": "POST",
            "path": "/rest/atlassian-connect/1/migration/workflow/rule/search",
            "params": {"atlassian_transfer_id": "header Atlassian-Transfer-Id"},
            "body": "application/json",
        },
        "connect_to_forge_migration_fetch_task_resource_fetch_migration_task_get": {
            "method": "GET",
            "path": "/rest/atlassian-connect/1/migration/{connectKey}/{jiraIssueFieldsKey}/task",
            "params": {
                "connect_key": "path connectKey",
                "jira_issue_fields_key": "path jiraIssueFieldsKey",
            },
        },
        "connect_to_forge_migration_task_submission_resource_submit_task_post": {
            "method": "POST",
            "path": "/rest/atlassian-connect/1/migration/{connectKey}/{jiraIssueFieldsKey}/task",
            "params": {
                "connect_key": "path connectKey",
                "jira_issue_fields_key": "path jiraIssueFieldsKey",
                "retrigger_completed_migration": "query retriggerCompletedMigration",
            },
        },
        "service_registry_resource_services_get": {
            "method": "GET",
            "path": "/rest/atlassian-connect/1/service-registry",
            "params": {"service_ids": "query serviceIds"},
        },
        "get_forge_app_property_keys": {"method": "GET", "path": "/rest/forge/1/app/properties"},
        "delete_forge_app_property": {
            "method": "DELETE",
            "path": "/rest/forge/1/app/properties/{propertyKey}",
            "params": {"property_key": "path propertyKey"},
        },
        "get_forge_app_property": {
            "method": "GET",
            "path": "/rest/forge/1/app/properties/{propertyKey}",
            "params": {"property_key": "path propertyKey"},
        },
        "put_forge_app_property": {
            "method": "PUT",
            "path": "/rest/forge/1/app/properties/{propertyKey}",
            "params": {"property_key": "path propertyKey"},
            "body": "application/json",
        },
        "get_worklogs_by_issue_id_and_worklog_id": {
            "method": "POST",
            "path": "/rest/internal/api/latest/worklog/bulk",
            "body": "application/json",
        },
    }

    @capability()
    def start_batch(self, body: dict[str, Any]) -> Any:
        """Bulk start agent sessions (batch).

        `POST /rest/api/3/agents/bulk/invoke/batch`
        """
        raise NotImplementedError

    @capability()
    def start_uniform(self, body: dict[str, Any]) -> Any:
        """Bulk start agent sessions (uniform).

        `POST /rest/api/3/agents/bulk/invoke/uniform`
        """
        raise NotImplementedError

    @capability()
    def search_agent_sessions(self, body: dict[str, Any]) -> Any:
        """Search agent sessions on work items.

        `POST /rest/api/3/agents/sessions/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_banner(self) -> Any:
        """Get announcement banner configuration.

        `GET /rest/api/3/announcementBanner`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_banner(self, body: dict[str, Any]) -> Any:
        """Update announcement banner configuration.

        `PUT /rest/api/3/announcementBanner`
        """
        raise NotImplementedError

    @capability()
    def get_custom_fields_configurations(
        self,
        body: dict[str, Any],
        id: list[int] | None = None,
        field_context_id: list[int] | None = None,
        issue_id: int | None = None,
        project_key_or_id: str | None = None,
        issue_type_id: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Bulk get custom field configurations.

        `POST /rest/api/3/app/field/context/configuration/list`
        """
        raise NotImplementedError

    @capability()
    def update_multiple_custom_field_values(
        self,
        body: dict[str, Any],
        generate_changelog: bool | None = None,
        generate_app_events: bool | None = None,
    ) -> Any:
        """Update custom fields.

        `POST /rest/api/3/app/field/value`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_field_configuration(
        self,
        field_id_or_key: str,
        id: list[int] | None = None,
        field_context_id: list[int] | None = None,
        issue_id: int | None = None,
        project_key_or_id: str | None = None,
        issue_type_id: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get custom field configurations.

        `GET /rest/api/3/app/field/{fieldIdOrKey}/context/configuration`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_custom_field_configuration(self, field_id_or_key: str, body: dict[str, Any]) -> Any:
        """Update custom field configurations.

        `PUT /rest/api/3/app/field/{fieldIdOrKey}/context/configuration`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_custom_field_value(
        self,
        field_id_or_key: str,
        body: dict[str, Any],
        generate_changelog: bool | None = None,
        generate_app_events: bool | None = None,
    ) -> Any:
        """Update custom field value.

        `PUT /rest/api/3/app/field/{fieldIdOrKey}/value`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_application_property(
        self,
        key: str | None = None,
        permission_level: str | None = None,
        key_filter: str | None = None,
    ) -> Any:
        """Get application property.

        `GET /rest/api/3/application-properties`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_advanced_settings(self) -> Any:
        """Get advanced settings.

        `GET /rest/api/3/application-properties/advanced-settings`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_application_property(self, id: str, body: dict[str, Any]) -> Any:
        """Set application property.

        `PUT /rest/api/3/application-properties/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_application_roles(self) -> Any:
        """Get all application roles.

        `GET /rest/api/3/applicationrole`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_application_role(self, key: str) -> Any:
        """Get application role.

        `GET /rest/api/3/applicationrole/{key}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_content(self, id: str, redirect: bool | None = None) -> Any:
        """Get attachment content.

        `GET /rest/api/3/attachment/content/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_meta(self) -> Any:
        """Get Jira attachment settings.

        `GET /rest/api/3/attachment/meta`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment_thumbnail(
        self,
        id: str,
        redirect: bool | None = None,
        fallback_to_default: bool | None = None,
        width: int | None = None,
        height: int | None = None,
    ) -> Any:
        """Get attachment thumbnail.

        `GET /rest/api/3/attachment/thumbnail/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_attachment(self, id: str) -> Any:
        """Delete attachment.

        `DELETE /rest/api/3/attachment/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_attachment(self, id: str) -> Any:
        """Get attachment metadata.

        `GET /rest/api/3/attachment/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def expand_attachment_for_humans(self, id: str) -> Any:
        """Get all metadata for an expanded attachment.

        `GET /rest/api/3/attachment/{id}/expand/human`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def expand_attachment_for_machines(self, id: str) -> Any:
        """Get contents metadata for an expanded attachment.

        `GET /rest/api/3/attachment/{id}/expand/raw`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_audit_records(
        self,
        offset: int | None = None,
        limit: int | None = None,
        filter: str | None = None,
        from_: str | None = None,
        to: str | None = None,
    ) -> Any:
        """Get audit records. Deprecated.

        `GET /rest/api/3/auditing/record`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_system_avatars(self, type: str) -> Any:
        """Get system avatars by type.

        `GET /rest/api/3/avatar/{type}/system`
        """
        raise NotImplementedError

    @capability()
    def submit_bulk_delete(self, body: dict[str, Any]) -> Any:
        """Bulk delete issues.

        `POST /rest/api/3/bulk/issues/delete`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_bulk_editable_fields(
        self,
        issue_ids_or_keys: str,
        search_text: str | None = None,
        ending_before: str | None = None,
        starting_after: str | None = None,
    ) -> Any:
        """Get bulk editable fields.

        `GET /rest/api/3/bulk/issues/fields`
        """
        raise NotImplementedError

    @capability()
    def submit_bulk_edit(self, body: dict[str, Any]) -> Any:
        """Bulk edit issues.

        `POST /rest/api/3/bulk/issues/fields`
        """
        raise NotImplementedError

    @capability()
    def submit_bulk_move(self, body: dict[str, Any]) -> Any:
        """Bulk move issues.

        `POST /rest/api/3/bulk/issues/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_available_transitions(
        self,
        issue_ids_or_keys: str,
        ending_before: str | None = None,
        starting_after: str | None = None,
    ) -> Any:
        """Get available transitions.

        `GET /rest/api/3/bulk/issues/transition`
        """
        raise NotImplementedError

    @capability()
    def submit_bulk_transition(self, body: dict[str, Any]) -> Any:
        """Bulk transition issue statuses.

        `POST /rest/api/3/bulk/issues/transition`
        """
        raise NotImplementedError

    @capability()
    def submit_bulk_unwatch(self, body: dict[str, Any]) -> Any:
        """Bulk unwatch issues.

        `POST /rest/api/3/bulk/issues/unwatch`
        """
        raise NotImplementedError

    @capability()
    def submit_bulk_watch(self, body: dict[str, Any]) -> Any:
        """Bulk watch issues.

        `POST /rest/api/3/bulk/issues/watch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_bulk_operation_progress(self, task_id: str) -> Any:
        """Get bulk issue operation progress.

        `GET /rest/api/3/bulk/queue/{taskId}`
        """
        raise NotImplementedError

    @capability()
    def get_bulk_changelogs(self, body: dict[str, Any]) -> Any:
        """Bulk fetch changelogs.

        `POST /rest/api/3/changelog/bulkfetch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_user_data_classification_levels(
        self, status: list[str] | None = None, order_by: str | None = None
    ) -> Any:
        """Get all classification levels.

        `GET /rest/api/3/classification-levels`
        """
        raise NotImplementedError

    @capability()
    def get_comments_by_ids(self, body: dict[str, Any], expand: str | None = None) -> Any:
        """Get comments by IDs.

        `POST /rest/api/3/comment/list`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_comment_property_keys(self, comment_id: str) -> Any:
        """Get comment property keys.

        `GET /rest/api/3/comment/{commentId}/properties`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_comment_property(self, comment_id: str, property_key: str) -> Any:
        """Delete comment property.

        `DELETE /rest/api/3/comment/{commentId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_comment_property(self, comment_id: str, property_key: str) -> Any:
        """Get comment property.

        `GET /rest/api/3/comment/{commentId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_comment_property(self, comment_id: str, property_key: str, body: Any) -> Any:
        """Set comment property.

        `PUT /rest/api/3/comment/{commentId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_components_for_projects(
        self,
        project_ids_or_keys: list[str] | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
        order_by: str | None = None,
        query: str | None = None,
    ) -> Any:
        """Find components for projects.

        `GET /rest/api/3/component`
        """
        raise NotImplementedError

    @capability()
    def create_component(self, body: dict[str, Any]) -> Any:
        """Create component.

        `POST /rest/api/3/component`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_component(self, id: str, move_issues_to: str | None = None) -> Any:
        """Delete component.

        `DELETE /rest/api/3/component/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_component(self, id: str) -> Any:
        """Get component.

        `GET /rest/api/3/component/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_component(self, id: str, body: dict[str, Any]) -> Any:
        """Update component.

        `PUT /rest/api/3/component/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_component_related_issues(self, id: str) -> Any:
        """Get component issues count.

        `GET /rest/api/3/component/{id}/relatedIssueCounts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_field_association_schemes(
        self,
        project_id: list[int] | None = None,
        query: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get field schemes.

        `GET /rest/api/3/config/fieldschemes`
        """
        raise NotImplementedError

    @capability()
    def create_field_association_scheme(self, body: dict[str, Any]) -> Any:
        """Create field scheme.

        `POST /rest/api/3/config/fieldschemes`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_fields_associated_with_schemes(self, body: dict[str, Any]) -> Any:
        """Remove fields associated with field schemes.

        `DELETE /rest/api/3/config/fieldschemes/fields`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_fields_associated_with_schemes(self, body: dict[str, Any]) -> Any:
        """Update fields associated with field schemes.

        `PUT /rest/api/3/config/fieldschemes/fields`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_field_association_scheme_item_parameters(self, body: dict[str, Any]) -> Any:
        """Remove field parameters.

        `DELETE /rest/api/3/config/fieldschemes/fields/parameters`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_field_association_scheme_item_parameters(self, body: dict[str, Any]) -> Any:
        """Update field parameters.

        `PUT /rest/api/3/config/fieldschemes/fields/parameters`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_projects_with_field_schemes(
        self, project_id: list[int], start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get projects with field schemes.

        `GET /rest/api/3/config/fieldschemes/projects`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def associate_projects_to_field_association_schemes(self, body: dict[str, Any]) -> Any:
        """Associate projects to field schemes.

        `PUT /rest/api/3/config/fieldschemes/projects`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_field_association_scheme(self, id: int) -> Any:
        """Delete a field scheme.

        `DELETE /rest/api/3/config/fieldschemes/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_field_association_scheme_by_id(self, id: int) -> Any:
        """Get field scheme.

        `GET /rest/api/3/config/fieldschemes/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_field_association_scheme(self, id: int, body: dict[str, Any]) -> Any:
        """Update field scheme.

        `PUT /rest/api/3/config/fieldschemes/{id}`
        """
        raise NotImplementedError

    @capability()
    def clone_field_association_scheme(self, id: int, body: dict[str, Any]) -> Any:
        """Clone field scheme.

        `POST /rest/api/3/config/fieldschemes/{id}/clone`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_field_association_scheme_fields(
        self,
        id: int,
        start_at: int | None = None,
        max_results: int | None = None,
        field_id: list[str] | None = None,
    ) -> Any:
        """Search field scheme fields.

        `GET /rest/api/3/config/fieldschemes/{id}/fields`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_field_association_scheme_item_parameters(self, id: int, field_id: str) -> Any:
        """Get field parameters.

        `GET /rest/api/3/config/fieldschemes/{id}/fields/{fieldId}/parameters`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_field_association_scheme_projects(
        self,
        id: int,
        start_at: int | None = None,
        max_results: int | None = None,
        project_id: list[int] | None = None,
        query: str | None = None,
    ) -> Any:
        """Search field scheme projects.

        `GET /rest/api/3/config/fieldschemes/{id}/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_configuration(self) -> Any:
        """Get global settings.

        `GET /rest/api/3/configuration`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_selected_time_tracking_implementation(self) -> Any:
        """Get selected time tracking provider.

        `GET /rest/api/3/configuration/timetracking`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def select_time_tracking_implementation(self, body: dict[str, Any]) -> Any:
        """Select time tracking provider.

        `PUT /rest/api/3/configuration/timetracking`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_available_time_tracking_implementations(self) -> Any:
        """Get all time tracking providers.

        `GET /rest/api/3/configuration/timetracking/list`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_shared_time_tracking_configuration(self) -> Any:
        """Get time tracking settings.

        `GET /rest/api/3/configuration/timetracking/options`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_shared_time_tracking_configuration(self, body: dict[str, Any]) -> Any:
        """Set time tracking settings.

        `PUT /rest/api/3/configuration/timetracking/options`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_custom_field_option(self, id: str) -> Any:
        """Get custom field option.

        `GET /rest/api/3/customFieldOption/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_dashboards(
        self, filter: str | None = None, start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get all dashboards.

        `GET /rest/api/3/dashboard`
        """
        raise NotImplementedError

    @capability()
    def create_dashboard(
        self, body: dict[str, Any], extend_admin_permissions: bool | None = None
    ) -> Any:
        """Create dashboard.

        `POST /rest/api/3/dashboard`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def bulk_edit_dashboards(self, body: dict[str, Any]) -> Any:
        """Bulk edit dashboards.

        `PUT /rest/api/3/dashboard/bulk/edit`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_available_dashboard_gadgets(self) -> Any:
        """Get available gadgets.

        `GET /rest/api/3/dashboard/gadgets`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_dashboards_paginated(
        self,
        dashboard_name: str | None = None,
        account_id: str | None = None,
        owner: str | None = None,
        groupname: str | None = None,
        group_id: str | None = None,
        project_id: int | None = None,
        order_by: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
        status: str | None = None,
        expand: str | None = None,
    ) -> Any:
        """Search for dashboards.

        `GET /rest/api/3/dashboard/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_gadgets(
        self,
        dashboard_id: int,
        module_key: list[str] | None = None,
        uri: list[str] | None = None,
        gadget_id: list[int] | None = None,
    ) -> Any:
        """Get gadgets.

        `GET /rest/api/3/dashboard/{dashboardId}/gadget`
        """
        raise NotImplementedError

    @capability()
    def add_gadget(self, dashboard_id: int, body: dict[str, Any]) -> Any:
        """Add gadget to dashboard.

        `POST /rest/api/3/dashboard/{dashboardId}/gadget`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_gadget(self, dashboard_id: int, gadget_id: int) -> Any:
        """Remove gadget from dashboard.

        `DELETE /rest/api/3/dashboard/{dashboardId}/gadget/{gadgetId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_gadget(self, dashboard_id: int, gadget_id: int, body: dict[str, Any]) -> Any:
        """Update gadget on dashboard.

        `PUT /rest/api/3/dashboard/{dashboardId}/gadget/{gadgetId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_dashboard_item_property_keys(self, dashboard_id: str, item_id: str) -> Any:
        """Get dashboard item property keys.

        `GET /rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_dashboard_item_property(
        self, dashboard_id: str, item_id: str, property_key: str
    ) -> Any:
        """Delete dashboard item property.

        `DELETE /rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_dashboard_item_property(
        self, dashboard_id: str, item_id: str, property_key: str
    ) -> Any:
        """Get dashboard item property.

        `GET /rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_dashboard_item_property(
        self, dashboard_id: str, item_id: str, property_key: str, body: Any
    ) -> Any:
        """Set dashboard item property.

        `PUT /rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_dashboard(self, id: str) -> Any:
        """Delete dashboard.

        `DELETE /rest/api/3/dashboard/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_dashboard(self, id: str) -> Any:
        """Get dashboard.

        `GET /rest/api/3/dashboard/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_dashboard(
        self, id: str, body: dict[str, Any], extend_admin_permissions: bool | None = None
    ) -> Any:
        """Update dashboard.

        `PUT /rest/api/3/dashboard/{id}`
        """
        raise NotImplementedError

    @capability()
    def copy_dashboard(
        self, id: str, body: dict[str, Any], extend_admin_permissions: bool | None = None
    ) -> Any:
        """Copy dashboard.

        `POST /rest/api/3/dashboard/{id}/copy`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_policy(self) -> Any:
        """Get data policy for the workspace.

        `GET /rest/api/3/data-policy`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_policies(self, ids: str | None = None) -> Any:
        """Get data policy for projects.

        `GET /rest/api/3/data-policy/project`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_events(self) -> Any:
        """Get events.

        `GET /rest/api/3/events`
        """
        raise NotImplementedError

    @capability()
    def analyse_expression(self, body: dict[str, Any], check: str | None = None) -> Any:
        """Analyse Jira expression.

        `POST /rest/api/3/expression/analyse`
        """
        raise NotImplementedError

    @capability()
    def evaluate_jira_expression(self, body: dict[str, Any], expand: str | None = None) -> Any:
        """Currently being removed. Evaluate Jira expression. Deprecated.

        `POST /rest/api/3/expression/eval`
        """
        raise NotImplementedError

    @capability()
    def evaluate_jsis_jira_expression(self, body: dict[str, Any], expand: str | None = None) -> Any:
        """Evaluate Jira expression using enhanced search API.

        `POST /rest/api/3/expression/evaluate`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_fields(self) -> Any:
        """Get fields.

        `GET /rest/api/3/field`
        """
        raise NotImplementedError

    @capability()
    def create_custom_field(self, body: dict[str, Any]) -> Any:
        """Create custom field.

        `POST /rest/api/3/field`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_associations(self, body: dict[str, Any]) -> Any:
        """Remove associations.

        `DELETE /rest/api/3/field/association`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def create_associations(self, body: dict[str, Any]) -> Any:
        """Create associations.

        `PUT /rest/api/3/field/association`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_fields_paginated(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        type: list[str] | None = None,
        id: list[str] | None = None,
        query: str | None = None,
        order_by: str | None = None,
        expand: str | None = None,
        project_ids: list[int] | None = None,
    ) -> Any:
        """Get fields paginated.

        `GET /rest/api/3/field/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_trashed_fields_paginated(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        id: list[str] | None = None,
        query: str | None = None,
        expand: str | None = None,
        order_by: str | None = None,
    ) -> Any:
        """Get fields in trash paginated.

        `GET /rest/api/3/field/search/trashed`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_custom_field(self, field_id: str, body: dict[str, Any]) -> Any:
        """Update custom field.

        `PUT /rest/api/3/field/{fieldId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_field_project_associations(
        self, field_id: str, start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get field project associations.

        `GET /rest/api/3/field/{fieldId}/association/project`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_contexts_for_field(
        self,
        field_id: str,
        is_any_issue_type: bool | None = None,
        is_global_context: bool | None = None,
        context_id: list[int] | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get custom field contexts.

        `GET /rest/api/3/field/{fieldId}/context`
        """
        raise NotImplementedError

    @capability()
    def create_custom_field_context(self, field_id: str, body: dict[str, Any]) -> Any:
        """Create custom field context.

        `POST /rest/api/3/field/{fieldId}/context`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_default_values(
        self,
        field_id: str,
        context_id: list[int] | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get custom field contexts default values. Deprecated.

        `GET /rest/api/3/field/{fieldId}/context/defaultValue`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_default_values(self, field_id: str, body: dict[str, Any]) -> Any:
        """Set custom field contexts default values. Deprecated.

        `PUT /rest/api/3/field/{fieldId}/context/defaultValue`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_context_default_values(
        self,
        field_id: str,
        context_id: list[int] | None = None,
        issue_type_id: list[str] | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get default values for a custom field grouped by context and issue type.

        `GET /rest/api/3/field/{fieldId}/context/defaultValues`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_context_default_values(self, field_id: str, body: dict[str, Any]) -> Any:
        """Set default values for a custom field by context and issue type.

        `PUT /rest/api/3/field/{fieldId}/context/defaultValues`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_type_mappings_for_contexts(
        self,
        field_id: str,
        context_id: list[int] | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get issue types for custom field context.

        `GET /rest/api/3/field/{fieldId}/context/issuetypemapping`
        """
        raise NotImplementedError

    @capability()
    def get_custom_field_contexts_for_projects_and_issue_types(
        self,
        field_id: str,
        body: dict[str, Any],
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get custom field contexts for projects and issue types.

        `POST /rest/api/3/field/{fieldId}/context/mapping`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_context_mapping(
        self,
        field_id: str,
        context_id: list[int] | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get project mappings for custom field context.

        `GET /rest/api/3/field/{fieldId}/context/projectmapping`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_custom_field_context(self, field_id: str, context_id: int) -> Any:
        """Delete custom field context.

        `DELETE /rest/api/3/field/{fieldId}/context/{contextId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_custom_field_context(
        self, field_id: str, context_id: int, body: dict[str, Any]
    ) -> Any:
        """Update custom field context.

        `PUT /rest/api/3/field/{fieldId}/context/{contextId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def add_issue_types_to_context(
        self, field_id: str, context_id: int, body: dict[str, Any]
    ) -> Any:
        """Add issue types to context.

        `PUT /rest/api/3/field/{fieldId}/context/{contextId}/issuetype`
        """
        raise NotImplementedError

    @capability()
    def remove_issue_types_from_context(
        self, field_id: str, context_id: int, body: dict[str, Any]
    ) -> Any:
        """Remove issue types from context.

        `POST /rest/api/3/field/{fieldId}/context/{contextId}/issuetype/remove`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_options_for_context(
        self,
        field_id: str,
        context_id: int,
        option_id: int | None = None,
        query: str | None = None,
        only_options: bool | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get custom field options (context).

        `GET /rest/api/3/field/{fieldId}/context/{contextId}/option`
        """
        raise NotImplementedError

    @capability()
    def create_custom_field_option(
        self, field_id: str, context_id: int, body: dict[str, Any]
    ) -> Any:
        """Create custom field options (context).

        `POST /rest/api/3/field/{fieldId}/context/{contextId}/option`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_custom_field_option(
        self, field_id: str, context_id: int, body: dict[str, Any]
    ) -> Any:
        """Update custom field options (context).

        `PUT /rest/api/3/field/{fieldId}/context/{contextId}/option`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def reorder_custom_field_options(
        self, field_id: str, context_id: int, body: dict[str, Any]
    ) -> Any:
        """Reorder custom field options (context).

        `PUT /rest/api/3/field/{fieldId}/context/{contextId}/option/move`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_custom_field_option(self, field_id: str, context_id: int, option_id: int) -> Any:
        """Delete custom field options (context).

        `DELETE /rest/api/3/field/{fieldId}/context/{contextId}/option/{optionId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def replace_custom_field_option(
        self,
        field_id: str,
        context_id: int,
        option_id: int,
        replace_with: int | None = None,
        jql: str | None = None,
    ) -> Any:
        """Replace custom field options.

        `DELETE /rest/api/3/field/{fieldId}/context/{contextId}/option/{optionId}/issue`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def assign_projects_to_custom_field_context(
        self, field_id: str, context_id: int, body: dict[str, Any]
    ) -> Any:
        """Assign custom field context to projects.

        `PUT /rest/api/3/field/{fieldId}/context/{contextId}/project`
        """
        raise NotImplementedError

    @capability()
    def remove_custom_field_context_from_projects(
        self, field_id: str, context_id: int, body: dict[str, Any]
    ) -> Any:
        """Remove custom field context from projects.

        `POST /rest/api/3/field/{fieldId}/context/{contextId}/project/remove`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_contexts_for_field_deprecated(
        self, field_id: str, start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get contexts for a field. Deprecated.

        `GET /rest/api/3/field/{fieldId}/contexts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_screens_for_field(
        self,
        field_id: str,
        start_at: int | None = None,
        max_results: int | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get screens for a field.

        `GET /rest/api/3/field/{fieldId}/screens`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_issue_field_options(
        self, field_key: str, start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get all issue field options.

        `GET /rest/api/3/field/{fieldKey}/option`
        """
        raise NotImplementedError

    @capability()
    def create_issue_field_option(self, field_key: str, body: dict[str, Any]) -> Any:
        """Create issue field option.

        `POST /rest/api/3/field/{fieldKey}/option`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_selectable_issue_field_options(
        self,
        field_key: str,
        start_at: int | None = None,
        max_results: int | None = None,
        project_id: int | None = None,
    ) -> Any:
        """Get selectable issue field options.

        `GET /rest/api/3/field/{fieldKey}/option/suggestions/edit`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_visible_issue_field_options(
        self,
        field_key: str,
        start_at: int | None = None,
        max_results: int | None = None,
        project_id: int | None = None,
    ) -> Any:
        """Get visible issue field options.

        `GET /rest/api/3/field/{fieldKey}/option/suggestions/search`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_issue_field_option(self, field_key: str, option_id: int) -> Any:
        """Delete issue field option.

        `DELETE /rest/api/3/field/{fieldKey}/option/{optionId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_field_option(self, field_key: str, option_id: int) -> Any:
        """Get issue field option.

        `GET /rest/api/3/field/{fieldKey}/option/{optionId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_issue_field_option(
        self, field_key: str, option_id: int, body: dict[str, Any]
    ) -> Any:
        """Update issue field option.

        `PUT /rest/api/3/field/{fieldKey}/option/{optionId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def replace_issue_field_option(
        self,
        field_key: str,
        option_id: int,
        replace_with: int | None = None,
        jql: str | None = None,
        override_screen_security: bool | None = None,
        override_editable_flag: bool | None = None,
    ) -> Any:
        """Replace issue field option.

        `DELETE /rest/api/3/field/{fieldKey}/option/{optionId}/issue`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_custom_field(self, id: str) -> Any:
        """Delete custom field.

        `DELETE /rest/api/3/field/{id}`
        """
        raise NotImplementedError

    @capability()
    def restore_custom_field(self, id: str) -> Any:
        """Restore custom field from trash.

        `POST /rest/api/3/field/{id}/restore`
        """
        raise NotImplementedError

    @capability()
    def trash_custom_field(self, id: str) -> Any:
        """Move custom field to trash.

        `POST /rest/api/3/field/{id}/trash`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_field_configurations(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        id: list[int] | None = None,
        is_default: bool | None = None,
        query: str | None = None,
    ) -> Any:
        """Get all field configurations. Deprecated.

        `GET /rest/api/3/fieldconfiguration`
        """
        raise NotImplementedError

    @capability()
    def create_field_configuration(self, body: dict[str, Any]) -> Any:
        """Create field configuration. Deprecated.

        `POST /rest/api/3/fieldconfiguration`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_field_configuration(self, id: int) -> Any:
        """Delete field configuration. Deprecated.

        `DELETE /rest/api/3/fieldconfiguration/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_field_configuration(self, id: int, body: dict[str, Any]) -> Any:
        """Update field configuration. Deprecated.

        `PUT /rest/api/3/fieldconfiguration/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_field_configuration_items(
        self, id: int, start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get field configuration items. Deprecated.

        `GET /rest/api/3/fieldconfiguration/{id}/fields`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_field_configuration_items(self, id: int, body: dict[str, Any]) -> Any:
        """Update field configuration items. Deprecated.

        `PUT /rest/api/3/fieldconfiguration/{id}/fields`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_field_configuration_schemes(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        id: list[int] | None = None,
    ) -> Any:
        """Get all field configuration schemes. Deprecated.

        `GET /rest/api/3/fieldconfigurationscheme`
        """
        raise NotImplementedError

    @capability()
    def create_field_configuration_scheme(self, body: dict[str, Any]) -> Any:
        """Create field configuration scheme. Deprecated.

        `POST /rest/api/3/fieldconfigurationscheme`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_field_configuration_scheme_mappings(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        field_configuration_scheme_id: list[int] | None = None,
    ) -> Any:
        """Get field configuration issue type items. Deprecated.

        `GET /rest/api/3/fieldconfigurationscheme/mapping`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_field_configuration_scheme_project_mapping(
        self, project_id: list[int], start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get field configuration schemes for projects. Deprecated.

        `GET /rest/api/3/fieldconfigurationscheme/project`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def assign_field_configuration_scheme_to_project(self, body: dict[str, Any]) -> Any:
        """Assign field configuration scheme to project. Deprecated.

        `PUT /rest/api/3/fieldconfigurationscheme/project`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_field_configuration_scheme(self, id: int) -> Any:
        """Delete field configuration scheme. Deprecated.

        `DELETE /rest/api/3/fieldconfigurationscheme/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_field_configuration_scheme(self, id: int, body: dict[str, Any]) -> Any:
        """Update field configuration scheme. Deprecated.

        `PUT /rest/api/3/fieldconfigurationscheme/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_field_configuration_scheme_mapping(self, id: int, body: dict[str, Any]) -> Any:
        """Assign issue types to field configurations. Deprecated.

        `PUT /rest/api/3/fieldconfigurationscheme/{id}/mapping`
        """
        raise NotImplementedError

    @capability()
    def remove_issue_types_from_global_field_configuration_scheme(
        self, id: int, body: dict[str, Any]
    ) -> Any:
        """Remove issue types from field configuration scheme. Deprecated.

        `POST /rest/api/3/fieldconfigurationscheme/{id}/mapping/delete`
        """
        raise NotImplementedError

    @capability()
    def create_filter(
        self,
        body: dict[str, Any],
        expand: str | None = None,
        override_share_permissions: bool | None = None,
    ) -> Any:
        """Create filter.

        `POST /rest/api/3/filter`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_default_share_scope(self) -> Any:
        """Get default share scope.

        `GET /rest/api/3/filter/defaultShareScope`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_default_share_scope(self, body: dict[str, Any]) -> Any:
        """Set default share scope.

        `PUT /rest/api/3/filter/defaultShareScope`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_favourite_filters(self, expand: str | None = None) -> Any:
        """Get favorite filters.

        `GET /rest/api/3/filter/favourite`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_my_filters(
        self, expand: str | None = None, include_favourites: bool | None = None
    ) -> Any:
        """Get my filters.

        `GET /rest/api/3/filter/my`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_filters_paginated(
        self,
        filter_name: str | None = None,
        account_id: str | None = None,
        owner: str | None = None,
        groupname: str | None = None,
        group_id: str | None = None,
        project_id: int | None = None,
        id: list[int] | None = None,
        order_by: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
        expand: str | None = None,
        override_share_permissions: bool | None = None,
        is_substring_match: bool | None = None,
    ) -> Any:
        """Search for filters.

        `GET /rest/api/3/filter/search`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_filter(self, id: int) -> Any:
        """Delete filter.

        `DELETE /rest/api/3/filter/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_filter(
        self, id: int, expand: str | None = None, override_share_permissions: bool | None = None
    ) -> Any:
        """Get filter.

        `GET /rest/api/3/filter/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_filter(
        self,
        id: int,
        body: dict[str, Any],
        expand: str | None = None,
        override_share_permissions: bool | None = None,
    ) -> Any:
        """Update filter.

        `PUT /rest/api/3/filter/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def reset_columns(self, id: int) -> Any:
        """Reset columns.

        `DELETE /rest/api/3/filter/{id}/columns`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_columns(self, id: int) -> Any:
        """Get columns.

        `GET /rest/api/3/filter/{id}/columns`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_columns(self, id: int, body: dict[str, Any]) -> Any:
        """Set columns.

        `PUT /rest/api/3/filter/{id}/columns`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_favourite_for_filter(self, id: int, expand: str | None = None) -> Any:
        """Remove filter as favorite.

        `DELETE /rest/api/3/filter/{id}/favourite`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_favourite_for_filter(self, id: int, expand: str | None = None) -> Any:
        """Add filter as favorite.

        `PUT /rest/api/3/filter/{id}/favourite`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def change_filter_owner(self, id: int, body: dict[str, Any]) -> Any:
        """Change filter owner.

        `PUT /rest/api/3/filter/{id}/owner`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_share_permissions(self, id: int) -> Any:
        """Get share permissions.

        `GET /rest/api/3/filter/{id}/permission`
        """
        raise NotImplementedError

    @capability()
    def add_share_permission(self, id: int, body: dict[str, Any]) -> Any:
        """Add share permission.

        `POST /rest/api/3/filter/{id}/permission`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_share_permission(self, id: int, permission_id: int) -> Any:
        """Delete share permission.

        `DELETE /rest/api/3/filter/{id}/permission/{permissionId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_share_permission(self, id: int, permission_id: int) -> Any:
        """Get share permission.

        `GET /rest/api/3/filter/{id}/permission/{permissionId}`
        """
        raise NotImplementedError

    @capability()
    def bulk_pin_unpin_projects_async(self, body: dict[str, Any]) -> Any:
        """Bulk pin or unpin issue panel to projects.

        `POST /rest/api/3/forge/panel/action/bulk/async`
        """
        raise NotImplementedError

    @capability()
    def get_bulk_pin_status(self, body: dict[str, Any]) -> Any:
        """Get issue panel pin status for projects.

        `POST /rest/api/3/forge/panel/action/bulk/status`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_group(
        self,
        groupname: str | None = None,
        group_id: str | None = None,
        swap_group: str | None = None,
        swap_group_id: str | None = None,
    ) -> Any:
        """Remove group.

        `DELETE /rest/api/3/group`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_group(
        self, groupname: str | None = None, group_id: str | None = None, expand: str | None = None
    ) -> Any:
        """Get group. Deprecated.

        `GET /rest/api/3/group`
        """
        raise NotImplementedError

    @capability()
    def create_group(self, body: dict[str, Any]) -> Any:
        """Create group.

        `POST /rest/api/3/group`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def bulk_get_groups(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        group_id: list[str] | None = None,
        group_name: list[str] | None = None,
        access_type: str | None = None,
        application_key: str | None = None,
    ) -> Any:
        """Bulk get groups.

        `GET /rest/api/3/group/bulk`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_users_from_group(
        self,
        groupname: str | None = None,
        group_id: str | None = None,
        include_inactive_users: bool | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get users from group.

        `GET /rest/api/3/group/member`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_user_from_group(
        self,
        account_id: str,
        groupname: str | None = None,
        group_id: str | None = None,
        username: str | None = None,
    ) -> Any:
        """Remove user from group.

        `DELETE /rest/api/3/group/user`
        """
        raise NotImplementedError

    @capability()
    def add_user_to_group(
        self, body: dict[str, Any], groupname: str | None = None, group_id: str | None = None
    ) -> Any:
        """Add user to group.

        `POST /rest/api/3/group/user`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_groups(
        self,
        account_id: str | None = None,
        query: str | None = None,
        exclude: list[str] | None = None,
        exclude_id: list[str] | None = None,
        max_results: int | None = None,
        case_insensitive: bool | None = None,
        user_name: str | None = None,
    ) -> Any:
        """Find groups.

        `GET /rest/api/3/groups/picker`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_users_and_groups(
        self,
        query: str,
        max_results: int | None = None,
        show_avatar: bool | None = None,
        field_id: str | None = None,
        project_id: list[str] | None = None,
        issue_type_id: list[str] | None = None,
        avatar_size: str | None = None,
        case_insensitive: bool | None = None,
        exclude_connect_addons: bool | None = None,
        include_ai_agents: bool | None = None,
    ) -> Any:
        """Find users and groups.

        `GET /rest/api/3/groupuserpicker`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_license(self) -> Any:
        """Get license.

        `GET /rest/api/3/instance/license`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_audit_entries(
        self,
        user_account_id: str | None = None,
        next_page_token: str | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get invalid JQL searches.

        `GET /rest/api/3/invalid-jqls-access-log`
        """
        raise NotImplementedError

    @capability()
    def create_issue(
        self,
        body: dict[str, Any],
        update_history: bool | None = None,
        prefer_field_associated_errors: bool | None = None,
    ) -> Any:
        """Create issue.

        `POST /rest/api/3/issue`
        """
        raise NotImplementedError

    @capability()
    def archive_issues_async(self, body: dict[str, Any]) -> Any:
        """Archive issue(s) by JQL.

        `POST /rest/api/3/issue/archive`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def archive_issues(self, body: dict[str, Any]) -> Any:
        """Archive issue(s) by issue ID/key.

        `PUT /rest/api/3/issue/archive`
        """
        raise NotImplementedError

    @capability()
    def create_issues(self, body: dict[str, Any]) -> Any:
        """Bulk create issue.

        `POST /rest/api/3/issue/bulk`
        """
        raise NotImplementedError

    @capability()
    def bulk_fetch_issues(self, body: dict[str, Any]) -> Any:
        """Bulk fetch issues.

        `POST /rest/api/3/issue/bulkfetch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_create_issue_meta(
        self,
        project_ids: list[str] | None = None,
        project_keys: list[str] | None = None,
        issuetype_ids: list[str] | None = None,
        issuetype_names: list[str] | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get create issue metadata. Deprecated.

        `GET /rest/api/3/issue/createmeta`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_create_issue_meta_issue_types(
        self, project_id_or_key: str, start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get create metadata issue types for a project.

        `GET /rest/api/3/issue/createmeta/{projectIdOrKey}/issuetypes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_create_issue_meta_issue_type_id(
        self,
        project_id_or_key: str,
        issue_type_id: str,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get create field metadata for a project and issue type id.

        `GET /rest/api/3/issue/createmeta/{projectIdOrKey}/issuetypes/{issueTypeId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_adf_limit_report(
        self, is_returning_keys: bool | None = None, field_type: list[str] | None = None
    ) -> Any:
        """Get issue adf limit report.

        `GET /rest/api/3/issue/limit/adf/report`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_limit_report(self, is_returning_keys: bool | None = None) -> Any:
        """Get issue limit report.

        `GET /rest/api/3/issue/limit/report`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_picker_resource(
        self,
        query: str | None = None,
        current_jql: str | None = None,
        current_issue_key: str | None = None,
        current_project_id: str | None = None,
        show_sub_tasks: bool | None = None,
        show_sub_task_parent: bool | None = None,
    ) -> Any:
        """Get issue picker suggestions.

        `GET /rest/api/3/issue/picker`
        """
        raise NotImplementedError

    @capability()
    def bulk_set_issues_properties_list(self, body: dict[str, Any]) -> Any:
        """Bulk set issues properties by list.

        `POST /rest/api/3/issue/properties`
        """
        raise NotImplementedError

    @capability()
    def bulk_set_issue_properties_by_issue(self, body: dict[str, Any]) -> Any:
        """Bulk set issue properties by issue.

        `POST /rest/api/3/issue/properties/multi`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def bulk_delete_issue_property(self, property_key: str, body: dict[str, Any]) -> Any:
        """Bulk delete issue property.

        `DELETE /rest/api/3/issue/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def bulk_set_issue_property(self, property_key: str, body: dict[str, Any]) -> Any:
        """Bulk set issue property.

        `PUT /rest/api/3/issue/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def unarchive_issues(self, body: dict[str, Any]) -> Any:
        """Unarchive issue(s) by issue keys/ID.

        `PUT /rest/api/3/issue/unarchive`
        """
        raise NotImplementedError

    @capability()
    def get_is_watching_issue_bulk(self, body: dict[str, Any]) -> Any:
        """Get is watching issue bulk.

        `POST /rest/api/3/issue/watching`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_issue(self, issue_id_or_key: str, delete_subtasks: str | None = None) -> Any:
        """Delete issue.

        `DELETE /rest/api/3/issue/{issueIdOrKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue(
        self,
        issue_id_or_key: str,
        fields: list[str] | None = None,
        fields_by_keys: bool | None = None,
        expand: str | None = None,
        properties: list[str] | None = None,
        update_history: bool | None = None,
        fail_fast: bool | None = None,
    ) -> Any:
        """Get issue.

        `GET /rest/api/3/issue/{issueIdOrKey}`
        """
        raise NotImplementedError

    @capability()
    def edit_issue(
        self,
        issue_id_or_key: str,
        body: dict[str, Any],
        notify_users: bool | None = None,
        override_screen_security: bool | None = None,
        override_editable_flag: bool | None = None,
        return_issue: bool | None = None,
        expand: str | None = None,
    ) -> Any:
        """Edit issue.

        `PUT /rest/api/3/issue/{issueIdOrKey}`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_repositories(
        self,
        issue_id_or_key: str,
        conversation_id: str,
        repository_search: str | None = None,
        selected_repository_id: str | None = None,
    ) -> Any:
        """Get agent session repositories.

        `GET /rest/api/3/issue/{issueIdOrKey}/agents/sessions/{conversationId}/repositories`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def assign_issue(self, issue_id_or_key: str, body: dict[str, Any]) -> Any:
        """Assign issue.

        `PUT /rest/api/3/issue/{issueIdOrKey}/assignee`
        """
        raise NotImplementedError

    @capability()
    def add_attachment(self, issue_id_or_key: str, body: dict[str, Any]) -> Any:
        """Add attachment.

        `POST /rest/api/3/issue/{issueIdOrKey}/attachments`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_change_logs(
        self, issue_id_or_key: str, start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get changelogs.

        `GET /rest/api/3/issue/{issueIdOrKey}/changelog`
        """
        raise NotImplementedError

    @capability()
    def get_change_logs_by_ids(self, issue_id_or_key: str, body: dict[str, Any]) -> Any:
        """Get changelogs by IDs.

        `POST /rest/api/3/issue/{issueIdOrKey}/changelog/list`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_comments(
        self,
        issue_id_or_key: str,
        start_at: int | None = None,
        max_results: int | None = None,
        order_by: str | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get comments.

        `GET /rest/api/3/issue/{issueIdOrKey}/comment`
        """
        raise NotImplementedError

    @capability()
    def add_comment(
        self, issue_id_or_key: str, body: dict[str, Any], expand: str | None = None
    ) -> Any:
        """Add comment.

        `POST /rest/api/3/issue/{issueIdOrKey}/comment`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_comment(self, issue_id_or_key: str, id: str) -> Any:
        """Delete comment.

        `DELETE /rest/api/3/issue/{issueIdOrKey}/comment/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_comment(self, issue_id_or_key: str, id: str, expand: str | None = None) -> Any:
        """Get comment.

        `GET /rest/api/3/issue/{issueIdOrKey}/comment/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_comment(
        self,
        issue_id_or_key: str,
        id: str,
        body: dict[str, Any],
        notify_users: bool | None = None,
        override_editable_flag: bool | None = None,
        expand: str | None = None,
    ) -> Any:
        """Update comment.

        `PUT /rest/api/3/issue/{issueIdOrKey}/comment/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_edit_issue_meta(
        self,
        issue_id_or_key: str,
        override_screen_security: bool | None = None,
        override_editable_flag: bool | None = None,
    ) -> Any:
        """Get edit issue metadata.

        `GET /rest/api/3/issue/{issueIdOrKey}/editmeta`
        """
        raise NotImplementedError

    @capability()
    def notify(self, issue_id_or_key: str, body: dict[str, Any]) -> Any:
        """Send notification for issue.

        `POST /rest/api/3/issue/{issueIdOrKey}/notify`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_property_keys(self, issue_id_or_key: str) -> Any:
        """Get issue property keys.

        `GET /rest/api/3/issue/{issueIdOrKey}/properties`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_issue_property(self, issue_id_or_key: str, property_key: str) -> Any:
        """Delete issue property.

        `DELETE /rest/api/3/issue/{issueIdOrKey}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_property(self, issue_id_or_key: str, property_key: str) -> Any:
        """Get issue property.

        `GET /rest/api/3/issue/{issueIdOrKey}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_issue_property(self, issue_id_or_key: str, property_key: str, body: Any) -> Any:
        """Set issue property.

        `PUT /rest/api/3/issue/{issueIdOrKey}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_remote_issue_link_by_global_id(self, issue_id_or_key: str, global_id: str) -> Any:
        """Delete remote issue link by global ID.

        `DELETE /rest/api/3/issue/{issueIdOrKey}/remotelink`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_remote_issue_links(self, issue_id_or_key: str, global_id: str | None = None) -> Any:
        """Get remote issue links.

        `GET /rest/api/3/issue/{issueIdOrKey}/remotelink`
        """
        raise NotImplementedError

    @capability()
    def create_or_update_remote_issue_link(self, issue_id_or_key: str, body: dict[str, Any]) -> Any:
        """Create or update remote issue link.

        `POST /rest/api/3/issue/{issueIdOrKey}/remotelink`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_remote_issue_link_by_id(self, issue_id_or_key: str, link_id: str) -> Any:
        """Delete remote issue link by ID.

        `DELETE /rest/api/3/issue/{issueIdOrKey}/remotelink/{linkId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_remote_issue_link_by_id(self, issue_id_or_key: str, link_id: str) -> Any:
        """Get remote issue link by ID.

        `GET /rest/api/3/issue/{issueIdOrKey}/remotelink/{linkId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_remote_issue_link(
        self, issue_id_or_key: str, link_id: str, body: dict[str, Any]
    ) -> Any:
        """Update remote issue link by ID.

        `PUT /rest/api/3/issue/{issueIdOrKey}/remotelink/{linkId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_transitions(
        self,
        issue_id_or_key: str,
        expand: str | None = None,
        transition_id: str | None = None,
        skip_remote_only_condition: bool | None = None,
        include_unavailable_transitions: bool | None = None,
        sort_by_ops_bar_and_status: bool | None = None,
    ) -> Any:
        """Get transitions.

        `GET /rest/api/3/issue/{issueIdOrKey}/transitions`
        """
        raise NotImplementedError

    @capability()
    def do_transition(
        self,
        issue_id_or_key: str,
        body: dict[str, Any],
        prefer_field_associated_errors: bool | None = None,
    ) -> Any:
        """Transition issue.

        `POST /rest/api/3/issue/{issueIdOrKey}/transitions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_vote(self, issue_id_or_key: str) -> Any:
        """Delete vote.

        `DELETE /rest/api/3/issue/{issueIdOrKey}/votes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_votes(self, issue_id_or_key: str) -> Any:
        """Get votes.

        `GET /rest/api/3/issue/{issueIdOrKey}/votes`
        """
        raise NotImplementedError

    @capability()
    def add_vote(self, issue_id_or_key: str) -> Any:
        """Add vote.

        `POST /rest/api/3/issue/{issueIdOrKey}/votes`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_watcher(
        self, issue_id_or_key: str, username: str | None = None, account_id: str | None = None
    ) -> Any:
        """Delete watcher.

        `DELETE /rest/api/3/issue/{issueIdOrKey}/watchers`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_watchers(self, issue_id_or_key: str) -> Any:
        """Get issue watchers.

        `GET /rest/api/3/issue/{issueIdOrKey}/watchers`
        """
        raise NotImplementedError

    @capability()
    def add_watcher(self, issue_id_or_key: str, body: str) -> Any:
        """Add watcher.

        `POST /rest/api/3/issue/{issueIdOrKey}/watchers`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def bulk_delete_worklogs(
        self,
        issue_id_or_key: str,
        body: dict[str, Any],
        adjust_estimate: str | None = None,
        override_editable_flag: bool | None = None,
    ) -> Any:
        """Bulk delete worklogs.

        `DELETE /rest/api/3/issue/{issueIdOrKey}/worklog`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_worklog(
        self,
        issue_id_or_key: str,
        start_at: int | None = None,
        max_results: int | None = None,
        started_after: int | None = None,
        started_before: int | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get issue worklogs.

        `GET /rest/api/3/issue/{issueIdOrKey}/worklog`
        """
        raise NotImplementedError

    @capability()
    def add_worklog(
        self,
        issue_id_or_key: str,
        body: dict[str, Any],
        notify_users: bool | None = None,
        adjust_estimate: str | None = None,
        new_estimate: str | None = None,
        reduce_by: str | None = None,
        expand: str | None = None,
        override_editable_flag: bool | None = None,
    ) -> Any:
        """Add worklog.

        `POST /rest/api/3/issue/{issueIdOrKey}/worklog`
        """
        raise NotImplementedError

    @capability()
    def bulk_move_worklogs(
        self,
        issue_id_or_key: str,
        body: dict[str, Any],
        adjust_estimate: str | None = None,
        override_editable_flag: bool | None = None,
    ) -> Any:
        """Bulk move worklogs.

        `POST /rest/api/3/issue/{issueIdOrKey}/worklog/move`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_worklog(
        self,
        issue_id_or_key: str,
        id: str,
        notify_users: bool | None = None,
        adjust_estimate: str | None = None,
        new_estimate: str | None = None,
        increase_by: str | None = None,
        override_editable_flag: bool | None = None,
    ) -> Any:
        """Delete worklog.

        `DELETE /rest/api/3/issue/{issueIdOrKey}/worklog/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_worklog(self, issue_id_or_key: str, id: str, expand: str | None = None) -> Any:
        """Get worklog.

        `GET /rest/api/3/issue/{issueIdOrKey}/worklog/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_worklog(
        self,
        issue_id_or_key: str,
        id: str,
        body: dict[str, Any],
        notify_users: bool | None = None,
        adjust_estimate: str | None = None,
        new_estimate: str | None = None,
        expand: str | None = None,
        override_editable_flag: bool | None = None,
    ) -> Any:
        """Update worklog.

        `PUT /rest/api/3/issue/{issueIdOrKey}/worklog/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_worklog_property_keys(self, issue_id_or_key: str, worklog_id: str) -> Any:
        """Get worklog property keys.

        `GET /rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_worklog_property(
        self, issue_id_or_key: str, worklog_id: str, property_key: str
    ) -> Any:
        """Delete worklog property.

        `DELETE /rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_worklog_property(self, issue_id_or_key: str, worklog_id: str, property_key: str) -> Any:
        """Get worklog property.

        `GET /rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_worklog_property(
        self, issue_id_or_key: str, worklog_id: str, property_key: str, body: Any
    ) -> Any:
        """Set worklog property.

        `PUT /rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability()
    def link_issues(self, body: dict[str, Any]) -> Any:
        """Create issue link.

        `POST /rest/api/3/issueLink`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_issue_link(self, link_id: str) -> Any:
        """Delete issue link.

        `DELETE /rest/api/3/issueLink/{linkId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_link(self, link_id: str) -> Any:
        """Get issue link.

        `GET /rest/api/3/issueLink/{linkId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_link_types(self) -> Any:
        """Get issue link types.

        `GET /rest/api/3/issueLinkType`
        """
        raise NotImplementedError

    @capability()
    def create_issue_link_type(self, body: dict[str, Any]) -> Any:
        """Create issue link type.

        `POST /rest/api/3/issueLinkType`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_issue_link_type(self, issue_link_type_id: str) -> Any:
        """Delete issue link type.

        `DELETE /rest/api/3/issueLinkType/{issueLinkTypeId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_link_type(self, issue_link_type_id: str) -> Any:
        """Get issue link type.

        `GET /rest/api/3/issueLinkType/{issueLinkTypeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_issue_link_type(self, issue_link_type_id: str, body: dict[str, Any]) -> Any:
        """Update issue link type.

        `PUT /rest/api/3/issueLinkType/{issueLinkTypeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def export_archived_issues(self, body: dict[str, Any]) -> Any:
        """Export archived issue(s).

        `PUT /rest/api/3/issues/archive/export`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_security_schemes(self) -> Any:
        """Get issue security schemes.

        `GET /rest/api/3/issuesecurityschemes`
        """
        raise NotImplementedError

    @capability()
    def create_issue_security_scheme(self, body: dict[str, Any]) -> Any:
        """Create issue security scheme.

        `POST /rest/api/3/issuesecurityschemes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_security_levels(
        self,
        start_at: str | None = None,
        max_results: str | None = None,
        id: list[str] | None = None,
        scheme_id: list[str] | None = None,
        only_default: bool | None = None,
    ) -> Any:
        """Get issue security levels.

        `GET /rest/api/3/issuesecurityschemes/level`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_default_levels(self, body: dict[str, Any]) -> Any:
        """Set default issue security levels.

        `PUT /rest/api/3/issuesecurityschemes/level/default`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_security_level_members(
        self,
        start_at: str | None = None,
        max_results: str | None = None,
        id: list[str] | None = None,
        scheme_id: list[str] | None = None,
        level_id: list[str] | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get issue security level members.

        `GET /rest/api/3/issuesecurityschemes/level/member`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_projects_using_security_schemes(
        self,
        start_at: str | None = None,
        max_results: str | None = None,
        issue_security_scheme_id: list[str] | None = None,
        project_id: list[str] | None = None,
    ) -> Any:
        """Get projects using issue security schemes.

        `GET /rest/api/3/issuesecurityschemes/project`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def associate_schemes_to_projects(self, body: dict[str, Any]) -> Any:
        """Associate security scheme to project.

        `PUT /rest/api/3/issuesecurityschemes/project`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_security_schemes(
        self,
        start_at: str | None = None,
        max_results: str | None = None,
        id: list[str] | None = None,
        project_id: list[str] | None = None,
    ) -> Any:
        """Search issue security schemes.

        `GET /rest/api/3/issuesecurityschemes/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_security_scheme(self, id: int) -> Any:
        """Get issue security scheme.

        `GET /rest/api/3/issuesecurityschemes/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_issue_security_scheme(self, id: str, body: dict[str, Any]) -> Any:
        """Update issue security scheme.

        `PUT /rest/api/3/issuesecurityschemes/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_security_level_members(
        self,
        issue_security_scheme_id: int,
        start_at: int | None = None,
        max_results: int | None = None,
        issue_security_level_id: list[str] | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get issue security level members by issue security scheme.

        `GET /rest/api/3/issuesecurityschemes/{issueSecuritySchemeId}/members`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_security_scheme(self, scheme_id: str) -> Any:
        """Delete issue security scheme.

        `DELETE /rest/api/3/issuesecurityschemes/{schemeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def add_security_level(self, scheme_id: str, body: dict[str, Any]) -> Any:
        """Add issue security levels.

        `PUT /rest/api/3/issuesecurityschemes/{schemeId}/level`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_level(self, scheme_id: str, level_id: str, replace_with: str | None = None) -> Any:
        """Remove issue security level.

        `DELETE /rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_security_level(self, scheme_id: str, level_id: str, body: dict[str, Any]) -> Any:
        """Update issue security level.

        `PUT /rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def add_security_level_members(
        self, scheme_id: str, level_id: str, body: dict[str, Any]
    ) -> Any:
        """Add issue security level members.

        `PUT /rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}/member`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_member_from_security_level(
        self, scheme_id: str, level_id: str, member_id: str
    ) -> Any:
        """Remove member from issue security level.

        `DELETE /rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}/member/{memberId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_all_types(self) -> Any:
        """Get all issue types for user.

        `GET /rest/api/3/issuetype`
        """
        raise NotImplementedError

    @capability()
    def create_issue_type(self, body: dict[str, Any]) -> Any:
        """Create issue type.

        `POST /rest/api/3/issuetype`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_types_for_project(self, project_id: int, level: int | None = None) -> Any:
        """Get issue types for project.

        `GET /rest/api/3/issuetype/project`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_issue_type(self, id: str, alternative_issue_type_id: str | None = None) -> Any:
        """Delete issue type.

        `DELETE /rest/api/3/issuetype/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_type(self, id: str) -> Any:
        """Get issue type.

        `GET /rest/api/3/issuetype/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_issue_type(self, id: str, body: dict[str, Any]) -> Any:
        """Update issue type.

        `PUT /rest/api/3/issuetype/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_alternative_issue_types(self, id: str) -> Any:
        """Get alternative issue types.

        `GET /rest/api/3/issuetype/{id}/alternatives`
        """
        raise NotImplementedError

    @capability()
    def create_issue_type_avatar(
        self, id: str, size: int, body: bytes | str, x: int | None = None, y: int | None = None
    ) -> Any:
        """Load issue type avatar.

        `POST /rest/api/3/issuetype/{id}/avatar2`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_type_property_keys(self, issue_type_id: str) -> Any:
        """Get issue type property keys.

        `GET /rest/api/3/issuetype/{issueTypeId}/properties`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_issue_type_property(self, issue_type_id: str, property_key: str) -> Any:
        """Delete issue type property.

        `DELETE /rest/api/3/issuetype/{issueTypeId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_type_property(self, issue_type_id: str, property_key: str) -> Any:
        """Get issue type property.

        `GET /rest/api/3/issuetype/{issueTypeId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_issue_type_property(self, issue_type_id: str, property_key: str, body: Any) -> Any:
        """Set issue type property.

        `PUT /rest/api/3/issuetype/{issueTypeId}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_issue_type_schemes(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        id: list[int] | None = None,
        order_by: str | None = None,
        expand: str | None = None,
        query_string: str | None = None,
    ) -> Any:
        """Get all issue type schemes.

        `GET /rest/api/3/issuetypescheme`
        """
        raise NotImplementedError

    @capability()
    def create_issue_type_scheme(self, body: dict[str, Any]) -> Any:
        """Create issue type scheme.

        `POST /rest/api/3/issuetypescheme`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_type_schemes_mapping(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        issue_type_scheme_id: list[int] | None = None,
    ) -> Any:
        """Get issue type scheme items.

        `GET /rest/api/3/issuetypescheme/mapping`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_type_scheme_for_projects(
        self, project_id: list[int], start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get issue type schemes for projects.

        `GET /rest/api/3/issuetypescheme/project`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def assign_issue_type_scheme_to_project(self, body: dict[str, Any]) -> Any:
        """Assign issue type scheme to project.

        `PUT /rest/api/3/issuetypescheme/project`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_issue_type_scheme(self, issue_type_scheme_id: int) -> Any:
        """Delete issue type scheme.

        `DELETE /rest/api/3/issuetypescheme/{issueTypeSchemeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_issue_type_scheme(self, issue_type_scheme_id: int, body: dict[str, Any]) -> Any:
        """Update issue type scheme.

        `PUT /rest/api/3/issuetypescheme/{issueTypeSchemeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def add_issue_types_to_issue_type_scheme(
        self, issue_type_scheme_id: int, body: dict[str, Any]
    ) -> Any:
        """Add issue types to issue type scheme.

        `PUT /rest/api/3/issuetypescheme/{issueTypeSchemeId}/issuetype`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def reorder_issue_types_in_issue_type_scheme(
        self, issue_type_scheme_id: int, body: dict[str, Any]
    ) -> Any:
        """Change order of issue types.

        `PUT /rest/api/3/issuetypescheme/{issueTypeSchemeId}/issuetype/move`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_issue_type_from_issue_type_scheme(
        self, issue_type_scheme_id: int, issue_type_id: int
    ) -> Any:
        """Remove issue type from issue type scheme.

        `DELETE /rest/api/3/issuetypescheme/{issueTypeSchemeId}/issuetype/{issueTypeId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_type_screen_schemes(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        id: list[int] | None = None,
        query_string: str | None = None,
        order_by: str | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get issue type screen schemes.

        `GET /rest/api/3/issuetypescreenscheme`
        """
        raise NotImplementedError

    @capability()
    def create_issue_type_screen_scheme(self, body: dict[str, Any]) -> Any:
        """Create issue type screen scheme.

        `POST /rest/api/3/issuetypescreenscheme`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_type_screen_scheme_mappings(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        issue_type_screen_scheme_id: list[int] | None = None,
    ) -> Any:
        """Get issue type screen scheme items.

        `GET /rest/api/3/issuetypescreenscheme/mapping`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_type_screen_scheme_project_associations(
        self, project_id: list[int], start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get issue type screen schemes for projects.

        `GET /rest/api/3/issuetypescreenscheme/project`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def assign_issue_type_screen_scheme_to_project(self, body: dict[str, Any]) -> Any:
        """Assign issue type screen scheme to project.

        `PUT /rest/api/3/issuetypescreenscheme/project`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_issue_type_screen_scheme(self, issue_type_screen_scheme_id: str) -> Any:
        """Delete issue type screen scheme.

        `DELETE /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_issue_type_screen_scheme(
        self, issue_type_screen_scheme_id: str, body: dict[str, Any]
    ) -> Any:
        """Update issue type screen scheme.

        `PUT /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def append_mappings_for_issue_type_screen_scheme(
        self, issue_type_screen_scheme_id: str, body: dict[str, Any]
    ) -> Any:
        """Append mappings to issue type screen scheme.

        `PUT /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/mapping`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_default_screen_scheme(
        self, issue_type_screen_scheme_id: str, body: dict[str, Any]
    ) -> Any:
        """Update issue type screen scheme default screen scheme.

        `PUT /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/mapping/default`
        """
        raise NotImplementedError

    @capability()
    def remove_mappings_from_issue_type_screen_scheme(
        self, issue_type_screen_scheme_id: str, body: dict[str, Any]
    ) -> Any:
        """Remove mappings from issue type screen scheme.

        `POST /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/mapping/remove`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_projects_for_issue_type_screen_scheme(
        self,
        issue_type_screen_scheme_id: int,
        start_at: int | None = None,
        max_results: int | None = None,
        query: str | None = None,
    ) -> Any:
        """Get issue type screen scheme projects.

        `GET /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/project`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_auto_complete(self) -> Any:
        """Get field reference data (GET).

        `GET /rest/api/3/jql/autocompletedata`
        """
        raise NotImplementedError

    @capability()
    def get_auto_complete_post(self, body: dict[str, Any]) -> Any:
        """Get field reference data (POST).

        `POST /rest/api/3/jql/autocompletedata`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_field_auto_complete_for_query_string(
        self,
        field_name: str | None = None,
        field_value: str | None = None,
        predicate_name: str | None = None,
        predicate_value: str | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get field auto complete suggestions.

        `GET /rest/api/3/jql/autocompletedata/suggestions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_precomputations(
        self,
        function_key: list[str] | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
        order_by: str | None = None,
    ) -> Any:
        """Get precomputations (apps).

        `GET /rest/api/3/jql/function/computation`
        """
        raise NotImplementedError

    @capability()
    def update_precomputations(
        self, body: dict[str, Any], skip_not_found_precomputations: bool | None = None
    ) -> Any:
        """Update precomputations (apps).

        `POST /rest/api/3/jql/function/computation`
        """
        raise NotImplementedError

    @capability()
    def get_precomputations_by_id(self, body: dict[str, Any], order_by: str | None = None) -> Any:
        """Get precomputations by ID (apps).

        `POST /rest/api/3/jql/function/computation/search`
        """
        raise NotImplementedError

    @capability()
    def match_issues(self, body: dict[str, Any]) -> Any:
        """Check issues against JQL.

        `POST /rest/api/3/jql/match`
        """
        raise NotImplementedError

    @capability()
    def parse_jql_queries(self, validation: str, body: dict[str, Any]) -> Any:
        """Parse JQL query.

        `POST /rest/api/3/jql/parse`
        """
        raise NotImplementedError

    @capability()
    def migrate_queries(self, body: dict[str, Any]) -> Any:
        """Convert user identifiers to account IDs in JQL queries.

        `POST /rest/api/3/jql/pdcleaner`
        """
        raise NotImplementedError

    @capability()
    def sanitise_jql_queries(self, body: dict[str, Any]) -> Any:
        """Sanitize JQL queries.

        `POST /rest/api/3/jql/sanitize`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_labels(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        query: str | None = None,
        scope: str | None = None,
    ) -> Any:
        """Get all labels.

        `GET /rest/api/3/label`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_approximate_license_count(self) -> Any:
        """Get approximate license count.

        `GET /rest/api/3/license/approximateLicenseCount`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_approximate_application_license_count(self, application_key: str) -> Any:
        """Get approximate application license count.

        `GET /rest/api/3/license/approximateLicenseCount/product/{applicationKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_my_permissions(
        self,
        project_key: str | None = None,
        project_id: str | None = None,
        issue_key: str | None = None,
        issue_id: str | None = None,
        permissions: str | None = None,
        project_uuid: str | None = None,
        project_configuration_uuid: str | None = None,
        comment_id: str | None = None,
    ) -> Any:
        """Get my permissions.

        `GET /rest/api/3/mypermissions`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_preference(self, key: str) -> Any:
        """Delete preference.

        `DELETE /rest/api/3/mypreferences`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_preference(self, key: str) -> Any:
        """Get preference.

        `GET /rest/api/3/mypreferences`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_preference(self, key: str, body: str) -> Any:
        """Set preference.

        `PUT /rest/api/3/mypreferences`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_locale(self) -> Any:
        """Get locale.

        `GET /rest/api/3/mypreferences/locale`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_locale(self, body: dict[str, Any]) -> Any:
        """Set locale. Deprecated.

        `PUT /rest/api/3/mypreferences/locale`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_current_user(self, expand: str | None = None) -> Any:
        """Get current user.

        `GET /rest/api/3/myself`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_notification_schemes(
        self,
        start_at: str | None = None,
        max_results: str | None = None,
        id: list[str] | None = None,
        project_id: list[str] | None = None,
        only_default: bool | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get notification schemes paginated.

        `GET /rest/api/3/notificationscheme`
        """
        raise NotImplementedError

    @capability()
    def create_notification_scheme(self, body: dict[str, Any]) -> Any:
        """Create notification scheme.

        `POST /rest/api/3/notificationscheme`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_notification_scheme_to_project_mappings(
        self,
        start_at: str | None = None,
        max_results: str | None = None,
        notification_scheme_id: list[str] | None = None,
        project_id: list[str] | None = None,
    ) -> Any:
        """Get projects using notification schemes paginated.

        `GET /rest/api/3/notificationscheme/project`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_notification_scheme(self, id: int, expand: str | None = None) -> Any:
        """Get notification scheme.

        `GET /rest/api/3/notificationscheme/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_notification_scheme(self, id: str, body: dict[str, Any]) -> Any:
        """Update notification scheme.

        `PUT /rest/api/3/notificationscheme/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def add_notifications(self, id: str, body: dict[str, Any]) -> Any:
        """Add notifications to notification scheme.

        `PUT /rest/api/3/notificationscheme/{id}/notification`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_notification_scheme(self, notification_scheme_id: str) -> Any:
        """Delete notification scheme.

        `DELETE /rest/api/3/notificationscheme/{notificationSchemeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_notification_from_notification_scheme(
        self, notification_scheme_id: str, notification_id: str
    ) -> Any:
        """Remove notification from notification scheme.

        `DELETE /rest/api/3/notificationscheme/{notificationSchemeId}/notification/{notificationId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_permissions(self) -> Any:
        """Get all permissions.

        `GET /rest/api/3/permissions`
        """
        raise NotImplementedError

    @capability()
    def get_bulk_permissions(self, body: dict[str, Any]) -> Any:
        """Get bulk permissions.

        `POST /rest/api/3/permissions/check`
        """
        raise NotImplementedError

    @capability()
    def get_permitted_projects(self, body: dict[str, Any]) -> Any:
        """Get permitted projects.

        `POST /rest/api/3/permissions/project`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_permission_schemes(self, expand: str | None = None) -> Any:
        """Get all permission schemes.

        `GET /rest/api/3/permissionscheme`
        """
        raise NotImplementedError

    @capability()
    def create_permission_scheme(self, body: dict[str, Any], expand: str | None = None) -> Any:
        """Create permission scheme.

        `POST /rest/api/3/permissionscheme`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_permission_scheme(self, scheme_id: int) -> Any:
        """Delete permission scheme.

        `DELETE /rest/api/3/permissionscheme/{schemeId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_permission_scheme(self, scheme_id: int, expand: str | None = None) -> Any:
        """Get permission scheme.

        `GET /rest/api/3/permissionscheme/{schemeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_permission_scheme(
        self, scheme_id: int, body: dict[str, Any], expand: str | None = None
    ) -> Any:
        """Update permission scheme.

        `PUT /rest/api/3/permissionscheme/{schemeId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_permission_scheme_grants(self, scheme_id: int, expand: str | None = None) -> Any:
        """Get permission scheme grants.

        `GET /rest/api/3/permissionscheme/{schemeId}/permission`
        """
        raise NotImplementedError

    @capability()
    def create_permission_grant(
        self, scheme_id: int, body: dict[str, Any], expand: str | None = None
    ) -> Any:
        """Create permission grant.

        `POST /rest/api/3/permissionscheme/{schemeId}/permission`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_permission_scheme_entity(self, scheme_id: int, permission_id: int) -> Any:
        """Delete permission scheme grant.

        `DELETE /rest/api/3/permissionscheme/{schemeId}/permission/{permissionId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_permission_scheme_grant(
        self, scheme_id: int, permission_id: int, expand: str | None = None
    ) -> Any:
        """Get permission scheme grant.

        `GET /rest/api/3/permissionscheme/{schemeId}/permission/{permissionId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_plans(
        self,
        include_trashed: bool | None = None,
        include_archived: bool | None = None,
        cursor: str | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get plans paginated.

        `GET /rest/api/3/plans/plan`
        """
        raise NotImplementedError

    @capability()
    def create_plan(self, body: dict[str, Any], use_group_id: bool | None = None) -> Any:
        """Create plan.

        `POST /rest/api/3/plans/plan`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_plan(self, plan_id: int, use_group_id: bool | None = None) -> Any:
        """Get plan.

        `GET /rest/api/3/plans/plan/{planId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_plan(
        self, plan_id: int, body: dict[str, Any], use_group_id: bool | None = None
    ) -> Any:
        """Update plan.

        `PUT /rest/api/3/plans/plan/{planId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def archive_plan(self, plan_id: int) -> Any:
        """Archive plan.

        `PUT /rest/api/3/plans/plan/{planId}/archive`
        """
        raise NotImplementedError

    @capability()
    def duplicate_plan(self, plan_id: int, body: dict[str, Any]) -> Any:
        """Duplicate plan.

        `POST /rest/api/3/plans/plan/{planId}/duplicate`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_teams(
        self, plan_id: int, cursor: str | None = None, max_results: int | None = None
    ) -> Any:
        """Get teams in plan paginated.

        `GET /rest/api/3/plans/plan/{planId}/team`
        """
        raise NotImplementedError

    @capability()
    def add_atlassian_team(self, plan_id: int, body: dict[str, Any]) -> Any:
        """Add Atlassian team to plan.

        `POST /rest/api/3/plans/plan/{planId}/team/atlassian`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_atlassian_team(self, plan_id: int, atlassian_team_id: str) -> Any:
        """Remove Atlassian team from plan.

        `DELETE /rest/api/3/plans/plan/{planId}/team/atlassian/{atlassianTeamId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_atlassian_team(self, plan_id: int, atlassian_team_id: str) -> Any:
        """Get Atlassian team in plan.

        `GET /rest/api/3/plans/plan/{planId}/team/atlassian/{atlassianTeamId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_atlassian_team(
        self, plan_id: int, atlassian_team_id: str, body: dict[str, Any]
    ) -> Any:
        """Update Atlassian team in plan.

        `PUT /rest/api/3/plans/plan/{planId}/team/atlassian/{atlassianTeamId}`
        """
        raise NotImplementedError

    @capability()
    def create_plan_only_team(self, plan_id: int, body: dict[str, Any]) -> Any:
        """Create plan-only team.

        `POST /rest/api/3/plans/plan/{planId}/team/planonly`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_plan_only_team(self, plan_id: int, plan_only_team_id: int) -> Any:
        """Delete plan-only team.

        `DELETE /rest/api/3/plans/plan/{planId}/team/planonly/{planOnlyTeamId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_plan_only_team(self, plan_id: int, plan_only_team_id: int) -> Any:
        """Get plan-only team.

        `GET /rest/api/3/plans/plan/{planId}/team/planonly/{planOnlyTeamId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_plan_only_team(
        self, plan_id: int, plan_only_team_id: int, body: dict[str, Any]
    ) -> Any:
        """Update plan-only team.

        `PUT /rest/api/3/plans/plan/{planId}/team/planonly/{planOnlyTeamId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def trash_plan(self, plan_id: int) -> Any:
        """Trash plan.

        `PUT /rest/api/3/plans/plan/{planId}/trash`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_policies(
        self, start_at: int | None = None, max_results: int | None = None, cursor: str | None = None
    ) -> Any:
        """Get all policies.

        `GET /rest/api/3/policies`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_policy_state(self, project_id_or_key: str) -> Any:
        """Get project policy state.

        `GET /rest/api/3/policies/project/{projectIdOrKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_project_policies(self, project_id_or_key: str, body: dict[str, Any]) -> Any:
        """Set the policies applied to a project.

        `PUT /rest/api/3/policies/project/{projectIdOrKey}/policies`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_rules(
        self, project_id_or_key: str, rule_type_ids: list[str] | None = None
    ) -> Any:
        """Get project policy rules.

        `GET /rest/api/3/policies/project/{projectIdOrKey}/rules`
        """
        raise NotImplementedError

    @capability()
    def validate_policy_application(self, project_id_or_key: str, body: dict[str, Any]) -> Any:
        """Validate policy application to a project.

        `POST /rest/api/3/policies/project/{projectIdOrKey}/validate`
        """
        raise NotImplementedError

    @capability()
    def add_policy_to_projects(self, policy_id: str, body: dict[str, Any]) -> Any:
        """Apply a policy to projects.

        `POST /rest/api/3/policies/{policyId}/apply`
        """
        raise NotImplementedError

    @capability()
    def remove_policy_from_projects(self, policy_id: str, body: dict[str, Any]) -> Any:
        """Remove a policy from projects.

        `POST /rest/api/3/policies/{policyId}/remove`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_priorities(self) -> Any:
        """Get priorities. Deprecated.

        `GET /rest/api/3/priority`
        """
        raise NotImplementedError

    @capability()
    def create_priority(self, body: dict[str, Any]) -> Any:
        """Create priority.

        `POST /rest/api/3/priority`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_default_priority(self, body: dict[str, Any]) -> Any:
        """Set default priority.

        `PUT /rest/api/3/priority/default`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def move_priorities(self, body: dict[str, Any]) -> Any:
        """Move priorities.

        `PUT /rest/api/3/priority/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_priorities(
        self,
        start_at: str | None = None,
        max_results: str | None = None,
        id: list[str] | None = None,
        project_id: list[str] | None = None,
        priority_name: str | None = None,
        only_default: bool | None = None,
        expand: str | None = None,
    ) -> Any:
        """Search priorities.

        `GET /rest/api/3/priority/search`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_priority(self, id: str) -> Any:
        """Delete priority.

        `DELETE /rest/api/3/priority/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_priority(self, id: str) -> Any:
        """Get priority.

        `GET /rest/api/3/priority/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_priority(self, id: str, body: dict[str, Any]) -> Any:
        """Update priority.

        `PUT /rest/api/3/priority/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_priority_schemes(
        self,
        start_at: str | None = None,
        max_results: str | None = None,
        priority_id: list[int] | None = None,
        scheme_id: list[int] | None = None,
        scheme_name: str | None = None,
        only_default: bool | None = None,
        order_by: str | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get priority schemes.

        `GET /rest/api/3/priorityscheme`
        """
        raise NotImplementedError

    @capability()
    def create_priority_scheme(self, body: dict[str, Any]) -> Any:
        """Create priority scheme.

        `POST /rest/api/3/priorityscheme`
        """
        raise NotImplementedError

    @capability()
    def suggested_priorities_for_mappings(self, body: dict[str, Any]) -> Any:
        """Suggested priorities for mappings.

        `POST /rest/api/3/priorityscheme/mappings`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_available_priorities_by_priority_scheme(
        self,
        scheme_id: str,
        start_at: str | None = None,
        max_results: str | None = None,
        query: str | None = None,
        exclude: list[str] | None = None,
    ) -> Any:
        """Get available priorities by priority scheme.

        `GET /rest/api/3/priorityscheme/priorities/available`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_priority_scheme(self, scheme_id: int) -> Any:
        """Delete priority scheme.

        `DELETE /rest/api/3/priorityscheme/{schemeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_priority_scheme(self, scheme_id: int, body: dict[str, Any]) -> Any:
        """Update priority scheme.

        `PUT /rest/api/3/priorityscheme/{schemeId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_priorities_by_priority_scheme(
        self, scheme_id: str, start_at: str | None = None, max_results: str | None = None
    ) -> Any:
        """Get priorities by priority scheme.

        `GET /rest/api/3/priorityscheme/{schemeId}/priorities`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_projects_by_priority_scheme(
        self,
        scheme_id: str,
        start_at: str | None = None,
        max_results: str | None = None,
        project_id: list[int] | None = None,
        query: str | None = None,
    ) -> Any:
        """Get projects by priority scheme.

        `GET /rest/api/3/priorityscheme/{schemeId}/projects`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_projects(
        self,
        expand: str | None = None,
        recent: int | None = None,
        properties: list[str] | None = None,
    ) -> Any:
        """Get all projects. Deprecated.

        `GET /rest/api/3/project`
        """
        raise NotImplementedError

    @capability()
    def create_project(self, body: dict[str, Any]) -> Any:
        """Create project.

        `POST /rest/api/3/project`
        """
        raise NotImplementedError

    @capability()
    def create_project_with_custom_template(self, body: dict[str, Any]) -> Any:
        """Create custom project.

        `POST /rest/api/3/project-template`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def edit_template(self, body: dict[str, Any]) -> Any:
        """Edit a custom project template.

        `PUT /rest/api/3/project-template/edit-template`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def live_template(self, project_id: str | None = None, template_key: str | None = None) -> Any:
        """Gets a custom project template.

        `GET /rest/api/3/project-template/live-template`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_template(self, template_key: str) -> Any:
        """Deletes a custom project template.

        `DELETE /rest/api/3/project-template/remove-template`
        """
        raise NotImplementedError

    @capability()
    def save_template(self, body: dict[str, Any]) -> Any:
        """Save a custom project template.

        `POST /rest/api/3/project-template/save-template`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_recent(
        self, expand: str | None = None, properties: list[dict[str, Any]] | None = None
    ) -> Any:
        """Get recent projects.

        `GET /rest/api/3/project/recent`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_projects(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        order_by: str | None = None,
        id: list[int] | None = None,
        keys: list[str] | None = None,
        query: str | None = None,
        type_key: str | None = None,
        category_id: int | None = None,
        action: str | None = None,
        expand: str | None = None,
        status: list[str] | None = None,
        properties: list[dict[str, Any]] | None = None,
        property_query: str | None = None,
        nulls_last: bool | None = None,
    ) -> Any:
        """Get projects paginated.

        `GET /rest/api/3/project/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_project_types(self) -> Any:
        """Get all project types.

        `GET /rest/api/3/project/type`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_accessible_project_types(self) -> Any:
        """Get licensed project types.

        `GET /rest/api/3/project/type/accessible`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_type_by_key(self, project_type_key: str) -> Any:
        """Get project type by key.

        `GET /rest/api/3/project/type/{projectTypeKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_accessible_project_type_by_key(self, project_type_key: str) -> Any:
        """Get accessible project type by key.

        `GET /rest/api/3/project/type/{projectTypeKey}/accessible`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project(self, project_id_or_key: str, enable_undo: bool | None = None) -> Any:
        """Delete project.

        `DELETE /rest/api/3/project/{projectIdOrKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project(
        self, project_id_or_key: str, expand: str | None = None, properties: list[str] | None = None
    ) -> Any:
        """Get project.

        `GET /rest/api/3/project/{projectIdOrKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project(
        self, project_id_or_key: str, body: dict[str, Any], expand: str | None = None
    ) -> Any:
        """Update project.

        `PUT /rest/api/3/project/{projectIdOrKey}`
        """
        raise NotImplementedError

    @capability()
    def archive_project(self, project_id_or_key: str) -> Any:
        """Archive project.

        `POST /rest/api/3/project/{projectIdOrKey}/archive`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_avatar(self, project_id_or_key: str, body: dict[str, Any]) -> Any:
        """Set project avatar.

        `PUT /rest/api/3/project/{projectIdOrKey}/avatar`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_avatar(self, project_id_or_key: str, id: int) -> Any:
        """Delete project avatar.

        `DELETE /rest/api/3/project/{projectIdOrKey}/avatar/{id}`
        """
        raise NotImplementedError

    @capability()
    def create_project_avatar(
        self,
        project_id_or_key: str,
        body: bytes | str,
        x: int | None = None,
        y: int | None = None,
        size: int | None = None,
    ) -> Any:
        """Load project avatar.

        `POST /rest/api/3/project/{projectIdOrKey}/avatar2`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_project_avatars(self, project_id_or_key: str) -> Any:
        """Get all project avatars.

        `GET /rest/api/3/project/{projectIdOrKey}/avatars`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_classification_config(self, project_id_or_key: str) -> Any:
        """Get the classification configuration for a project.

        `GET /rest/api/3/project/{projectIdOrKey}/classification-config`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_default_project_classification(self, project_id_or_key: str) -> Any:
        """Remove the default data classification level from a project.

        `DELETE /rest/api/3/project/{projectIdOrKey}/classification-level/default`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_default_project_classification(self, project_id_or_key: str) -> Any:
        """Get the default data classification level of a project.

        `GET /rest/api/3/project/{projectIdOrKey}/classification-level/default`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_default_project_classification(
        self, project_id_or_key: str, body: dict[str, Any]
    ) -> Any:
        """Update the default data classification level of a project.

        `PUT /rest/api/3/project/{projectIdOrKey}/classification-level/default`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_components_paginated(
        self,
        project_id_or_key: str,
        start_at: int | None = None,
        max_results: int | None = None,
        order_by: str | None = None,
        component_source: str | None = None,
        query: str | None = None,
    ) -> Any:
        """Get project components paginated.

        `GET /rest/api/3/project/{projectIdOrKey}/component`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_components(
        self, project_id_or_key: str, component_source: str | None = None
    ) -> Any:
        """Get project components.

        `GET /rest/api/3/project/{projectIdOrKey}/components`
        """
        raise NotImplementedError

    @capability()
    def delete_project_asynchronously(self, project_id_or_key: str) -> Any:
        """Delete project asynchronously.

        `POST /rest/api/3/project/{projectIdOrKey}/delete`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_features_for_project(self, project_id_or_key: str) -> Any:
        """Get project features.

        `GET /rest/api/3/project/{projectIdOrKey}/features`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def toggle_feature_for_project(
        self, project_id_or_key: str, feature_key: str, body: dict[str, Any]
    ) -> Any:
        """Set project feature state.

        `PUT /rest/api/3/project/{projectIdOrKey}/features/{featureKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_property_keys(self, project_id_or_key: str) -> Any:
        """Get project property keys.

        `GET /rest/api/3/project/{projectIdOrKey}/properties`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_property(self, project_id_or_key: str, property_key: str) -> Any:
        """Delete project property.

        `DELETE /rest/api/3/project/{projectIdOrKey}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_property(self, project_id_or_key: str, property_key: str) -> Any:
        """Get project property.

        `GET /rest/api/3/project/{projectIdOrKey}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_project_property(self, project_id_or_key: str, property_key: str, body: Any) -> Any:
        """Set project property.

        `PUT /rest/api/3/project/{projectIdOrKey}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability()
    def restore(self, project_id_or_key: str) -> Any:
        """Restore deleted or archived project.

        `POST /rest/api/3/project/{projectIdOrKey}/restore`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_roles(self, project_id_or_key: str) -> Any:
        """Get project roles for project.

        `GET /rest/api/3/project/{projectIdOrKey}/role`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_actor(
        self,
        project_id_or_key: str,
        id: int,
        user: str | None = None,
        group: str | None = None,
        group_id: str | None = None,
    ) -> Any:
        """Delete actors from project role.

        `DELETE /rest/api/3/project/{projectIdOrKey}/role/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_role(
        self, project_id_or_key: str, id: int, exclude_inactive_users: bool | None = None
    ) -> Any:
        """Get project role for project.

        `GET /rest/api/3/project/{projectIdOrKey}/role/{id}`
        """
        raise NotImplementedError

    @capability()
    def add_actor_users(self, project_id_or_key: str, id: int, body: dict[str, Any]) -> Any:
        """Add actors to project role.

        `POST /rest/api/3/project/{projectIdOrKey}/role/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_actors(self, project_id_or_key: str, id: int, body: dict[str, Any]) -> Any:
        """Set actors for project role.

        `PUT /rest/api/3/project/{projectIdOrKey}/role/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_role_details(
        self,
        project_id_or_key: str,
        current_member: bool | None = None,
        exclude_connect_addons: bool | None = None,
        exclude_other_service_roles: bool | None = None,
    ) -> Any:
        """Get project role details.

        `GET /rest/api/3/project/{projectIdOrKey}/roledetails`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_statuses(self, project_id_or_key: str) -> Any:
        """Get all statuses for project.

        `GET /rest/api/3/project/{projectIdOrKey}/statuses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_versions_paginated(
        self,
        project_id_or_key: str,
        start_at: int | None = None,
        max_results: int | None = None,
        order_by: str | None = None,
        query: str | None = None,
        status: str | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get project versions paginated.

        `GET /rest/api/3/project/{projectIdOrKey}/version`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_versions(self, project_id_or_key: str, expand: str | None = None) -> Any:
        """Get project versions.

        `GET /rest/api/3/project/{projectIdOrKey}/versions`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_email(self, project_id: int) -> Any:
        """Get project's sender email.

        `GET /rest/api/3/project/{projectId}/email`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_email(self, project_id: int, body: dict[str, Any]) -> Any:
        """Set project's sender email.

        `PUT /rest/api/3/project/{projectId}/email`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_hierarchy(self, project_id: int) -> Any:
        """Get project issue type hierarchy.

        `GET /rest/api/3/project/{projectId}/hierarchy`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_issue_security_scheme(self, project_key_or_id: str) -> Any:
        """Get project issue security scheme.

        `GET /rest/api/3/project/{projectKeyOrId}/issuesecuritylevelscheme`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_notification_scheme_for_project(
        self, project_key_or_id: str, expand: str | None = None
    ) -> Any:
        """Get project notification scheme.

        `GET /rest/api/3/project/{projectKeyOrId}/notificationscheme`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_assigned_permission_scheme(
        self, project_key_or_id: str, expand: str | None = None
    ) -> Any:
        """Get assigned permission scheme.

        `GET /rest/api/3/project/{projectKeyOrId}/permissionscheme`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def assign_permission_scheme(
        self, project_key_or_id: str, body: dict[str, Any], expand: str | None = None
    ) -> Any:
        """Assign permission scheme.

        `PUT /rest/api/3/project/{projectKeyOrId}/permissionscheme`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_security_levels_for_project(self, project_key_or_id: str) -> Any:
        """Get project issue security levels.

        `GET /rest/api/3/project/{projectKeyOrId}/securitylevel`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_project_categories(self) -> Any:
        """Get all project categories.

        `GET /rest/api/3/projectCategory`
        """
        raise NotImplementedError

    @capability()
    def create_project_category(self, body: dict[str, Any]) -> Any:
        """Create project category.

        `POST /rest/api/3/projectCategory`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_project_category(self, id: int) -> Any:
        """Delete project category.

        `DELETE /rest/api/3/projectCategory/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_category_by_id(self, id: int) -> Any:
        """Get project category by ID.

        `GET /rest/api/3/projectCategory/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_category(self, id: int, body: dict[str, Any]) -> Any:
        """Update project category.

        `PUT /rest/api/3/projectCategory/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_fields(
        self,
        project_id: list[int],
        work_type_id: list[int],
        start_at: int | None = None,
        max_results: int | None = None,
        field_id: list[str] | None = None,
    ) -> Any:
        """Get fields for projects.

        `GET /rest/api/3/projects/fields`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def validate_project_key(self, key: str | None = None) -> Any:
        """Validate project key.

        `GET /rest/api/3/projectvalidate/key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_valid_project_key(self, key: str | None = None) -> Any:
        """Get valid project key.

        `GET /rest/api/3/projectvalidate/validProjectKey`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_valid_project_name(self, name: str) -> Any:
        """Get valid project name.

        `GET /rest/api/3/projectvalidate/validProjectName`
        """
        raise NotImplementedError

    @capability()
    def redact(self, body: dict[str, Any]) -> Any:
        """Redact.

        `POST /rest/api/3/redact`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_redaction_status(self, job_id: str) -> Any:
        """Get redaction status.

        `GET /rest/api/3/redact/status/{jobId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_resolutions(self) -> Any:
        """Get resolutions. Deprecated.

        `GET /rest/api/3/resolution`
        """
        raise NotImplementedError

    @capability()
    def create_resolution(self, body: dict[str, Any]) -> Any:
        """Create resolution.

        `POST /rest/api/3/resolution`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_default_resolution(self, body: dict[str, Any]) -> Any:
        """Set default resolution.

        `PUT /rest/api/3/resolution/default`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def move_resolutions(self, body: dict[str, Any]) -> Any:
        """Move resolutions.

        `PUT /rest/api/3/resolution/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_resolutions(
        self,
        start_at: str | None = None,
        max_results: str | None = None,
        id: list[str] | None = None,
        only_default: bool | None = None,
    ) -> Any:
        """Search resolutions.

        `GET /rest/api/3/resolution/search`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_resolution(self, id: str, replace_with: str) -> Any:
        """Delete resolution.

        `DELETE /rest/api/3/resolution/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_resolution(self, id: str) -> Any:
        """Get resolution.

        `GET /rest/api/3/resolution/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_resolution(self, id: str, body: dict[str, Any]) -> Any:
        """Update resolution.

        `PUT /rest/api/3/resolution/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_project_roles(self) -> Any:
        """Get all project roles.

        `GET /rest/api/3/role`
        """
        raise NotImplementedError

    @capability()
    def create_project_role(self, body: dict[str, Any]) -> Any:
        """Create project role.

        `POST /rest/api/3/role`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_role(self, id: int, swap: int | None = None) -> Any:
        """Delete project role.

        `DELETE /rest/api/3/role/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_role_by_id(self, id: int) -> Any:
        """Get project role by ID.

        `GET /rest/api/3/role/{id}`
        """
        raise NotImplementedError

    @capability()
    def partial_update_project_role(self, id: int, body: dict[str, Any]) -> Any:
        """Partial update project role.

        `POST /rest/api/3/role/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def fully_update_project_role(self, id: int, body: dict[str, Any]) -> Any:
        """Fully update project role.

        `PUT /rest/api/3/role/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_role_actors_from_role(
        self,
        id: int,
        user: str | None = None,
        group_id: str | None = None,
        group: str | None = None,
    ) -> Any:
        """Delete default actors from project role.

        `DELETE /rest/api/3/role/{id}/actors`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_role_actors_for_role(self, id: int) -> Any:
        """Get default actors for project role.

        `GET /rest/api/3/role/{id}/actors`
        """
        raise NotImplementedError

    @capability()
    def add_project_role_actors_to_role(self, id: int, body: dict[str, Any]) -> Any:
        """Add default actors to project role.

        `POST /rest/api/3/role/{id}/actors`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_screens(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        id: list[int] | None = None,
        query_string: str | None = None,
        scope: list[str] | None = None,
        order_by: str | None = None,
    ) -> Any:
        """Get screens.

        `GET /rest/api/3/screens`
        """
        raise NotImplementedError

    @capability()
    def create_screen(self, body: dict[str, Any]) -> Any:
        """Create screen.

        `POST /rest/api/3/screens`
        """
        raise NotImplementedError

    @capability()
    def add_field_to_default_screen(self, field_id: str) -> Any:
        """Add field to default screen.

        `POST /rest/api/3/screens/addToDefault/{fieldId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_bulk_screen_tabs(
        self,
        screen_id: list[int] | None = None,
        tab_id: list[int] | None = None,
        start_at: int | None = None,
        max_result: int | None = None,
    ) -> Any:
        """Get bulk screen tabs.

        `GET /rest/api/3/screens/tabs`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_screen(self, screen_id: int) -> Any:
        """Delete screen.

        `DELETE /rest/api/3/screens/{screenId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_screen(self, screen_id: int, body: dict[str, Any]) -> Any:
        """Update screen.

        `PUT /rest/api/3/screens/{screenId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_available_screen_fields(self, screen_id: int) -> Any:
        """Get available screen fields.

        `GET /rest/api/3/screens/{screenId}/availableFields`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_screen_tabs(self, screen_id: int, project_key: str | None = None) -> Any:
        """Get all screen tabs.

        `GET /rest/api/3/screens/{screenId}/tabs`
        """
        raise NotImplementedError

    @capability()
    def add_screen_tab(self, screen_id: int, body: dict[str, Any]) -> Any:
        """Create screen tab.

        `POST /rest/api/3/screens/{screenId}/tabs`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_screen_tab(self, screen_id: int, tab_id: int) -> Any:
        """Delete screen tab.

        `DELETE /rest/api/3/screens/{screenId}/tabs/{tabId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def rename_screen_tab(self, screen_id: int, tab_id: int, body: dict[str, Any]) -> Any:
        """Update screen tab.

        `PUT /rest/api/3/screens/{screenId}/tabs/{tabId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_screen_tab_fields(
        self, screen_id: int, tab_id: int, project_key: str | None = None
    ) -> Any:
        """Get all screen tab fields.

        `GET /rest/api/3/screens/{screenId}/tabs/{tabId}/fields`
        """
        raise NotImplementedError

    @capability()
    def add_screen_tab_field(
        self,
        screen_id: int,
        tab_id: int,
        body: dict[str, Any],
        skip_field_association: bool | None = None,
    ) -> Any:
        """Add screen tab field.

        `POST /rest/api/3/screens/{screenId}/tabs/{tabId}/fields`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_screen_tab_field(self, screen_id: int, tab_id: int, id: str) -> Any:
        """Remove screen tab field.

        `DELETE /rest/api/3/screens/{screenId}/tabs/{tabId}/fields/{id}`
        """
        raise NotImplementedError

    @capability()
    def move_screen_tab_field(
        self, screen_id: int, tab_id: int, id: str, body: dict[str, Any]
    ) -> Any:
        """Move screen tab field.

        `POST /rest/api/3/screens/{screenId}/tabs/{tabId}/fields/{id}/move`
        """
        raise NotImplementedError

    @capability()
    def move_screen_tab(self, screen_id: int, tab_id: int, pos: int) -> Any:
        """Move screen tab.

        `POST /rest/api/3/screens/{screenId}/tabs/{tabId}/move/{pos}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_screen_schemes(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        id: list[int] | None = None,
        expand: str | None = None,
        query_string: str | None = None,
        order_by: str | None = None,
    ) -> Any:
        """Get screen schemes.

        `GET /rest/api/3/screenscheme`
        """
        raise NotImplementedError

    @capability()
    def create_screen_scheme(self, body: dict[str, Any]) -> Any:
        """Create screen scheme.

        `POST /rest/api/3/screenscheme`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_screen_scheme(self, screen_scheme_id: str) -> Any:
        """Delete screen scheme.

        `DELETE /rest/api/3/screenscheme/{screenSchemeId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_screen_scheme(self, screen_scheme_id: str, body: dict[str, Any]) -> Any:
        """Update screen scheme.

        `PUT /rest/api/3/screenscheme/{screenSchemeId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_for_issues_using_jql(
        self,
        jql: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
        validate_query: str | None = None,
        fields: list[str] | None = None,
        expand: str | None = None,
        properties: list[str] | None = None,
        fields_by_keys: bool | None = None,
        fail_fast: bool | None = None,
    ) -> Any:
        """Currently being removed. Search for issues using JQL (GET). Deprecated.

        `GET /rest/api/3/search`
        """
        raise NotImplementedError

    @capability()
    def search_for_issues_using_jql_post(self, body: dict[str, Any]) -> Any:
        """Currently being removed. Search for issues using JQL (POST). Deprecated.

        `POST /rest/api/3/search`
        """
        raise NotImplementedError

    @capability()
    def count_issues(self, body: dict[str, Any]) -> Any:
        """Count issues using JQL.

        `POST /rest/api/3/search/approximate-count`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_and_reconsile_issues_using_jql(
        self,
        jql: str | None = None,
        next_page_token: str | None = None,
        max_results: int | None = None,
        fields: list[str] | None = None,
        expand: str | None = None,
        properties: list[str] | None = None,
        fields_by_keys: bool | None = None,
        fail_fast: bool | None = None,
        reconcile_issues: list[int] | None = None,
        include_archived_projects: bool | None = None,
    ) -> Any:
        """Search for issues using JQL enhanced search (GET).

        `GET /rest/api/3/search/jql`
        """
        raise NotImplementedError

    @capability()
    def search_and_reconsile_issues_using_jql_post(self, body: dict[str, Any]) -> Any:
        """Search for issues using JQL enhanced search (POST).

        `POST /rest/api/3/search/jql`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_security_level(self, id: str) -> Any:
        """Get issue security level.

        `GET /rest/api/3/securitylevel/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_server_info(self) -> Any:
        """Get Jira instance info.

        `GET /rest/api/3/serverInfo`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_issue_navigator_default_columns(self) -> Any:
        """Get issue navigator default columns.

        `GET /rest/api/3/settings/columns`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_issue_navigator_default_columns(self, body: dict[str, Any]) -> Any:
        """Set issue navigator default columns.

        `PUT /rest/api/3/settings/columns`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_statuses(self) -> Any:
        """Get all statuses.

        `GET /rest/api/3/status`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_status(self, id_or_name: str) -> Any:
        """Get status.

        `GET /rest/api/3/status/{idOrName}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_status_categories(self) -> Any:
        """Get all status categories.

        `GET /rest/api/3/statuscategory`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_status_category(self, id_or_key: str) -> Any:
        """Get status category.

        `GET /rest/api/3/statuscategory/{idOrKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_statuses_by_id(self, id: list[str]) -> Any:
        """Bulk delete Statuses.

        `DELETE /rest/api/3/statuses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_statuses_by_id(self, id: list[str]) -> Any:
        """Bulk get statuses.

        `GET /rest/api/3/statuses`
        """
        raise NotImplementedError

    @capability()
    def create_statuses(self, body: dict[str, Any]) -> Any:
        """Bulk create statuses.

        `POST /rest/api/3/statuses`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_statuses(self, body: dict[str, Any]) -> Any:
        """Bulk update statuses.

        `PUT /rest/api/3/statuses`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_statuses_by_name(self, name: list[str], project_id: str | None = None) -> Any:
        """Bulk get statuses by name.

        `GET /rest/api/3/statuses/byNames`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search(
        self,
        project_id: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
        search_string: str | None = None,
        status_category: str | None = None,
        include_global_statuses: bool | None = None,
    ) -> Any:
        """Search statuses paginated.

        `GET /rest/api/3/statuses/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_issue_type_usages_for_status(
        self,
        status_id: str,
        project_id: str,
        next_page_token: str | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get issue type usages by status and project.

        `GET /rest/api/3/statuses/{statusId}/project/{projectId}/issueTypeUsages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_usages_for_status(
        self, status_id: str, next_page_token: str | None = None, max_results: int | None = None
    ) -> Any:
        """Get project usages by status.

        `GET /rest/api/3/statuses/{statusId}/projectUsages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_usages_for_status(
        self, status_id: str, next_page_token: str | None = None, max_results: int | None = None
    ) -> Any:
        """Get workflow usages by status.

        `GET /rest/api/3/statuses/{statusId}/workflowUsages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_task(self, task_id: str) -> Any:
        """Get task.

        `GET /rest/api/3/task/{taskId}`
        """
        raise NotImplementedError

    @capability()
    def cancel_task(self, task_id: str) -> Any:
        """Cancel task.

        `POST /rest/api/3/task/{taskId}/cancel`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_ui_modifications(
        self, start_at: int | None = None, max_results: int | None = None, expand: str | None = None
    ) -> Any:
        """Get UI modifications.

        `GET /rest/api/3/uiModifications`
        """
        raise NotImplementedError

    @capability()
    def create_ui_modification(self, body: dict[str, Any]) -> Any:
        """Create UI modification.

        `POST /rest/api/3/uiModifications`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_ui_modification(self, ui_modification_id: str) -> Any:
        """Delete UI modification.

        `DELETE /rest/api/3/uiModifications/{uiModificationId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_ui_modification(self, ui_modification_id: str, body: dict[str, Any]) -> Any:
        """Update UI modification.

        `PUT /rest/api/3/uiModifications/{uiModificationId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_avatars(self, type: str, entity_id: str) -> Any:
        """Get avatars.

        `GET /rest/api/3/universal_avatar/type/{type}/owner/{entityId}`
        """
        raise NotImplementedError

    @capability()
    def store_avatar(
        self,
        type: str,
        entity_id: str,
        size: int,
        body: bytes | str,
        x: int | None = None,
        y: int | None = None,
    ) -> Any:
        """Load avatar.

        `POST /rest/api/3/universal_avatar/type/{type}/owner/{entityId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_avatar(self, type: str, owning_object_id: str, id: int) -> Any:
        """Delete avatar.

        `DELETE /rest/api/3/universal_avatar/type/{type}/owner/{owningObjectId}/avatar/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_avatar_image_by_type(
        self, type: str, size: str | None = None, format: str | None = None
    ) -> Any:
        """Get avatar image by type.

        `GET /rest/api/3/universal_avatar/view/type/{type}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_avatar_image_by_id(
        self, type: str, id: int, size: str | None = None, format: str | None = None
    ) -> Any:
        """Get avatar image by ID.

        `GET /rest/api/3/universal_avatar/view/type/{type}/avatar/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_avatar_image_by_owner(
        self, type: str, entity_id: str, size: str | None = None, format: str | None = None
    ) -> Any:
        """Get avatar image by owner.

        `GET /rest/api/3/universal_avatar/view/type/{type}/owner/{entityId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_user(
        self, account_id: str, username: str | None = None, key: str | None = None
    ) -> Any:
        """Delete user.

        `DELETE /rest/api/3/user`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user(
        self,
        account_id: str | None = None,
        username: str | None = None,
        key: str | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get user.

        `GET /rest/api/3/user`
        """
        raise NotImplementedError

    @capability()
    def create_user(self, body: dict[str, Any]) -> Any:
        """Create user.

        `POST /rest/api/3/user`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_bulk_assignable_users(
        self,
        project_keys: str,
        query: str | None = None,
        username: str | None = None,
        account_id: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Find users assignable to projects.

        `GET /rest/api/3/user/assignable/multiProjectSearch`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_assignable_users(
        self,
        query: str | None = None,
        session_id: str | None = None,
        username: str | None = None,
        account_id: str | None = None,
        project: str | None = None,
        issue_key: str | None = None,
        issue_id: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
        action_descriptor_id: int | None = None,
        recommend: bool | None = None,
        account_type: list[str] | None = None,
        app_type: list[str] | None = None,
    ) -> Any:
        """Find users assignable to issues.

        `GET /rest/api/3/user/assignable/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def bulk_get_users(
        self,
        account_id: list[str],
        start_at: int | None = None,
        max_results: int | None = None,
        username: list[str] | None = None,
        key: list[str] | None = None,
    ) -> Any:
        """Bulk get users.

        `GET /rest/api/3/user/bulk`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def bulk_get_users_migration(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        username: list[str] | None = None,
        key: list[str] | None = None,
    ) -> Any:
        """Get account IDs for users.

        `GET /rest/api/3/user/bulk/migration`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def reset_user_columns(self, account_id: str | None = None, username: str | None = None) -> Any:
        """Reset user default columns.

        `DELETE /rest/api/3/user/columns`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_default_columns(
        self, account_id: str | None = None, username: str | None = None
    ) -> Any:
        """Get user default columns.

        `GET /rest/api/3/user/columns`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_user_columns(self, body: dict[str, Any], account_id: str | None = None) -> Any:
        """Set user default columns.

        `PUT /rest/api/3/user/columns`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_email(self, account_id: str) -> Any:
        """Get user email.

        `GET /rest/api/3/user/email`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_email_bulk(self, account_id: list[str]) -> Any:
        """Get user email bulk.

        `GET /rest/api/3/user/email/bulk`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_groups(
        self, account_id: str, username: str | None = None, key: str | None = None
    ) -> Any:
        """Get user groups.

        `GET /rest/api/3/user/groups`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_users_with_all_permissions(
        self,
        permissions: str,
        query: str | None = None,
        username: str | None = None,
        account_id: str | None = None,
        issue_key: str | None = None,
        project_key: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Find users with permissions.

        `GET /rest/api/3/user/permission/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_users_for_picker(
        self,
        query: str,
        max_results: int | None = None,
        show_avatar: bool | None = None,
        exclude: list[str] | None = None,
        exclude_account_ids: list[str] | None = None,
        avatar_size: str | None = None,
        exclude_connect_users: bool | None = None,
    ) -> Any:
        """Find users for picker.

        `GET /rest/api/3/user/picker`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_property_keys(
        self,
        account_id: str | None = None,
        user_key: str | None = None,
        username: str | None = None,
    ) -> Any:
        """Get user property keys.

        `GET /rest/api/3/user/properties`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_user_property(
        self,
        property_key: str,
        account_id: str | None = None,
        user_key: str | None = None,
        username: str | None = None,
    ) -> Any:
        """Delete user property.

        `DELETE /rest/api/3/user/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_property(
        self,
        property_key: str,
        account_id: str | None = None,
        user_key: str | None = None,
        username: str | None = None,
    ) -> Any:
        """Get user property.

        `GET /rest/api/3/user/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_user_property(
        self,
        property_key: str,
        body: Any,
        account_id: str | None = None,
        user_key: str | None = None,
        username: str | None = None,
    ) -> Any:
        """Set user property.

        `PUT /rest/api/3/user/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_users(
        self,
        query: str | None = None,
        username: str | None = None,
        account_id: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
        property: str | None = None,
    ) -> Any:
        """Find users.

        `GET /rest/api/3/user/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_users_by_query(
        self, query: str, start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Find users by query.

        `GET /rest/api/3/user/search/query`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_user_keys_by_query(
        self, query: str, start_at: int | None = None, max_result: int | None = None
    ) -> Any:
        """Find user keys by query.

        `GET /rest/api/3/user/search/query/key`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def find_users_with_browse_permission(
        self,
        query: str | None = None,
        username: str | None = None,
        account_id: str | None = None,
        issue_key: str | None = None,
        project_key: str | None = None,
        start_at: int | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Find users with browse permission.

        `GET /rest/api/3/user/viewissue/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_users_default(
        self, start_at: int | None = None, max_results: int | None = None, expand: str | None = None
    ) -> Any:
        """Get all users default.

        `GET /rest/api/3/users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_users(
        self, start_at: int | None = None, max_results: int | None = None, expand: str | None = None
    ) -> Any:
        """Get all users.

        `GET /rest/api/3/users/search`
        """
        raise NotImplementedError

    @capability()
    def create_version(self, body: dict[str, Any]) -> Any:
        """Create version.

        `POST /rest/api/3/version`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_version(
        self,
        id: str,
        move_fix_issues_to: str | None = None,
        move_affected_issues_to: str | None = None,
    ) -> Any:
        """Delete version. Deprecated.

        `DELETE /rest/api/3/version/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_version(self, id: str, expand: str | None = None) -> Any:
        """Get version.

        `GET /rest/api/3/version/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_version(self, id: str, body: dict[str, Any]) -> Any:
        """Update version.

        `PUT /rest/api/3/version/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def merge_versions(self, id: str, move_issues_to: str) -> Any:
        """Merge versions.

        `PUT /rest/api/3/version/{id}/mergeto/{moveIssuesTo}`
        """
        raise NotImplementedError

    @capability()
    def move_version(self, id: str, body: dict[str, Any]) -> Any:
        """Move version.

        `POST /rest/api/3/version/{id}/move`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_version_related_issues(self, id: str) -> Any:
        """Get version's related issues count.

        `GET /rest/api/3/version/{id}/relatedIssueCounts`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_related_work(self, id: str) -> Any:
        """Get related work.

        `GET /rest/api/3/version/{id}/relatedwork`
        """
        raise NotImplementedError

    @capability()
    def create_related_work(self, id: str, body: dict[str, Any]) -> Any:
        """Create related work.

        `POST /rest/api/3/version/{id}/relatedwork`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_related_work(self, id: str, body: dict[str, Any]) -> Any:
        """Update related work.

        `PUT /rest/api/3/version/{id}/relatedwork`
        """
        raise NotImplementedError

    @capability()
    def delete_and_replace_version(self, id: str, body: dict[str, Any]) -> Any:
        """Delete and replace version.

        `POST /rest/api/3/version/{id}/removeAndSwap`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_version_unresolved_issues(self, id: str) -> Any:
        """Get version's unresolved issues count.

        `GET /rest/api/3/version/{id}/unresolvedIssueCount`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_related_work(self, version_id: str, related_work_id: str) -> Any:
        """Delete related work.

        `DELETE /rest/api/3/version/{versionId}/relatedwork/{relatedWorkId}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_webhook_by_id(self, body: dict[str, Any]) -> Any:
        """Delete webhooks by ID.

        `DELETE /rest/api/3/webhook`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_dynamic_webhooks_for_app(
        self, start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get dynamic webhooks for app.

        `GET /rest/api/3/webhook`
        """
        raise NotImplementedError

    @capability()
    def register_dynamic_webhooks(self, body: dict[str, Any]) -> Any:
        """Register dynamic webhooks.

        `POST /rest/api/3/webhook`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_failed_webhooks(self, max_results: int | None = None, after: int | None = None) -> Any:
        """Get failed webhooks.

        `GET /rest/api/3/webhook/failed`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def refresh_webhooks(self, body: dict[str, Any]) -> Any:
        """Extend webhook life.

        `PUT /rest/api/3/webhook/refresh`
        """
        raise NotImplementedError

    @capability()
    def read_workflow_from_history(self, body: dict[str, Any]) -> Any:
        """Read workflow version from history.

        `POST /rest/api/3/workflow/history`
        """
        raise NotImplementedError

    @capability()
    def list_workflow_history(self, body: dict[str, Any], expand: str | None = None) -> Any:
        """List workflow history entries.

        `POST /rest/api/3/workflow/history/list`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_transition_rule_configurations(
        self,
        types: list[str],
        start_at: int | None = None,
        max_results: int | None = None,
        keys: list[str] | None = None,
        workflow_names: list[str] | None = None,
        with_tags: list[str] | None = None,
        expand: str | None = None,
    ) -> Any:
        """Get workflow transition rule configurations.

        `GET /rest/api/3/workflow/rule/config`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_workflow_transition_rule_configurations(self, body: dict[str, Any]) -> Any:
        """Update workflow transition rule configurations.

        `PUT /rest/api/3/workflow/rule/config`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workflow_transition_rule_configurations(self, body: dict[str, Any]) -> Any:
        """Delete workflow transition rule configurations.

        `PUT /rest/api/3/workflow/rule/config/delete`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflows_paginated(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        workflow_name: list[str] | None = None,
        expand: str | None = None,
        query_string: str | None = None,
        order_by: str | None = None,
        is_active: bool | None = None,
    ) -> Any:
        """Get workflows paginated. Deprecated.

        `GET /rest/api/3/workflow/search`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_inactive_workflow(self, entity_id: str) -> Any:
        """Delete inactive workflow.

        `DELETE /rest/api/3/workflow/{entityId}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_project_issue_type_usages(
        self,
        workflow_id: str,
        project_id: int,
        next_page_token: str | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get issue types in a project that are using a given workflow.

        `GET /rest/api/3/workflow/{workflowId}/project/{projectId}/issueTypeUsages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_usages_for_workflow(
        self, workflow_id: str, next_page_token: str | None = None, max_results: int | None = None
    ) -> Any:
        """Get projects using a given workflow.

        `GET /rest/api/3/workflow/{workflowId}/projectUsages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_scheme_usages_for_workflow(
        self, workflow_id: str, next_page_token: str | None = None, max_results: int | None = None
    ) -> Any:
        """Get workflow schemes which are using a given workflow.

        `GET /rest/api/3/workflow/{workflowId}/workflowSchemes`
        """
        raise NotImplementedError

    @capability()
    def read_workflows(self, body: dict[str, Any]) -> Any:
        """Bulk get workflows.

        `POST /rest/api/3/workflows`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def workflow_capabilities(
        self,
        workflow_id: str | None = None,
        project_id: str | None = None,
        issue_type_id: str | None = None,
    ) -> Any:
        """Get available workflow capabilities.

        `GET /rest/api/3/workflows/capabilities`
        """
        raise NotImplementedError

    @capability()
    def copy_workflow(self, body: dict[str, Any]) -> Any:
        """Copy workflow.

        `POST /rest/api/3/workflows/copy`
        """
        raise NotImplementedError

    @capability()
    def create_workflows(self, body: dict[str, Any]) -> Any:
        """Bulk create workflows.

        `POST /rest/api/3/workflows/create`
        """
        raise NotImplementedError

    @capability()
    def validate_create_workflows(self, body: dict[str, Any]) -> Any:
        """Validate create workflows.

        `POST /rest/api/3/workflows/create/validation`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_default_editor(self) -> Any:
        """Get the user's default workflow editor. Deprecated.

        `GET /rest/api/3/workflows/defaultEditor`
        """
        raise NotImplementedError

    @capability()
    def read_workflow_previews(self, body: dict[str, Any]) -> Any:
        """Preview workflow.

        `POST /rest/api/3/workflows/preview`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def search_workflows(
        self,
        start_at: int | None = None,
        max_results: int | None = None,
        expand: str | None = None,
        query_string: str | None = None,
        order_by: str | None = None,
        scope: str | None = None,
        is_active: bool | None = None,
        project_id: int | None = None,
    ) -> Any:
        """Search workflows.

        `GET /rest/api/3/workflows/search`
        """
        raise NotImplementedError

    @capability()
    def update_workflows(self, body: dict[str, Any]) -> Any:
        """Bulk update workflows.

        `POST /rest/api/3/workflows/update`
        """
        raise NotImplementedError

    @capability()
    def validate_update_workflows(self, body: dict[str, Any]) -> Any:
        """Validate update workflows.

        `POST /rest/api/3/workflows/update/validation`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_all_workflow_schemes(
        self, start_at: int | None = None, max_results: int | None = None
    ) -> Any:
        """Get all workflow schemes.

        `GET /rest/api/3/workflowscheme`
        """
        raise NotImplementedError

    @capability()
    def create_workflow_scheme(self, body: dict[str, Any]) -> Any:
        """Create workflow scheme.

        `POST /rest/api/3/workflowscheme`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_scheme_project_associations(self, project_id: list[int]) -> Any:
        """Get workflow scheme project associations.

        `GET /rest/api/3/workflowscheme/project`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def assign_scheme_to_project(self, body: dict[str, Any]) -> Any:
        """Assign workflow scheme to project.

        `PUT /rest/api/3/workflowscheme/project`
        """
        raise NotImplementedError

    @capability()
    def switch_workflow_scheme_for_project(self, body: dict[str, Any]) -> Any:
        """Switch workflow scheme for project.

        `POST /rest/api/3/workflowscheme/project/switch`
        """
        raise NotImplementedError

    @capability()
    def read_workflow_schemes(self, body: dict[str, Any]) -> Any:
        """Bulk get workflow schemes.

        `POST /rest/api/3/workflowscheme/read`
        """
        raise NotImplementedError

    @capability()
    def update_schemes(self, body: dict[str, Any]) -> Any:
        """Update workflow scheme.

        `POST /rest/api/3/workflowscheme/update`
        """
        raise NotImplementedError

    @capability()
    def get_required_workflow_scheme_mappings(self, body: dict[str, Any]) -> Any:
        """Get required status mappings for workflow scheme update.

        `POST /rest/api/3/workflowscheme/update/mappings`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workflow_scheme(self, id: int) -> Any:
        """Delete workflow scheme.

        `DELETE /rest/api/3/workflowscheme/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_scheme(self, id: int, return_draft_if_exists: bool | None = None) -> Any:
        """Get workflow scheme.

        `GET /rest/api/3/workflowscheme/{id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_workflow_scheme(self, id: int, body: dict[str, Any]) -> Any:
        """Classic update workflow scheme.

        `PUT /rest/api/3/workflowscheme/{id}`
        """
        raise NotImplementedError

    @capability()
    def create_workflow_scheme_draft_from_parent(self, id: int) -> Any:
        """Create draft workflow scheme.

        `POST /rest/api/3/workflowscheme/{id}/createdraft`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_default_workflow(self, id: int, update_draft_if_needed: bool | None = None) -> Any:
        """Delete default workflow.

        `DELETE /rest/api/3/workflowscheme/{id}/default`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_default_workflow(self, id: int, return_draft_if_exists: bool | None = None) -> Any:
        """Get default workflow.

        `GET /rest/api/3/workflowscheme/{id}/default`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_default_workflow(self, id: int, body: dict[str, Any]) -> Any:
        """Update default workflow.

        `PUT /rest/api/3/workflowscheme/{id}/default`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workflow_scheme_draft(self, id: int) -> Any:
        """Delete draft workflow scheme.

        `DELETE /rest/api/3/workflowscheme/{id}/draft`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_scheme_draft(self, id: int) -> Any:
        """Get draft workflow scheme.

        `GET /rest/api/3/workflowscheme/{id}/draft`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_workflow_scheme_draft(self, id: int, body: dict[str, Any]) -> Any:
        """Update draft workflow scheme.

        `PUT /rest/api/3/workflowscheme/{id}/draft`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_draft_default_workflow(self, id: int) -> Any:
        """Delete draft default workflow.

        `DELETE /rest/api/3/workflowscheme/{id}/draft/default`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_draft_default_workflow(self, id: int) -> Any:
        """Get draft default workflow.

        `GET /rest/api/3/workflowscheme/{id}/draft/default`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_draft_default_workflow(self, id: int, body: dict[str, Any]) -> Any:
        """Update draft default workflow.

        `PUT /rest/api/3/workflowscheme/{id}/draft/default`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workflow_scheme_draft_issue_type(self, id: int, issue_type: str) -> Any:
        """Delete workflow for issue type in draft workflow scheme.

        `DELETE /rest/api/3/workflowscheme/{id}/draft/issuetype/{issueType}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_scheme_draft_issue_type(self, id: int, issue_type: str) -> Any:
        """Get workflow for issue type in draft workflow scheme.

        `GET /rest/api/3/workflowscheme/{id}/draft/issuetype/{issueType}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_workflow_scheme_draft_issue_type(
        self, id: int, issue_type: str, body: dict[str, Any]
    ) -> Any:
        """Set workflow for issue type in draft workflow scheme.

        `PUT /rest/api/3/workflowscheme/{id}/draft/issuetype/{issueType}`
        """
        raise NotImplementedError

    @capability()
    def publish_draft_workflow_scheme(
        self, id: int, body: dict[str, Any], validate_only: bool | None = None
    ) -> Any:
        """Publish draft workflow scheme.

        `POST /rest/api/3/workflowscheme/{id}/draft/publish`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_draft_workflow_mapping(self, id: int, workflow_name: str) -> Any:
        """Delete issue types for workflow in draft workflow scheme.

        `DELETE /rest/api/3/workflowscheme/{id}/draft/workflow`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_draft_workflow(self, id: int, workflow_name: str | None = None) -> Any:
        """Get issue types for workflows in draft workflow scheme.

        `GET /rest/api/3/workflowscheme/{id}/draft/workflow`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_draft_workflow_mapping(
        self, id: int, workflow_name: str, body: dict[str, Any]
    ) -> Any:
        """Set issue types for workflow in workflow scheme.

        `PUT /rest/api/3/workflowscheme/{id}/draft/workflow`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workflow_scheme_issue_type(
        self, id: int, issue_type: str, update_draft_if_needed: bool | None = None
    ) -> Any:
        """Delete workflow for issue type in workflow scheme.

        `DELETE /rest/api/3/workflowscheme/{id}/issuetype/{issueType}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow_scheme_issue_type(
        self, id: int, issue_type: str, return_draft_if_exists: bool | None = None
    ) -> Any:
        """Get workflow for issue type in workflow scheme.

        `GET /rest/api/3/workflowscheme/{id}/issuetype/{issueType}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def set_workflow_scheme_issue_type(self, id: int, issue_type: str, body: dict[str, Any]) -> Any:
        """Set workflow for issue type in workflow scheme.

        `PUT /rest/api/3/workflowscheme/{id}/issuetype/{issueType}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_workflow_mapping(
        self, id: int, workflow_name: str, update_draft_if_needed: bool | None = None
    ) -> Any:
        """Delete issue types for workflow in workflow scheme.

        `DELETE /rest/api/3/workflowscheme/{id}/workflow`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_workflow(
        self, id: int, workflow_name: str | None = None, return_draft_if_exists: bool | None = None
    ) -> Any:
        """Get issue types for workflows in workflow scheme.

        `GET /rest/api/3/workflowscheme/{id}/workflow`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_workflow_mapping(self, id: int, workflow_name: str, body: dict[str, Any]) -> Any:
        """Set issue types for workflow in workflow scheme.

        `PUT /rest/api/3/workflowscheme/{id}/workflow`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_usages_for_workflow_scheme(
        self,
        workflow_scheme_id: str,
        next_page_token: str | None = None,
        max_results: int | None = None,
    ) -> Any:
        """Get projects which are using a given workflow scheme.

        `GET /rest/api/3/workflowscheme/{workflowSchemeId}/projectUsages`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_ids_of_worklogs_deleted_since(self, since: int | None = None) -> Any:
        """Get IDs of deleted worklogs.

        `GET /rest/api/3/worklog/deleted`
        """
        raise NotImplementedError

    @capability()
    def get_worklogs_for_ids(self, body: dict[str, Any], expand: str | None = None) -> Any:
        """Get worklogs.

        `POST /rest/api/3/worklog/list`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_ids_of_worklogs_modified_since(
        self, since: int | None = None, expand: str | None = None
    ) -> Any:
        """Get IDs of updated worklogs.

        `GET /rest/api/3/worklog/updated`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def addon_properties_resource_get_addon_properties_get(self, addon_key: str) -> Any:
        """Get app properties.

        `GET /rest/atlassian-connect/1/addons/{addonKey}/properties`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def addon_properties_resource_delete_addon_property_delete(
        self, addon_key: str, property_key: str
    ) -> Any:
        """Delete app property.

        `DELETE /rest/atlassian-connect/1/addons/{addonKey}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def addon_properties_resource_get_addon_property_get(
        self, addon_key: str, property_key: str
    ) -> Any:
        """Get app property.

        `GET /rest/atlassian-connect/1/addons/{addonKey}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def addon_properties_resource_put_addon_property_put(
        self, addon_key: str, property_key: str, body: Any
    ) -> Any:
        """Set app property.

        `PUT /rest/atlassian-connect/1/addons/{addonKey}/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def dynamic_modules_resource_remove_modules_delete(
        self, module_key: list[str] | None = None
    ) -> Any:
        """Remove modules.

        `DELETE /rest/atlassian-connect/1/app/module/dynamic`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def dynamic_modules_resource_get_modules_get(self) -> Any:
        """Get modules.

        `GET /rest/atlassian-connect/1/app/module/dynamic`
        """
        raise NotImplementedError

    @capability()
    def dynamic_modules_resource_register_modules_post(self, body: dict[str, Any]) -> Any:
        """Register modules.

        `POST /rest/atlassian-connect/1/app/module/dynamic`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def app_issue_field_value_update_resource_update_issue_fields_put(
        self, atlassian_transfer_id: str, body: dict[str, Any]
    ) -> Any:
        """Bulk update custom field value.

        `PUT /rest/atlassian-connect/1/migration/field`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def migration_resource_update_entity_properties_value_put(
        self, entity_type: str, atlassian_transfer_id: str, body: list[dict[str, Any]]
    ) -> Any:
        """Bulk update entity properties.

        `PUT /rest/atlassian-connect/1/migration/properties/{entityType}`
        """
        raise NotImplementedError

    @capability()
    def migration_resource_workflow_rule_search_post(
        self, atlassian_transfer_id: str, body: dict[str, Any]
    ) -> Any:
        """Get workflow transition rule configurations.

        `POST /rest/atlassian-connect/1/migration/workflow/rule/search`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def connect_to_forge_migration_fetch_task_resource_fetch_migration_task_get(
        self, connect_key: str, jira_issue_fields_key: str
    ) -> Any:
        """Get Connect issue field migration task.

        `GET /rest/atlassian-connect/1/migration/{connectKey}/{jiraIssueFieldsKey}/task`
        """
        raise NotImplementedError

    @capability()
    def connect_to_forge_migration_task_submission_resource_submit_task_post(
        self,
        connect_key: str,
        jira_issue_fields_key: str,
        retrigger_completed_migration: bool | None = None,
    ) -> Any:
        """Submit Connect issue field migration task.

        `POST /rest/atlassian-connect/1/migration/{connectKey}/{jiraIssueFieldsKey}/task`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def service_registry_resource_services_get(self, service_ids: list[str]) -> Any:
        """Retrieve the attributes of service registries.

        `GET /rest/atlassian-connect/1/service-registry`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_forge_app_property_keys(self) -> Any:
        """Get app property keys (Forge).

        `GET /rest/forge/1/app/properties`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_forge_app_property(self, property_key: str) -> Any:
        """Delete app property (Forge).

        `DELETE /rest/forge/1/app/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_forge_app_property(self, property_key: str) -> Any:
        """Get app property (Forge).

        `GET /rest/forge/1/app/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def put_forge_app_property(self, property_key: str, body: Any) -> Any:
        """Set app property (Forge).

        `PUT /rest/forge/1/app/properties/{propertyKey}`
        """
        raise NotImplementedError

    @capability()
    def get_worklogs_by_issue_id_and_worklog_id(self, body: dict[str, Any]) -> Any:
        """Get worklogs by issue id and worklog id.

        `POST /rest/internal/api/latest/worklog/bulk`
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
