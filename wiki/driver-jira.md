# Driver `jira`

The Jira Cloud platform REST API.

Package `skein-drivers-jira` · interface 1

## How to use

```toml
# skein.toml
[drivers.jira]
use = "skein_drivers_jira:JiraApi"
```

```yaml
# config/drivers/jira.yaml
base_url: https://your-site.atlassian.net
email: you@example.com
```

The API token comes from the environment: `SKEIN_DRIVERS__JIRA__TOKEN`. Other ways to log in, long texts, pages and what is not here: [docs/jira.md](../docs/jira.md).

## About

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

## Capabilities

### `start_batch(body: dict[str, typing.Any]) -> Any`

Bulk start agent sessions (batch).

`POST /rest/api/3/agents/bulk/invoke/batch`

- Flags: neither
- A step that uses it is safe: no

### `start_uniform(body: dict[str, typing.Any]) -> Any`

Bulk start agent sessions (uniform).

`POST /rest/api/3/agents/bulk/invoke/uniform`

- Flags: neither
- A step that uses it is safe: no

### `search_agent_sessions(body: dict[str, typing.Any]) -> Any`

Search agent sessions on work items.

`POST /rest/api/3/agents/sessions/search`

- Flags: neither
- A step that uses it is safe: no

### `get_banner() -> Any`

Get announcement banner configuration.

`GET /rest/api/3/announcementBanner`

- Flags: read-only
- A step that uses it is safe: yes

### `set_banner(body: dict[str, typing.Any]) -> Any`

Update announcement banner configuration.

`PUT /rest/api/3/announcementBanner`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_custom_fields_configurations(body: dict[str, typing.Any], id: list[int] | None = None, field_context_id: list[int] | None = None, issue_id: int | None = None, project_key_or_id: str | None = None, issue_type_id: str | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Bulk get custom field configurations.

`POST /rest/api/3/app/field/context/configuration/list`

- Flags: neither
- A step that uses it is safe: no

### `update_multiple_custom_field_values(body: dict[str, typing.Any], generate_changelog: bool | None = None, generate_app_events: bool | None = None) -> Any`

Update custom fields.

`POST /rest/api/3/app/field/value`

- Flags: neither
- A step that uses it is safe: no

### `get_custom_field_configuration(field_id_or_key: str, id: list[int] | None = None, field_context_id: list[int] | None = None, issue_id: int | None = None, project_key_or_id: str | None = None, issue_type_id: str | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Get custom field configurations.

`GET /rest/api/3/app/field/{fieldIdOrKey}/context/configuration`

- Flags: read-only
- A step that uses it is safe: yes

### `update_custom_field_configuration(field_id_or_key: str, body: dict[str, typing.Any]) -> Any`

Update custom field configurations.

`PUT /rest/api/3/app/field/{fieldIdOrKey}/context/configuration`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_custom_field_value(field_id_or_key: str, body: dict[str, typing.Any], generate_changelog: bool | None = None, generate_app_events: bool | None = None) -> Any`

Update custom field value.

`PUT /rest/api/3/app/field/{fieldIdOrKey}/value`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_application_property(key: str | None = None, permission_level: str | None = None, key_filter: str | None = None) -> Any`

Get application property.

`GET /rest/api/3/application-properties`

- Flags: read-only
- A step that uses it is safe: yes

### `get_advanced_settings() -> Any`

Get advanced settings.

`GET /rest/api/3/application-properties/advanced-settings`

- Flags: read-only
- A step that uses it is safe: yes

### `set_application_property(id: str, body: dict[str, typing.Any]) -> Any`

Set application property.

`PUT /rest/api/3/application-properties/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_all_application_roles() -> Any`

Get all application roles.

`GET /rest/api/3/applicationrole`

- Flags: read-only
- A step that uses it is safe: yes

### `get_application_role(key: str) -> Any`

Get application role.

`GET /rest/api/3/applicationrole/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_attachment_content(id: str, redirect: bool | None = None) -> Any`

Get attachment content.

`GET /rest/api/3/attachment/content/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_attachment_meta() -> Any`

Get Jira attachment settings.

`GET /rest/api/3/attachment/meta`

- Flags: read-only
- A step that uses it is safe: yes

### `get_attachment_thumbnail(id: str, redirect: bool | None = None, fallback_to_default: bool | None = None, width: int | None = None, height: int | None = None) -> Any`

Get attachment thumbnail.

`GET /rest/api/3/attachment/thumbnail/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `remove_attachment(id: str) -> Any`

Delete attachment.

`DELETE /rest/api/3/attachment/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_attachment(id: str) -> Any`

Get attachment metadata.

`GET /rest/api/3/attachment/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `expand_attachment_for_humans(id: str) -> Any`

Get all metadata for an expanded attachment.

`GET /rest/api/3/attachment/{id}/expand/human`

- Flags: read-only
- A step that uses it is safe: yes

### `expand_attachment_for_machines(id: str) -> Any`

Get contents metadata for an expanded attachment.

`GET /rest/api/3/attachment/{id}/expand/raw`

- Flags: read-only
- A step that uses it is safe: yes

### `get_audit_records(offset: int | None = None, limit: int | None = None, filter: str | None = None, from_: str | None = None, to: str | None = None) -> Any`

Get audit records. Deprecated.

`GET /rest/api/3/auditing/record`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_system_avatars(type: str) -> Any`

Get system avatars by type.

`GET /rest/api/3/avatar/{type}/system`

- Flags: read-only
- A step that uses it is safe: yes

### `submit_bulk_delete(body: dict[str, typing.Any]) -> Any`

Bulk delete issues.

`POST /rest/api/3/bulk/issues/delete`

- Flags: neither
- A step that uses it is safe: no

### `get_bulk_editable_fields(issue_ids_or_keys: str, search_text: str | None = None, ending_before: str | None = None, starting_after: str | None = None) -> Any`

Get bulk editable fields.

`GET /rest/api/3/bulk/issues/fields`

- Flags: read-only
- A step that uses it is safe: yes

### `submit_bulk_edit(body: dict[str, typing.Any]) -> Any`

Bulk edit issues.

`POST /rest/api/3/bulk/issues/fields`

- Flags: neither
- A step that uses it is safe: no

### `submit_bulk_move(body: dict[str, typing.Any]) -> Any`

Bulk move issues.

`POST /rest/api/3/bulk/issues/move`

- Flags: neither
- A step that uses it is safe: no

### `get_available_transitions(issue_ids_or_keys: str, ending_before: str | None = None, starting_after: str | None = None) -> Any`

Get available transitions.

`GET /rest/api/3/bulk/issues/transition`

- Flags: read-only
- A step that uses it is safe: yes

### `submit_bulk_transition(body: dict[str, typing.Any]) -> Any`

Bulk transition issue statuses.

`POST /rest/api/3/bulk/issues/transition`

- Flags: neither
- A step that uses it is safe: no

### `submit_bulk_unwatch(body: dict[str, typing.Any]) -> Any`

Bulk unwatch issues.

`POST /rest/api/3/bulk/issues/unwatch`

- Flags: neither
- A step that uses it is safe: no

### `submit_bulk_watch(body: dict[str, typing.Any]) -> Any`

Bulk watch issues.

`POST /rest/api/3/bulk/issues/watch`

- Flags: neither
- A step that uses it is safe: no

### `get_bulk_operation_progress(task_id: str) -> Any`

Get bulk issue operation progress.

`GET /rest/api/3/bulk/queue/{taskId}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_bulk_changelogs(body: dict[str, typing.Any]) -> Any`

Bulk fetch changelogs.

`POST /rest/api/3/changelog/bulkfetch`

- Flags: neither
- A step that uses it is safe: no

### `get_all_user_data_classification_levels(status: list[str] | None = None, order_by: str | None = None) -> Any`

Get all classification levels.

`GET /rest/api/3/classification-levels`

- Flags: read-only
- A step that uses it is safe: yes

### `get_comments_by_ids(body: dict[str, typing.Any], expand: str | None = None) -> Any`

Get comments by IDs.

`POST /rest/api/3/comment/list`

- Flags: neither
- A step that uses it is safe: no

### `get_comment_property_keys(comment_id: str) -> Any`

Get comment property keys.

`GET /rest/api/3/comment/{commentId}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_comment_property(comment_id: str, property_key: str) -> Any`

Delete comment property.

`DELETE /rest/api/3/comment/{commentId}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_comment_property(comment_id: str, property_key: str) -> Any`

Get comment property.

`GET /rest/api/3/comment/{commentId}/properties/{propertyKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_comment_property(comment_id: str, property_key: str, body: Any) -> Any`

Set comment property.

`PUT /rest/api/3/comment/{commentId}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `find_components_for_projects(project_ids_or_keys: list[str] | None = None, start_at: int | None = None, max_results: int | None = None, order_by: str | None = None, query: str | None = None) -> Any`

Find components for projects.

`GET /rest/api/3/component`

- Flags: read-only
- A step that uses it is safe: yes

### `create_component(body: dict[str, typing.Any]) -> Any`

Create component.

`POST /rest/api/3/component`

- Flags: neither
- A step that uses it is safe: no

### `delete_component(id: str, move_issues_to: str | None = None) -> Any`

Delete component.

`DELETE /rest/api/3/component/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_component(id: str) -> Any`

Get component.

`GET /rest/api/3/component/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_component(id: str, body: dict[str, typing.Any]) -> Any`

Update component.

`PUT /rest/api/3/component/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_component_related_issues(id: str) -> Any`

Get component issues count.

`GET /rest/api/3/component/{id}/relatedIssueCounts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_field_association_schemes(project_id: list[int] | None = None, query: str | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Get field schemes.

`GET /rest/api/3/config/fieldschemes`

- Flags: read-only
- A step that uses it is safe: yes

### `create_field_association_scheme(body: dict[str, typing.Any]) -> Any`

Create field scheme.

`POST /rest/api/3/config/fieldschemes`

- Flags: neither
- A step that uses it is safe: no

### `remove_fields_associated_with_schemes(body: dict[str, typing.Any]) -> Any`

Remove fields associated with field schemes.

`DELETE /rest/api/3/config/fieldschemes/fields`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_fields_associated_with_schemes(body: dict[str, typing.Any]) -> Any`

Update fields associated with field schemes.

`PUT /rest/api/3/config/fieldschemes/fields`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_field_association_scheme_item_parameters(body: dict[str, typing.Any]) -> Any`

Remove field parameters.

`DELETE /rest/api/3/config/fieldschemes/fields/parameters`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_field_association_scheme_item_parameters(body: dict[str, typing.Any]) -> Any`

Update field parameters.

`PUT /rest/api/3/config/fieldschemes/fields/parameters`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_with_field_schemes(project_id: list[int], start_at: int | None = None, max_results: int | None = None) -> Any`

Get projects with field schemes.

`GET /rest/api/3/config/fieldschemes/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `associate_projects_to_field_association_schemes(body: dict[str, typing.Any]) -> Any`

Associate projects to field schemes.

`PUT /rest/api/3/config/fieldschemes/projects`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_field_association_scheme(id: int) -> Any`

Delete a field scheme.

`DELETE /rest/api/3/config/fieldschemes/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_field_association_scheme_by_id(id: int) -> Any`

Get field scheme.

`GET /rest/api/3/config/fieldschemes/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_field_association_scheme(id: int, body: dict[str, typing.Any]) -> Any`

Update field scheme.

`PUT /rest/api/3/config/fieldschemes/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `clone_field_association_scheme(id: int, body: dict[str, typing.Any]) -> Any`

Clone field scheme.

`POST /rest/api/3/config/fieldschemes/{id}/clone`

- Flags: neither
- A step that uses it is safe: no

### `search_field_association_scheme_fields(id: int, start_at: int | None = None, max_results: int | None = None, field_id: list[str] | None = None) -> Any`

Search field scheme fields.

`GET /rest/api/3/config/fieldschemes/{id}/fields`

- Flags: read-only
- A step that uses it is safe: yes

### `get_field_association_scheme_item_parameters(id: int, field_id: str) -> Any`

Get field parameters.

`GET /rest/api/3/config/fieldschemes/{id}/fields/{fieldId}/parameters`

- Flags: read-only
- A step that uses it is safe: yes

### `search_field_association_scheme_projects(id: int, start_at: int | None = None, max_results: int | None = None, project_id: list[int] | None = None, query: str | None = None) -> Any`

Search field scheme projects.

`GET /rest/api/3/config/fieldschemes/{id}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `get_configuration() -> Any`

Get global settings.

`GET /rest/api/3/configuration`

- Flags: read-only
- A step that uses it is safe: yes

### `get_selected_time_tracking_implementation() -> Any`

Get selected time tracking provider.

`GET /rest/api/3/configuration/timetracking`

- Flags: read-only
- A step that uses it is safe: yes

### `select_time_tracking_implementation(body: dict[str, typing.Any]) -> Any`

Select time tracking provider.

`PUT /rest/api/3/configuration/timetracking`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_available_time_tracking_implementations() -> Any`

Get all time tracking providers.

`GET /rest/api/3/configuration/timetracking/list`

- Flags: read-only
- A step that uses it is safe: yes

### `get_shared_time_tracking_configuration() -> Any`

Get time tracking settings.

`GET /rest/api/3/configuration/timetracking/options`

- Flags: read-only
- A step that uses it is safe: yes

### `set_shared_time_tracking_configuration(body: dict[str, typing.Any]) -> Any`

Set time tracking settings.

`PUT /rest/api/3/configuration/timetracking/options`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_custom_field_option(id: str) -> Any`

Get custom field option.

`GET /rest/api/3/customFieldOption/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_dashboards(filter: str | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Get all dashboards.

`GET /rest/api/3/dashboard`

- Flags: read-only
- A step that uses it is safe: yes

### `create_dashboard(body: dict[str, typing.Any], extend_admin_permissions: bool | None = None) -> Any`

Create dashboard.

`POST /rest/api/3/dashboard`

- Flags: neither
- A step that uses it is safe: no

### `bulk_edit_dashboards(body: dict[str, typing.Any]) -> Any`

Bulk edit dashboards.

`PUT /rest/api/3/dashboard/bulk/edit`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_all_available_dashboard_gadgets() -> Any`

Get available gadgets.

`GET /rest/api/3/dashboard/gadgets`

- Flags: read-only
- A step that uses it is safe: yes

### `get_dashboards_paginated(dashboard_name: str | None = None, account_id: str | None = None, owner: str | None = None, groupname: str | None = None, group_id: str | None = None, project_id: int | None = None, order_by: str | None = None, start_at: int | None = None, max_results: int | None = None, status: str | None = None, expand: str | None = None) -> Any`

Search for dashboards.

`GET /rest/api/3/dashboard/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_gadgets(dashboard_id: int, module_key: list[str] | None = None, uri: list[str] | None = None, gadget_id: list[int] | None = None) -> Any`

Get gadgets.

`GET /rest/api/3/dashboard/{dashboardId}/gadget`

- Flags: read-only
- A step that uses it is safe: yes

### `add_gadget(dashboard_id: int, body: dict[str, typing.Any]) -> Any`

Add gadget to dashboard.

`POST /rest/api/3/dashboard/{dashboardId}/gadget`

- Flags: neither
- A step that uses it is safe: no

### `remove_gadget(dashboard_id: int, gadget_id: int) -> Any`

Remove gadget from dashboard.

`DELETE /rest/api/3/dashboard/{dashboardId}/gadget/{gadgetId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_gadget(dashboard_id: int, gadget_id: int, body: dict[str, typing.Any]) -> Any`

Update gadget on dashboard.

`PUT /rest/api/3/dashboard/{dashboardId}/gadget/{gadgetId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_dashboard_item_property_keys(dashboard_id: str, item_id: str) -> Any`

Get dashboard item property keys.

`GET /rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_dashboard_item_property(dashboard_id: str, item_id: str, property_key: str) -> Any`

Delete dashboard item property.

`DELETE /rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_dashboard_item_property(dashboard_id: str, item_id: str, property_key: str) -> Any`

Get dashboard item property.

`GET /rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties/{propertyKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_dashboard_item_property(dashboard_id: str, item_id: str, property_key: str, body: Any) -> Any`

Set dashboard item property.

`PUT /rest/api/3/dashboard/{dashboardId}/items/{itemId}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_dashboard(id: str) -> Any`

Delete dashboard.

`DELETE /rest/api/3/dashboard/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_dashboard(id: str) -> Any`

Get dashboard.

`GET /rest/api/3/dashboard/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_dashboard(id: str, body: dict[str, typing.Any], extend_admin_permissions: bool | None = None) -> Any`

Update dashboard.

`PUT /rest/api/3/dashboard/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `copy_dashboard(id: str, body: dict[str, typing.Any], extend_admin_permissions: bool | None = None) -> Any`

Copy dashboard.

`POST /rest/api/3/dashboard/{id}/copy`

- Flags: neither
- A step that uses it is safe: no

### `get_policy() -> Any`

Get data policy for the workspace.

`GET /rest/api/3/data-policy`

- Flags: read-only
- A step that uses it is safe: yes

### `get_policies(ids: str | None = None) -> Any`

Get data policy for projects.

`GET /rest/api/3/data-policy/project`

- Flags: read-only
- A step that uses it is safe: yes

### `get_events() -> Any`

Get events.

`GET /rest/api/3/events`

- Flags: read-only
- A step that uses it is safe: yes

### `analyse_expression(body: dict[str, typing.Any], check: str | None = None) -> Any`

Analyse Jira expression.

`POST /rest/api/3/expression/analyse`

- Flags: neither
- A step that uses it is safe: no

### `evaluate_jira_expression(body: dict[str, typing.Any], expand: str | None = None) -> Any`

Currently being removed. Evaluate Jira expression. Deprecated.

`POST /rest/api/3/expression/eval`

- Flags: neither
- A step that uses it is safe: no

### `evaluate_jsis_jira_expression(body: dict[str, typing.Any], expand: str | None = None) -> Any`

Evaluate Jira expression using enhanced search API.

`POST /rest/api/3/expression/evaluate`

- Flags: neither
- A step that uses it is safe: no

### `get_fields() -> Any`

Get fields.

`GET /rest/api/3/field`

- Flags: read-only
- A step that uses it is safe: yes

### `create_custom_field(body: dict[str, typing.Any]) -> Any`

Create custom field.

`POST /rest/api/3/field`

- Flags: neither
- A step that uses it is safe: no

### `remove_associations(body: dict[str, typing.Any]) -> Any`

Remove associations.

`DELETE /rest/api/3/field/association`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_associations(body: dict[str, typing.Any]) -> Any`

Create associations.

`PUT /rest/api/3/field/association`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_fields_paginated(start_at: int | None = None, max_results: int | None = None, type: list[str] | None = None, id: list[str] | None = None, query: str | None = None, order_by: str | None = None, expand: str | None = None, project_ids: list[int] | None = None) -> Any`

Get fields paginated.

`GET /rest/api/3/field/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_trashed_fields_paginated(start_at: int | None = None, max_results: int | None = None, id: list[str] | None = None, query: str | None = None, expand: str | None = None, order_by: str | None = None) -> Any`

Get fields in trash paginated.

`GET /rest/api/3/field/search/trashed`

- Flags: read-only
- A step that uses it is safe: yes

### `update_custom_field(field_id: str, body: dict[str, typing.Any]) -> Any`

Update custom field.

`PUT /rest/api/3/field/{fieldId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_field_project_associations(field_id: str, start_at: int | None = None, max_results: int | None = None) -> Any`

Get field project associations.

`GET /rest/api/3/field/{fieldId}/association/project`

- Flags: read-only
- A step that uses it is safe: yes

### `get_contexts_for_field(field_id: str, is_any_issue_type: bool | None = None, is_global_context: bool | None = None, context_id: list[int] | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Get custom field contexts.

`GET /rest/api/3/field/{fieldId}/context`

- Flags: read-only
- A step that uses it is safe: yes

### `create_custom_field_context(field_id: str, body: dict[str, typing.Any]) -> Any`

Create custom field context.

`POST /rest/api/3/field/{fieldId}/context`

- Flags: neither
- A step that uses it is safe: no

### `get_default_values(field_id: str, context_id: list[int] | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Get custom field contexts default values. Deprecated.

`GET /rest/api/3/field/{fieldId}/context/defaultValue`

- Flags: read-only
- A step that uses it is safe: yes

### `set_default_values(field_id: str, body: dict[str, typing.Any]) -> Any`

Set custom field contexts default values. Deprecated.

`PUT /rest/api/3/field/{fieldId}/context/defaultValue`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_context_default_values(field_id: str, context_id: list[int] | None = None, issue_type_id: list[str] | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Get default values for a custom field grouped by context and issue type.

`GET /rest/api/3/field/{fieldId}/context/defaultValues`

- Flags: read-only
- A step that uses it is safe: yes

### `set_context_default_values(field_id: str, body: dict[str, typing.Any]) -> Any`

Set default values for a custom field by context and issue type.

`PUT /rest/api/3/field/{fieldId}/context/defaultValues`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_type_mappings_for_contexts(field_id: str, context_id: list[int] | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Get issue types for custom field context.

`GET /rest/api/3/field/{fieldId}/context/issuetypemapping`

- Flags: read-only
- A step that uses it is safe: yes

### `get_custom_field_contexts_for_projects_and_issue_types(field_id: str, body: dict[str, typing.Any], start_at: int | None = None, max_results: int | None = None) -> Any`

Get custom field contexts for projects and issue types.

`POST /rest/api/3/field/{fieldId}/context/mapping`

- Flags: neither
- A step that uses it is safe: no

### `get_project_context_mapping(field_id: str, context_id: list[int] | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Get project mappings for custom field context.

`GET /rest/api/3/field/{fieldId}/context/projectmapping`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_custom_field_context(field_id: str, context_id: int) -> Any`

Delete custom field context.

`DELETE /rest/api/3/field/{fieldId}/context/{contextId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_custom_field_context(field_id: str, context_id: int, body: dict[str, typing.Any]) -> Any`

Update custom field context.

`PUT /rest/api/3/field/{fieldId}/context/{contextId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `add_issue_types_to_context(field_id: str, context_id: int, body: dict[str, typing.Any]) -> Any`

Add issue types to context.

`PUT /rest/api/3/field/{fieldId}/context/{contextId}/issuetype`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_issue_types_from_context(field_id: str, context_id: int, body: dict[str, typing.Any]) -> Any`

Remove issue types from context.

`POST /rest/api/3/field/{fieldId}/context/{contextId}/issuetype/remove`

- Flags: neither
- A step that uses it is safe: no

### `get_options_for_context(field_id: str, context_id: int, option_id: int | None = None, query: str | None = None, only_options: bool | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Get custom field options (context).

`GET /rest/api/3/field/{fieldId}/context/{contextId}/option`

- Flags: read-only
- A step that uses it is safe: yes

### `create_custom_field_option(field_id: str, context_id: int, body: dict[str, typing.Any]) -> Any`

Create custom field options (context).

`POST /rest/api/3/field/{fieldId}/context/{contextId}/option`

- Flags: neither
- A step that uses it is safe: no

### `update_custom_field_option(field_id: str, context_id: int, body: dict[str, typing.Any]) -> Any`

Update custom field options (context).

`PUT /rest/api/3/field/{fieldId}/context/{contextId}/option`

- Flags: idempotent
- A step that uses it is safe: yes

### `reorder_custom_field_options(field_id: str, context_id: int, body: dict[str, typing.Any]) -> Any`

Reorder custom field options (context).

`PUT /rest/api/3/field/{fieldId}/context/{contextId}/option/move`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_custom_field_option(field_id: str, context_id: int, option_id: int) -> Any`

Delete custom field options (context).

`DELETE /rest/api/3/field/{fieldId}/context/{contextId}/option/{optionId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `replace_custom_field_option(field_id: str, context_id: int, option_id: int, replace_with: int | None = None, jql: str | None = None) -> Any`

Replace custom field options.

`DELETE /rest/api/3/field/{fieldId}/context/{contextId}/option/{optionId}/issue`

- Flags: idempotent
- A step that uses it is safe: yes

### `assign_projects_to_custom_field_context(field_id: str, context_id: int, body: dict[str, typing.Any]) -> Any`

Assign custom field context to projects.

`PUT /rest/api/3/field/{fieldId}/context/{contextId}/project`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_custom_field_context_from_projects(field_id: str, context_id: int, body: dict[str, typing.Any]) -> Any`

Remove custom field context from projects.

`POST /rest/api/3/field/{fieldId}/context/{contextId}/project/remove`

- Flags: neither
- A step that uses it is safe: no

### `get_contexts_for_field_deprecated(field_id: str, start_at: int | None = None, max_results: int | None = None) -> Any`

Get contexts for a field. Deprecated.

`GET /rest/api/3/field/{fieldId}/contexts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_screens_for_field(field_id: str, start_at: int | None = None, max_results: int | None = None, expand: str | None = None) -> Any`

Get screens for a field.

`GET /rest/api/3/field/{fieldId}/screens`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_issue_field_options(field_key: str, start_at: int | None = None, max_results: int | None = None) -> Any`

Get all issue field options.

`GET /rest/api/3/field/{fieldKey}/option`

- Flags: read-only
- A step that uses it is safe: yes

### `create_issue_field_option(field_key: str, body: dict[str, typing.Any]) -> Any`

Create issue field option.

`POST /rest/api/3/field/{fieldKey}/option`

- Flags: neither
- A step that uses it is safe: no

### `get_selectable_issue_field_options(field_key: str, start_at: int | None = None, max_results: int | None = None, project_id: int | None = None) -> Any`

Get selectable issue field options.

`GET /rest/api/3/field/{fieldKey}/option/suggestions/edit`

- Flags: read-only
- A step that uses it is safe: yes

### `get_visible_issue_field_options(field_key: str, start_at: int | None = None, max_results: int | None = None, project_id: int | None = None) -> Any`

Get visible issue field options.

`GET /rest/api/3/field/{fieldKey}/option/suggestions/search`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_issue_field_option(field_key: str, option_id: int) -> Any`

Delete issue field option.

`DELETE /rest/api/3/field/{fieldKey}/option/{optionId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_field_option(field_key: str, option_id: int) -> Any`

Get issue field option.

`GET /rest/api/3/field/{fieldKey}/option/{optionId}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_issue_field_option(field_key: str, option_id: int, body: dict[str, typing.Any]) -> Any`

Update issue field option.

`PUT /rest/api/3/field/{fieldKey}/option/{optionId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `replace_issue_field_option(field_key: str, option_id: int, replace_with: int | None = None, jql: str | None = None, override_screen_security: bool | None = None, override_editable_flag: bool | None = None) -> Any`

Replace issue field option.

`DELETE /rest/api/3/field/{fieldKey}/option/{optionId}/issue`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_custom_field(id: str) -> Any`

Delete custom field.

`DELETE /rest/api/3/field/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `restore_custom_field(id: str) -> Any`

Restore custom field from trash.

`POST /rest/api/3/field/{id}/restore`

- Flags: neither
- A step that uses it is safe: no

### `trash_custom_field(id: str) -> Any`

Move custom field to trash.

`POST /rest/api/3/field/{id}/trash`

- Flags: neither
- A step that uses it is safe: no

### `get_all_field_configurations(start_at: int | None = None, max_results: int | None = None, id: list[int] | None = None, is_default: bool | None = None, query: str | None = None) -> Any`

Get all field configurations. Deprecated.

`GET /rest/api/3/fieldconfiguration`

- Flags: read-only
- A step that uses it is safe: yes

### `create_field_configuration(body: dict[str, typing.Any]) -> Any`

Create field configuration. Deprecated.

`POST /rest/api/3/fieldconfiguration`

- Flags: neither
- A step that uses it is safe: no

### `delete_field_configuration(id: int) -> Any`

Delete field configuration. Deprecated.

`DELETE /rest/api/3/fieldconfiguration/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_field_configuration(id: int, body: dict[str, typing.Any]) -> Any`

Update field configuration. Deprecated.

`PUT /rest/api/3/fieldconfiguration/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_field_configuration_items(id: int, start_at: int | None = None, max_results: int | None = None) -> Any`

Get field configuration items. Deprecated.

`GET /rest/api/3/fieldconfiguration/{id}/fields`

- Flags: read-only
- A step that uses it is safe: yes

### `update_field_configuration_items(id: int, body: dict[str, typing.Any]) -> Any`

Update field configuration items. Deprecated.

`PUT /rest/api/3/fieldconfiguration/{id}/fields`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_all_field_configuration_schemes(start_at: int | None = None, max_results: int | None = None, id: list[int] | None = None) -> Any`

Get all field configuration schemes. Deprecated.

`GET /rest/api/3/fieldconfigurationscheme`

- Flags: read-only
- A step that uses it is safe: yes

### `create_field_configuration_scheme(body: dict[str, typing.Any]) -> Any`

Create field configuration scheme. Deprecated.

`POST /rest/api/3/fieldconfigurationscheme`

- Flags: neither
- A step that uses it is safe: no

### `get_field_configuration_scheme_mappings(start_at: int | None = None, max_results: int | None = None, field_configuration_scheme_id: list[int] | None = None) -> Any`

Get field configuration issue type items. Deprecated.

`GET /rest/api/3/fieldconfigurationscheme/mapping`

- Flags: read-only
- A step that uses it is safe: yes

### `get_field_configuration_scheme_project_mapping(project_id: list[int], start_at: int | None = None, max_results: int | None = None) -> Any`

Get field configuration schemes for projects. Deprecated.

`GET /rest/api/3/fieldconfigurationscheme/project`

- Flags: read-only
- A step that uses it is safe: yes

### `assign_field_configuration_scheme_to_project(body: dict[str, typing.Any]) -> Any`

Assign field configuration scheme to project. Deprecated.

`PUT /rest/api/3/fieldconfigurationscheme/project`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_field_configuration_scheme(id: int) -> Any`

Delete field configuration scheme. Deprecated.

`DELETE /rest/api/3/fieldconfigurationscheme/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_field_configuration_scheme(id: int, body: dict[str, typing.Any]) -> Any`

Update field configuration scheme. Deprecated.

`PUT /rest/api/3/fieldconfigurationscheme/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `set_field_configuration_scheme_mapping(id: int, body: dict[str, typing.Any]) -> Any`

Assign issue types to field configurations. Deprecated.

`PUT /rest/api/3/fieldconfigurationscheme/{id}/mapping`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_issue_types_from_global_field_configuration_scheme(id: int, body: dict[str, typing.Any]) -> Any`

Remove issue types from field configuration scheme. Deprecated.

`POST /rest/api/3/fieldconfigurationscheme/{id}/mapping/delete`

- Flags: neither
- A step that uses it is safe: no

### `create_filter(body: dict[str, typing.Any], expand: str | None = None, override_share_permissions: bool | None = None) -> Any`

Create filter.

`POST /rest/api/3/filter`

- Flags: neither
- A step that uses it is safe: no

### `get_default_share_scope() -> Any`

Get default share scope.

`GET /rest/api/3/filter/defaultShareScope`

- Flags: read-only
- A step that uses it is safe: yes

### `set_default_share_scope(body: dict[str, typing.Any]) -> Any`

Set default share scope.

`PUT /rest/api/3/filter/defaultShareScope`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_favourite_filters(expand: str | None = None) -> Any`

Get favorite filters.

`GET /rest/api/3/filter/favourite`

- Flags: read-only
- A step that uses it is safe: yes

### `get_my_filters(expand: str | None = None, include_favourites: bool | None = None) -> Any`

Get my filters.

`GET /rest/api/3/filter/my`

- Flags: read-only
- A step that uses it is safe: yes

### `get_filters_paginated(filter_name: str | None = None, account_id: str | None = None, owner: str | None = None, groupname: str | None = None, group_id: str | None = None, project_id: int | None = None, id: list[int] | None = None, order_by: str | None = None, start_at: int | None = None, max_results: int | None = None, expand: str | None = None, override_share_permissions: bool | None = None, is_substring_match: bool | None = None) -> Any`

Search for filters.

`GET /rest/api/3/filter/search`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_filter(id: int) -> Any`

Delete filter.

`DELETE /rest/api/3/filter/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_filter(id: int, expand: str | None = None, override_share_permissions: bool | None = None) -> Any`

Get filter.

`GET /rest/api/3/filter/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_filter(id: int, body: dict[str, typing.Any], expand: str | None = None, override_share_permissions: bool | None = None) -> Any`

Update filter.

`PUT /rest/api/3/filter/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `reset_columns(id: int) -> Any`

Reset columns.

`DELETE /rest/api/3/filter/{id}/columns`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_columns(id: int) -> Any`

Get columns.

`GET /rest/api/3/filter/{id}/columns`

- Flags: read-only
- A step that uses it is safe: yes

### `set_columns(id: int, body: dict[str, typing.Any]) -> Any`

Set columns.

`PUT /rest/api/3/filter/{id}/columns`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_favourite_for_filter(id: int, expand: str | None = None) -> Any`

Remove filter as favorite.

`DELETE /rest/api/3/filter/{id}/favourite`

- Flags: idempotent
- A step that uses it is safe: yes

### `set_favourite_for_filter(id: int, expand: str | None = None) -> Any`

Add filter as favorite.

`PUT /rest/api/3/filter/{id}/favourite`

- Flags: idempotent
- A step that uses it is safe: yes

### `change_filter_owner(id: int, body: dict[str, typing.Any]) -> Any`

Change filter owner.

`PUT /rest/api/3/filter/{id}/owner`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_share_permissions(id: int) -> Any`

Get share permissions.

`GET /rest/api/3/filter/{id}/permission`

- Flags: read-only
- A step that uses it is safe: yes

### `add_share_permission(id: int, body: dict[str, typing.Any]) -> Any`

Add share permission.

`POST /rest/api/3/filter/{id}/permission`

- Flags: neither
- A step that uses it is safe: no

### `delete_share_permission(id: int, permission_id: int) -> Any`

Delete share permission.

`DELETE /rest/api/3/filter/{id}/permission/{permissionId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_share_permission(id: int, permission_id: int) -> Any`

Get share permission.

`GET /rest/api/3/filter/{id}/permission/{permissionId}`

- Flags: read-only
- A step that uses it is safe: yes

### `bulk_pin_unpin_projects_async(body: dict[str, typing.Any]) -> Any`

Bulk pin or unpin issue panel to projects.

`POST /rest/api/3/forge/panel/action/bulk/async`

- Flags: neither
- A step that uses it is safe: no

### `get_bulk_pin_status(body: dict[str, typing.Any]) -> Any`

Get issue panel pin status for projects.

`POST /rest/api/3/forge/panel/action/bulk/status`

- Flags: neither
- A step that uses it is safe: no

### `remove_group(groupname: str | None = None, group_id: str | None = None, swap_group: str | None = None, swap_group_id: str | None = None) -> Any`

Remove group.

`DELETE /rest/api/3/group`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_group(groupname: str | None = None, group_id: str | None = None, expand: str | None = None) -> Any`

Get group. Deprecated.

`GET /rest/api/3/group`

- Flags: read-only
- A step that uses it is safe: yes

### `create_group(body: dict[str, typing.Any]) -> Any`

Create group.

`POST /rest/api/3/group`

- Flags: neither
- A step that uses it is safe: no

### `bulk_get_groups(start_at: int | None = None, max_results: int | None = None, group_id: list[str] | None = None, group_name: list[str] | None = None, access_type: str | None = None, application_key: str | None = None) -> Any`

Bulk get groups.

`GET /rest/api/3/group/bulk`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_from_group(groupname: str | None = None, group_id: str | None = None, include_inactive_users: bool | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Get users from group.

`GET /rest/api/3/group/member`

- Flags: read-only
- A step that uses it is safe: yes

### `remove_user_from_group(account_id: str, groupname: str | None = None, group_id: str | None = None, username: str | None = None) -> Any`

Remove user from group.

`DELETE /rest/api/3/group/user`

- Flags: idempotent
- A step that uses it is safe: yes

### `add_user_to_group(body: dict[str, typing.Any], groupname: str | None = None, group_id: str | None = None) -> Any`

Add user to group.

`POST /rest/api/3/group/user`

- Flags: neither
- A step that uses it is safe: no

### `find_groups(account_id: str | None = None, query: str | None = None, exclude: list[str] | None = None, exclude_id: list[str] | None = None, max_results: int | None = None, case_insensitive: bool | None = None, user_name: str | None = None) -> Any`

Find groups.

`GET /rest/api/3/groups/picker`

- Flags: read-only
- A step that uses it is safe: yes

### `find_users_and_groups(query: str, max_results: int | None = None, show_avatar: bool | None = None, field_id: str | None = None, project_id: list[str] | None = None, issue_type_id: list[str] | None = None, avatar_size: str | None = None, case_insensitive: bool | None = None, exclude_connect_addons: bool | None = None, include_ai_agents: bool | None = None) -> Any`

Find users and groups.

`GET /rest/api/3/groupuserpicker`

- Flags: read-only
- A step that uses it is safe: yes

### `get_license() -> Any`

Get license.

`GET /rest/api/3/instance/license`

- Flags: read-only
- A step that uses it is safe: yes

### `get_audit_entries(user_account_id: str | None = None, next_page_token: str | None = None, max_results: int | None = None) -> Any`

Get invalid JQL searches.

`GET /rest/api/3/invalid-jqls-access-log`

- Flags: read-only
- A step that uses it is safe: yes

### `create_issue(body: dict[str, typing.Any], update_history: bool | None = None, prefer_field_associated_errors: bool | None = None) -> Any`

Create issue.

`POST /rest/api/3/issue`

- Flags: neither
- A step that uses it is safe: no

### `archive_issues_async(body: dict[str, typing.Any]) -> Any`

Archive issue(s) by JQL.

`POST /rest/api/3/issue/archive`

- Flags: neither
- A step that uses it is safe: no

### `archive_issues(body: dict[str, typing.Any]) -> Any`

Archive issue(s) by issue ID/key.

`PUT /rest/api/3/issue/archive`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_issues(body: dict[str, typing.Any]) -> Any`

Bulk create issue.

`POST /rest/api/3/issue/bulk`

- Flags: neither
- A step that uses it is safe: no

### `bulk_fetch_issues(body: dict[str, typing.Any]) -> Any`

Bulk fetch issues.

`POST /rest/api/3/issue/bulkfetch`

- Flags: neither
- A step that uses it is safe: no

### `get_create_issue_meta(project_ids: list[str] | None = None, project_keys: list[str] | None = None, issuetype_ids: list[str] | None = None, issuetype_names: list[str] | None = None, expand: str | None = None) -> Any`

Get create issue metadata. Deprecated.

`GET /rest/api/3/issue/createmeta`

- Flags: read-only
- A step that uses it is safe: yes

### `get_create_issue_meta_issue_types(project_id_or_key: str, start_at: int | None = None, max_results: int | None = None) -> Any`

Get create metadata issue types for a project.

`GET /rest/api/3/issue/createmeta/{projectIdOrKey}/issuetypes`

- Flags: read-only
- A step that uses it is safe: yes

### `get_create_issue_meta_issue_type_id(project_id_or_key: str, issue_type_id: str, start_at: int | None = None, max_results: int | None = None) -> Any`

Get create field metadata for a project and issue type id.

`GET /rest/api/3/issue/createmeta/{projectIdOrKey}/issuetypes/{issueTypeId}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_issue_adf_limit_report(is_returning_keys: bool | None = None, field_type: list[str] | None = None) -> Any`

Get issue adf limit report.

`GET /rest/api/3/issue/limit/adf/report`

- Flags: read-only
- A step that uses it is safe: yes

### `get_issue_limit_report(is_returning_keys: bool | None = None) -> Any`

Get issue limit report.

`GET /rest/api/3/issue/limit/report`

- Flags: read-only
- A step that uses it is safe: yes

### `get_issue_picker_resource(query: str | None = None, current_jql: str | None = None, current_issue_key: str | None = None, current_project_id: str | None = None, show_sub_tasks: bool | None = None, show_sub_task_parent: bool | None = None) -> Any`

Get issue picker suggestions.

`GET /rest/api/3/issue/picker`

- Flags: read-only
- A step that uses it is safe: yes

### `bulk_set_issues_properties_list(body: dict[str, typing.Any]) -> Any`

Bulk set issues properties by list.

`POST /rest/api/3/issue/properties`

- Flags: neither
- A step that uses it is safe: no

### `bulk_set_issue_properties_by_issue(body: dict[str, typing.Any]) -> Any`

Bulk set issue properties by issue.

`POST /rest/api/3/issue/properties/multi`

- Flags: neither
- A step that uses it is safe: no

### `bulk_delete_issue_property(property_key: str, body: dict[str, typing.Any]) -> Any`

Bulk delete issue property.

`DELETE /rest/api/3/issue/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `bulk_set_issue_property(property_key: str, body: dict[str, typing.Any]) -> Any`

Bulk set issue property.

`PUT /rest/api/3/issue/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `unarchive_issues(body: dict[str, typing.Any]) -> Any`

Unarchive issue(s) by issue keys/ID.

`PUT /rest/api/3/issue/unarchive`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_is_watching_issue_bulk(body: dict[str, typing.Any]) -> Any`

Get is watching issue bulk.

`POST /rest/api/3/issue/watching`

- Flags: neither
- A step that uses it is safe: no

### `delete_issue(issue_id_or_key: str, delete_subtasks: str | None = None) -> Any`

Delete issue.

`DELETE /rest/api/3/issue/{issueIdOrKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue(issue_id_or_key: str, fields: list[str] | None = None, fields_by_keys: bool | None = None, expand: str | None = None, properties: list[str] | None = None, update_history: bool | None = None, fail_fast: bool | None = None) -> Any`

Get issue.

`GET /rest/api/3/issue/{issueIdOrKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `edit_issue(issue_id_or_key: str, body: dict[str, typing.Any], notify_users: bool | None = None, override_screen_security: bool | None = None, override_editable_flag: bool | None = None, return_issue: bool | None = None, expand: str | None = None) -> Any`

Edit issue.

`PUT /rest/api/3/issue/{issueIdOrKey}`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `get_repositories(issue_id_or_key: str, conversation_id: str, repository_search: str | None = None, selected_repository_id: str | None = None) -> Any`

Get agent session repositories.

`GET /rest/api/3/issue/{issueIdOrKey}/agents/sessions/{conversationId}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `assign_issue(issue_id_or_key: str, body: dict[str, typing.Any]) -> Any`

Assign issue.

`PUT /rest/api/3/issue/{issueIdOrKey}/assignee`

- Flags: idempotent
- A step that uses it is safe: yes

### `add_attachment(issue_id_or_key: str, body: dict[str, typing.Any]) -> Any`

Add attachment.

`POST /rest/api/3/issue/{issueIdOrKey}/attachments`

- Flags: neither
- A step that uses it is safe: no

### `get_change_logs(issue_id_or_key: str, start_at: int | None = None, max_results: int | None = None) -> Any`

Get changelogs.

`GET /rest/api/3/issue/{issueIdOrKey}/changelog`

- Flags: read-only
- A step that uses it is safe: yes

### `get_change_logs_by_ids(issue_id_or_key: str, body: dict[str, typing.Any]) -> Any`

Get changelogs by IDs.

`POST /rest/api/3/issue/{issueIdOrKey}/changelog/list`

- Flags: neither
- A step that uses it is safe: no

### `get_comments(issue_id_or_key: str, start_at: int | None = None, max_results: int | None = None, order_by: str | None = None, expand: str | None = None) -> Any`

Get comments.

`GET /rest/api/3/issue/{issueIdOrKey}/comment`

- Flags: read-only
- A step that uses it is safe: yes

### `add_comment(issue_id_or_key: str, body: dict[str, typing.Any], expand: str | None = None) -> Any`

Add comment.

`POST /rest/api/3/issue/{issueIdOrKey}/comment`

- Flags: neither
- A step that uses it is safe: no

### `delete_comment(issue_id_or_key: str, id: str) -> Any`

Delete comment.

`DELETE /rest/api/3/issue/{issueIdOrKey}/comment/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_comment(issue_id_or_key: str, id: str, expand: str | None = None) -> Any`

Get comment.

`GET /rest/api/3/issue/{issueIdOrKey}/comment/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_comment(issue_id_or_key: str, id: str, body: dict[str, typing.Any], notify_users: bool | None = None, override_editable_flag: bool | None = None, expand: str | None = None) -> Any`

Update comment.

`PUT /rest/api/3/issue/{issueIdOrKey}/comment/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_edit_issue_meta(issue_id_or_key: str, override_screen_security: bool | None = None, override_editable_flag: bool | None = None) -> Any`

Get edit issue metadata.

`GET /rest/api/3/issue/{issueIdOrKey}/editmeta`

- Flags: read-only
- A step that uses it is safe: yes

### `notify(issue_id_or_key: str, body: dict[str, typing.Any]) -> Any`

Send notification for issue.

`POST /rest/api/3/issue/{issueIdOrKey}/notify`

- Flags: neither
- A step that uses it is safe: no

### `get_issue_property_keys(issue_id_or_key: str) -> Any`

Get issue property keys.

`GET /rest/api/3/issue/{issueIdOrKey}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_issue_property(issue_id_or_key: str, property_key: str) -> Any`

Delete issue property.

`DELETE /rest/api/3/issue/{issueIdOrKey}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_property(issue_id_or_key: str, property_key: str) -> Any`

Get issue property.

`GET /rest/api/3/issue/{issueIdOrKey}/properties/{propertyKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_issue_property(issue_id_or_key: str, property_key: str, body: Any) -> Any`

Set issue property.

`PUT /rest/api/3/issue/{issueIdOrKey}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_remote_issue_link_by_global_id(issue_id_or_key: str, global_id: str) -> Any`

Delete remote issue link by global ID.

`DELETE /rest/api/3/issue/{issueIdOrKey}/remotelink`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_remote_issue_links(issue_id_or_key: str, global_id: str | None = None) -> Any`

Get remote issue links.

`GET /rest/api/3/issue/{issueIdOrKey}/remotelink`

- Flags: read-only
- A step that uses it is safe: yes

### `create_or_update_remote_issue_link(issue_id_or_key: str, body: dict[str, typing.Any]) -> Any`

Create or update remote issue link.

`POST /rest/api/3/issue/{issueIdOrKey}/remotelink`

- Flags: neither
- A step that uses it is safe: no

### `delete_remote_issue_link_by_id(issue_id_or_key: str, link_id: str) -> Any`

Delete remote issue link by ID.

`DELETE /rest/api/3/issue/{issueIdOrKey}/remotelink/{linkId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_remote_issue_link_by_id(issue_id_or_key: str, link_id: str) -> Any`

Get remote issue link by ID.

`GET /rest/api/3/issue/{issueIdOrKey}/remotelink/{linkId}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_remote_issue_link(issue_id_or_key: str, link_id: str, body: dict[str, typing.Any]) -> Any`

Update remote issue link by ID.

`PUT /rest/api/3/issue/{issueIdOrKey}/remotelink/{linkId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_transitions(issue_id_or_key: str, expand: str | None = None, transition_id: str | None = None, skip_remote_only_condition: bool | None = None, include_unavailable_transitions: bool | None = None, sort_by_ops_bar_and_status: bool | None = None) -> Any`

Get transitions.

`GET /rest/api/3/issue/{issueIdOrKey}/transitions`

- Flags: read-only
- A step that uses it is safe: yes

### `do_transition(issue_id_or_key: str, body: dict[str, typing.Any], prefer_field_associated_errors: bool | None = None) -> Any`

Transition issue.

`POST /rest/api/3/issue/{issueIdOrKey}/transitions`

- Flags: neither
- A step that uses it is safe: no

### `remove_vote(issue_id_or_key: str) -> Any`

Delete vote.

`DELETE /rest/api/3/issue/{issueIdOrKey}/votes`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_votes(issue_id_or_key: str) -> Any`

Get votes.

`GET /rest/api/3/issue/{issueIdOrKey}/votes`

- Flags: read-only
- A step that uses it is safe: yes

### `add_vote(issue_id_or_key: str) -> Any`

Add vote.

`POST /rest/api/3/issue/{issueIdOrKey}/votes`

- Flags: neither
- A step that uses it is safe: no

### `remove_watcher(issue_id_or_key: str, username: str | None = None, account_id: str | None = None) -> Any`

Delete watcher.

`DELETE /rest/api/3/issue/{issueIdOrKey}/watchers`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_watchers(issue_id_or_key: str) -> Any`

Get issue watchers.

`GET /rest/api/3/issue/{issueIdOrKey}/watchers`

- Flags: read-only
- A step that uses it is safe: yes

### `add_watcher(issue_id_or_key: str, body: str) -> Any`

Add watcher.

`POST /rest/api/3/issue/{issueIdOrKey}/watchers`

- Flags: neither
- A step that uses it is safe: no

### `bulk_delete_worklogs(issue_id_or_key: str, body: dict[str, typing.Any], adjust_estimate: str | None = None, override_editable_flag: bool | None = None) -> Any`

Bulk delete worklogs.

`DELETE /rest/api/3/issue/{issueIdOrKey}/worklog`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_worklog(issue_id_or_key: str, start_at: int | None = None, max_results: int | None = None, started_after: int | None = None, started_before: int | None = None, expand: str | None = None) -> Any`

Get issue worklogs.

`GET /rest/api/3/issue/{issueIdOrKey}/worklog`

- Flags: read-only
- A step that uses it is safe: yes

### `add_worklog(issue_id_or_key: str, body: dict[str, typing.Any], notify_users: bool | None = None, adjust_estimate: str | None = None, new_estimate: str | None = None, reduce_by: str | None = None, expand: str | None = None, override_editable_flag: bool | None = None) -> Any`

Add worklog.

`POST /rest/api/3/issue/{issueIdOrKey}/worklog`

- Flags: neither
- A step that uses it is safe: no

### `bulk_move_worklogs(issue_id_or_key: str, body: dict[str, typing.Any], adjust_estimate: str | None = None, override_editable_flag: bool | None = None) -> Any`

Bulk move worklogs.

`POST /rest/api/3/issue/{issueIdOrKey}/worklog/move`

- Flags: neither
- A step that uses it is safe: no

### `delete_worklog(issue_id_or_key: str, id: str, notify_users: bool | None = None, adjust_estimate: str | None = None, new_estimate: str | None = None, increase_by: str | None = None, override_editable_flag: bool | None = None) -> Any`

Delete worklog.

`DELETE /rest/api/3/issue/{issueIdOrKey}/worklog/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_worklog(issue_id_or_key: str, id: str, expand: str | None = None) -> Any`

Get worklog.

`GET /rest/api/3/issue/{issueIdOrKey}/worklog/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_worklog(issue_id_or_key: str, id: str, body: dict[str, typing.Any], notify_users: bool | None = None, adjust_estimate: str | None = None, new_estimate: str | None = None, expand: str | None = None, override_editable_flag: bool | None = None) -> Any`

Update worklog.

`PUT /rest/api/3/issue/{issueIdOrKey}/worklog/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_worklog_property_keys(issue_id_or_key: str, worklog_id: str) -> Any`

Get worklog property keys.

`GET /rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_worklog_property(issue_id_or_key: str, worklog_id: str, property_key: str) -> Any`

Delete worklog property.

`DELETE /rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_worklog_property(issue_id_or_key: str, worklog_id: str, property_key: str) -> Any`

Get worklog property.

`GET /rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties/{propertyKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_worklog_property(issue_id_or_key: str, worklog_id: str, property_key: str, body: Any) -> Any`

Set worklog property.

`PUT /rest/api/3/issue/{issueIdOrKey}/worklog/{worklogId}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `link_issues(body: dict[str, typing.Any]) -> Any`

Create issue link.

`POST /rest/api/3/issueLink`

- Flags: neither
- A step that uses it is safe: no

### `delete_issue_link(link_id: str) -> Any`

Delete issue link.

`DELETE /rest/api/3/issueLink/{linkId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_link(link_id: str) -> Any`

Get issue link.

`GET /rest/api/3/issueLink/{linkId}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_issue_link_types() -> Any`

Get issue link types.

`GET /rest/api/3/issueLinkType`

- Flags: read-only
- A step that uses it is safe: yes

### `create_issue_link_type(body: dict[str, typing.Any]) -> Any`

Create issue link type.

`POST /rest/api/3/issueLinkType`

- Flags: neither
- A step that uses it is safe: no

### `delete_issue_link_type(issue_link_type_id: str) -> Any`

Delete issue link type.

`DELETE /rest/api/3/issueLinkType/{issueLinkTypeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_link_type(issue_link_type_id: str) -> Any`

Get issue link type.

`GET /rest/api/3/issueLinkType/{issueLinkTypeId}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_issue_link_type(issue_link_type_id: str, body: dict[str, typing.Any]) -> Any`

Update issue link type.

`PUT /rest/api/3/issueLinkType/{issueLinkTypeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `export_archived_issues(body: dict[str, typing.Any]) -> Any`

Export archived issue(s).

`PUT /rest/api/3/issues/archive/export`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_security_schemes() -> Any`

Get issue security schemes.

`GET /rest/api/3/issuesecurityschemes`

- Flags: read-only
- A step that uses it is safe: yes

### `create_issue_security_scheme(body: dict[str, typing.Any]) -> Any`

Create issue security scheme.

`POST /rest/api/3/issuesecurityschemes`

- Flags: neither
- A step that uses it is safe: no

### `get_security_levels(start_at: str | None = None, max_results: str | None = None, id: list[str] | None = None, scheme_id: list[str] | None = None, only_default: bool | None = None) -> Any`

Get issue security levels.

`GET /rest/api/3/issuesecurityschemes/level`

- Flags: read-only
- A step that uses it is safe: yes

### `set_default_levels(body: dict[str, typing.Any]) -> Any`

Set default issue security levels.

`PUT /rest/api/3/issuesecurityschemes/level/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_security_level_members(start_at: str | None = None, max_results: str | None = None, id: list[str] | None = None, scheme_id: list[str] | None = None, level_id: list[str] | None = None, expand: str | None = None) -> Any`

Get issue security level members.

`GET /rest/api/3/issuesecurityschemes/level/member`

- Flags: read-only
- A step that uses it is safe: yes

### `search_projects_using_security_schemes(start_at: str | None = None, max_results: str | None = None, issue_security_scheme_id: list[str] | None = None, project_id: list[str] | None = None) -> Any`

Get projects using issue security schemes.

`GET /rest/api/3/issuesecurityschemes/project`

- Flags: read-only
- A step that uses it is safe: yes

### `associate_schemes_to_projects(body: dict[str, typing.Any]) -> Any`

Associate security scheme to project.

`PUT /rest/api/3/issuesecurityschemes/project`

- Flags: idempotent
- A step that uses it is safe: yes

### `search_security_schemes(start_at: str | None = None, max_results: str | None = None, id: list[str] | None = None, project_id: list[str] | None = None) -> Any`

Search issue security schemes.

`GET /rest/api/3/issuesecurityschemes/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_issue_security_scheme(id: int) -> Any`

Get issue security scheme.

`GET /rest/api/3/issuesecurityschemes/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_issue_security_scheme(id: str, body: dict[str, typing.Any]) -> Any`

Update issue security scheme.

`PUT /rest/api/3/issuesecurityschemes/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_security_level_members(issue_security_scheme_id: int, start_at: int | None = None, max_results: int | None = None, issue_security_level_id: list[str] | None = None, expand: str | None = None) -> Any`

Get issue security level members by issue security scheme.

`GET /rest/api/3/issuesecurityschemes/{issueSecuritySchemeId}/members`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_security_scheme(scheme_id: str) -> Any`

Delete issue security scheme.

`DELETE /rest/api/3/issuesecurityschemes/{schemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `add_security_level(scheme_id: str, body: dict[str, typing.Any]) -> Any`

Add issue security levels.

`PUT /rest/api/3/issuesecurityschemes/{schemeId}/level`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_level(scheme_id: str, level_id: str, replace_with: str | None = None) -> Any`

Remove issue security level.

`DELETE /rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_security_level(scheme_id: str, level_id: str, body: dict[str, typing.Any]) -> Any`

Update issue security level.

`PUT /rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `add_security_level_members(scheme_id: str, level_id: str, body: dict[str, typing.Any]) -> Any`

Add issue security level members.

`PUT /rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}/member`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_member_from_security_level(scheme_id: str, level_id: str, member_id: str) -> Any`

Remove member from issue security level.

`DELETE /rest/api/3/issuesecurityschemes/{schemeId}/level/{levelId}/member/{memberId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_all_types() -> Any`

Get all issue types for user.

`GET /rest/api/3/issuetype`

- Flags: read-only
- A step that uses it is safe: yes

### `create_issue_type(body: dict[str, typing.Any]) -> Any`

Create issue type.

`POST /rest/api/3/issuetype`

- Flags: neither
- A step that uses it is safe: no

### `get_issue_types_for_project(project_id: int, level: int | None = None) -> Any`

Get issue types for project.

`GET /rest/api/3/issuetype/project`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_issue_type(id: str, alternative_issue_type_id: str | None = None) -> Any`

Delete issue type.

`DELETE /rest/api/3/issuetype/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_type(id: str) -> Any`

Get issue type.

`GET /rest/api/3/issuetype/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_issue_type(id: str, body: dict[str, typing.Any]) -> Any`

Update issue type.

`PUT /rest/api/3/issuetype/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_alternative_issue_types(id: str) -> Any`

Get alternative issue types.

`GET /rest/api/3/issuetype/{id}/alternatives`

- Flags: read-only
- A step that uses it is safe: yes

### `create_issue_type_avatar(id: str, size: int, body: bytes | str, x: int | None = None, y: int | None = None) -> Any`

Load issue type avatar.

`POST /rest/api/3/issuetype/{id}/avatar2`

- Flags: neither
- A step that uses it is safe: no

### `get_issue_type_property_keys(issue_type_id: str) -> Any`

Get issue type property keys.

`GET /rest/api/3/issuetype/{issueTypeId}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_issue_type_property(issue_type_id: str, property_key: str) -> Any`

Delete issue type property.

`DELETE /rest/api/3/issuetype/{issueTypeId}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_type_property(issue_type_id: str, property_key: str) -> Any`

Get issue type property.

`GET /rest/api/3/issuetype/{issueTypeId}/properties/{propertyKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_issue_type_property(issue_type_id: str, property_key: str, body: Any) -> Any`

Set issue type property.

`PUT /rest/api/3/issuetype/{issueTypeId}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_all_issue_type_schemes(start_at: int | None = None, max_results: int | None = None, id: list[int] | None = None, order_by: str | None = None, expand: str | None = None, query_string: str | None = None) -> Any`

Get all issue type schemes.

`GET /rest/api/3/issuetypescheme`

- Flags: read-only
- A step that uses it is safe: yes

### `create_issue_type_scheme(body: dict[str, typing.Any]) -> Any`

Create issue type scheme.

`POST /rest/api/3/issuetypescheme`

- Flags: neither
- A step that uses it is safe: no

### `get_issue_type_schemes_mapping(start_at: int | None = None, max_results: int | None = None, issue_type_scheme_id: list[int] | None = None) -> Any`

Get issue type scheme items.

`GET /rest/api/3/issuetypescheme/mapping`

- Flags: read-only
- A step that uses it is safe: yes

### `get_issue_type_scheme_for_projects(project_id: list[int], start_at: int | None = None, max_results: int | None = None) -> Any`

Get issue type schemes for projects.

`GET /rest/api/3/issuetypescheme/project`

- Flags: read-only
- A step that uses it is safe: yes

### `assign_issue_type_scheme_to_project(body: dict[str, typing.Any]) -> Any`

Assign issue type scheme to project.

`PUT /rest/api/3/issuetypescheme/project`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_issue_type_scheme(issue_type_scheme_id: int) -> Any`

Delete issue type scheme.

`DELETE /rest/api/3/issuetypescheme/{issueTypeSchemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_issue_type_scheme(issue_type_scheme_id: int, body: dict[str, typing.Any]) -> Any`

Update issue type scheme.

`PUT /rest/api/3/issuetypescheme/{issueTypeSchemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `add_issue_types_to_issue_type_scheme(issue_type_scheme_id: int, body: dict[str, typing.Any]) -> Any`

Add issue types to issue type scheme.

`PUT /rest/api/3/issuetypescheme/{issueTypeSchemeId}/issuetype`

- Flags: idempotent
- A step that uses it is safe: yes

### `reorder_issue_types_in_issue_type_scheme(issue_type_scheme_id: int, body: dict[str, typing.Any]) -> Any`

Change order of issue types.

`PUT /rest/api/3/issuetypescheme/{issueTypeSchemeId}/issuetype/move`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_issue_type_from_issue_type_scheme(issue_type_scheme_id: int, issue_type_id: int) -> Any`

Remove issue type from issue type scheme.

`DELETE /rest/api/3/issuetypescheme/{issueTypeSchemeId}/issuetype/{issueTypeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_issue_type_screen_schemes(start_at: int | None = None, max_results: int | None = None, id: list[int] | None = None, query_string: str | None = None, order_by: str | None = None, expand: str | None = None) -> Any`

Get issue type screen schemes.

`GET /rest/api/3/issuetypescreenscheme`

- Flags: read-only
- A step that uses it is safe: yes

### `create_issue_type_screen_scheme(body: dict[str, typing.Any]) -> Any`

Create issue type screen scheme.

`POST /rest/api/3/issuetypescreenscheme`

- Flags: neither
- A step that uses it is safe: no

### `get_issue_type_screen_scheme_mappings(start_at: int | None = None, max_results: int | None = None, issue_type_screen_scheme_id: list[int] | None = None) -> Any`

Get issue type screen scheme items.

`GET /rest/api/3/issuetypescreenscheme/mapping`

- Flags: read-only
- A step that uses it is safe: yes

### `get_issue_type_screen_scheme_project_associations(project_id: list[int], start_at: int | None = None, max_results: int | None = None) -> Any`

Get issue type screen schemes for projects.

`GET /rest/api/3/issuetypescreenscheme/project`

- Flags: read-only
- A step that uses it is safe: yes

### `assign_issue_type_screen_scheme_to_project(body: dict[str, typing.Any]) -> Any`

Assign issue type screen scheme to project.

`PUT /rest/api/3/issuetypescreenscheme/project`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_issue_type_screen_scheme(issue_type_screen_scheme_id: str) -> Any`

Delete issue type screen scheme.

`DELETE /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_issue_type_screen_scheme(issue_type_screen_scheme_id: str, body: dict[str, typing.Any]) -> Any`

Update issue type screen scheme.

`PUT /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `append_mappings_for_issue_type_screen_scheme(issue_type_screen_scheme_id: str, body: dict[str, typing.Any]) -> Any`

Append mappings to issue type screen scheme.

`PUT /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/mapping`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_default_screen_scheme(issue_type_screen_scheme_id: str, body: dict[str, typing.Any]) -> Any`

Update issue type screen scheme default screen scheme.

`PUT /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/mapping/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_mappings_from_issue_type_screen_scheme(issue_type_screen_scheme_id: str, body: dict[str, typing.Any]) -> Any`

Remove mappings from issue type screen scheme.

`POST /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/mapping/remove`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_for_issue_type_screen_scheme(issue_type_screen_scheme_id: int, start_at: int | None = None, max_results: int | None = None, query: str | None = None) -> Any`

Get issue type screen scheme projects.

`GET /rest/api/3/issuetypescreenscheme/{issueTypeScreenSchemeId}/project`

- Flags: read-only
- A step that uses it is safe: yes

### `get_auto_complete() -> Any`

Get field reference data (GET).

`GET /rest/api/3/jql/autocompletedata`

- Flags: read-only
- A step that uses it is safe: yes

### `get_auto_complete_post(body: dict[str, typing.Any]) -> Any`

Get field reference data (POST).

`POST /rest/api/3/jql/autocompletedata`

- Flags: neither
- A step that uses it is safe: no

### `get_field_auto_complete_for_query_string(field_name: str | None = None, field_value: str | None = None, predicate_name: str | None = None, predicate_value: str | None = None, max_results: int | None = None) -> Any`

Get field auto complete suggestions.

`GET /rest/api/3/jql/autocompletedata/suggestions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_precomputations(function_key: list[str] | None = None, start_at: int | None = None, max_results: int | None = None, order_by: str | None = None) -> Any`

Get precomputations (apps).

`GET /rest/api/3/jql/function/computation`

- Flags: read-only
- A step that uses it is safe: yes

### `update_precomputations(body: dict[str, typing.Any], skip_not_found_precomputations: bool | None = None) -> Any`

Update precomputations (apps).

`POST /rest/api/3/jql/function/computation`

- Flags: neither
- A step that uses it is safe: no

### `get_precomputations_by_id(body: dict[str, typing.Any], order_by: str | None = None) -> Any`

Get precomputations by ID (apps).

`POST /rest/api/3/jql/function/computation/search`

- Flags: neither
- A step that uses it is safe: no

### `match_issues(body: dict[str, typing.Any]) -> Any`

Check issues against JQL.

`POST /rest/api/3/jql/match`

- Flags: neither
- A step that uses it is safe: no

### `parse_jql_queries(validation: str, body: dict[str, typing.Any]) -> Any`

Parse JQL query.

`POST /rest/api/3/jql/parse`

- Flags: neither
- A step that uses it is safe: no

### `migrate_queries(body: dict[str, typing.Any]) -> Any`

Convert user identifiers to account IDs in JQL queries.

`POST /rest/api/3/jql/pdcleaner`

- Flags: neither
- A step that uses it is safe: no

### `sanitise_jql_queries(body: dict[str, typing.Any]) -> Any`

Sanitize JQL queries.

`POST /rest/api/3/jql/sanitize`

- Flags: neither
- A step that uses it is safe: no

### `get_all_labels(start_at: int | None = None, max_results: int | None = None, query: str | None = None, scope: str | None = None) -> Any`

Get all labels.

`GET /rest/api/3/label`

- Flags: read-only
- A step that uses it is safe: yes

### `get_approximate_license_count() -> Any`

Get approximate license count.

`GET /rest/api/3/license/approximateLicenseCount`

- Flags: read-only
- A step that uses it is safe: yes

### `get_approximate_application_license_count(application_key: str) -> Any`

Get approximate application license count.

`GET /rest/api/3/license/approximateLicenseCount/product/{applicationKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_my_permissions(project_key: str | None = None, project_id: str | None = None, issue_key: str | None = None, issue_id: str | None = None, permissions: str | None = None, project_uuid: str | None = None, project_configuration_uuid: str | None = None, comment_id: str | None = None) -> Any`

Get my permissions.

`GET /rest/api/3/mypermissions`

- Flags: read-only
- A step that uses it is safe: yes

### `remove_preference(key: str) -> Any`

Delete preference.

`DELETE /rest/api/3/mypreferences`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_preference(key: str) -> Any`

Get preference.

`GET /rest/api/3/mypreferences`

- Flags: read-only
- A step that uses it is safe: yes

### `set_preference(key: str, body: str) -> Any`

Set preference.

`PUT /rest/api/3/mypreferences`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_locale() -> Any`

Get locale.

`GET /rest/api/3/mypreferences/locale`

- Flags: read-only
- A step that uses it is safe: yes

### `set_locale(body: dict[str, typing.Any]) -> Any`

Set locale. Deprecated.

`PUT /rest/api/3/mypreferences/locale`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_current_user(expand: str | None = None) -> Any`

Get current user.

`GET /rest/api/3/myself`

- Flags: read-only
- A step that uses it is safe: yes

### `get_notification_schemes(start_at: str | None = None, max_results: str | None = None, id: list[str] | None = None, project_id: list[str] | None = None, only_default: bool | None = None, expand: str | None = None) -> Any`

Get notification schemes paginated.

`GET /rest/api/3/notificationscheme`

- Flags: read-only
- A step that uses it is safe: yes

### `create_notification_scheme(body: dict[str, typing.Any]) -> Any`

Create notification scheme.

`POST /rest/api/3/notificationscheme`

- Flags: neither
- A step that uses it is safe: no

### `get_notification_scheme_to_project_mappings(start_at: str | None = None, max_results: str | None = None, notification_scheme_id: list[str] | None = None, project_id: list[str] | None = None) -> Any`

Get projects using notification schemes paginated.

`GET /rest/api/3/notificationscheme/project`

- Flags: read-only
- A step that uses it is safe: yes

### `get_notification_scheme(id: int, expand: str | None = None) -> Any`

Get notification scheme.

`GET /rest/api/3/notificationscheme/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_notification_scheme(id: str, body: dict[str, typing.Any]) -> Any`

Update notification scheme.

`PUT /rest/api/3/notificationscheme/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `add_notifications(id: str, body: dict[str, typing.Any]) -> Any`

Add notifications to notification scheme.

`PUT /rest/api/3/notificationscheme/{id}/notification`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_notification_scheme(notification_scheme_id: str) -> Any`

Delete notification scheme.

`DELETE /rest/api/3/notificationscheme/{notificationSchemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_notification_from_notification_scheme(notification_scheme_id: str, notification_id: str) -> Any`

Remove notification from notification scheme.

`DELETE /rest/api/3/notificationscheme/{notificationSchemeId}/notification/{notificationId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_all_permissions() -> Any`

Get all permissions.

`GET /rest/api/3/permissions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_bulk_permissions(body: dict[str, typing.Any]) -> Any`

Get bulk permissions.

`POST /rest/api/3/permissions/check`

- Flags: neither
- A step that uses it is safe: no

### `get_permitted_projects(body: dict[str, typing.Any]) -> Any`

Get permitted projects.

`POST /rest/api/3/permissions/project`

- Flags: neither
- A step that uses it is safe: no

### `get_all_permission_schemes(expand: str | None = None) -> Any`

Get all permission schemes.

`GET /rest/api/3/permissionscheme`

- Flags: read-only
- A step that uses it is safe: yes

### `create_permission_scheme(body: dict[str, typing.Any], expand: str | None = None) -> Any`

Create permission scheme.

`POST /rest/api/3/permissionscheme`

- Flags: neither
- A step that uses it is safe: no

### `delete_permission_scheme(scheme_id: int) -> Any`

Delete permission scheme.

`DELETE /rest/api/3/permissionscheme/{schemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_permission_scheme(scheme_id: int, expand: str | None = None) -> Any`

Get permission scheme.

`GET /rest/api/3/permissionscheme/{schemeId}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_permission_scheme(scheme_id: int, body: dict[str, typing.Any], expand: str | None = None) -> Any`

Update permission scheme.

`PUT /rest/api/3/permissionscheme/{schemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_permission_scheme_grants(scheme_id: int, expand: str | None = None) -> Any`

Get permission scheme grants.

`GET /rest/api/3/permissionscheme/{schemeId}/permission`

- Flags: read-only
- A step that uses it is safe: yes

### `create_permission_grant(scheme_id: int, body: dict[str, typing.Any], expand: str | None = None) -> Any`

Create permission grant.

`POST /rest/api/3/permissionscheme/{schemeId}/permission`

- Flags: neither
- A step that uses it is safe: no

### `delete_permission_scheme_entity(scheme_id: int, permission_id: int) -> Any`

Delete permission scheme grant.

`DELETE /rest/api/3/permissionscheme/{schemeId}/permission/{permissionId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_permission_scheme_grant(scheme_id: int, permission_id: int, expand: str | None = None) -> Any`

Get permission scheme grant.

`GET /rest/api/3/permissionscheme/{schemeId}/permission/{permissionId}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_plans(include_trashed: bool | None = None, include_archived: bool | None = None, cursor: str | None = None, max_results: int | None = None) -> Any`

Get plans paginated.

`GET /rest/api/3/plans/plan`

- Flags: read-only
- A step that uses it is safe: yes

### `create_plan(body: dict[str, typing.Any], use_group_id: bool | None = None) -> Any`

Create plan.

`POST /rest/api/3/plans/plan`

- Flags: neither
- A step that uses it is safe: no

### `get_plan(plan_id: int, use_group_id: bool | None = None) -> Any`

Get plan.

`GET /rest/api/3/plans/plan/{planId}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_plan(plan_id: int, body: dict[str, typing.Any], use_group_id: bool | None = None) -> Any`

Update plan.

`PUT /rest/api/3/plans/plan/{planId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `archive_plan(plan_id: int) -> Any`

Archive plan.

`PUT /rest/api/3/plans/plan/{planId}/archive`

- Flags: idempotent
- A step that uses it is safe: yes

### `duplicate_plan(plan_id: int, body: dict[str, typing.Any]) -> Any`

Duplicate plan.

`POST /rest/api/3/plans/plan/{planId}/duplicate`

- Flags: neither
- A step that uses it is safe: no

### `get_teams(plan_id: int, cursor: str | None = None, max_results: int | None = None) -> Any`

Get teams in plan paginated.

`GET /rest/api/3/plans/plan/{planId}/team`

- Flags: read-only
- A step that uses it is safe: yes

### `add_atlassian_team(plan_id: int, body: dict[str, typing.Any]) -> Any`

Add Atlassian team to plan.

`POST /rest/api/3/plans/plan/{planId}/team/atlassian`

- Flags: neither
- A step that uses it is safe: no

### `remove_atlassian_team(plan_id: int, atlassian_team_id: str) -> Any`

Remove Atlassian team from plan.

`DELETE /rest/api/3/plans/plan/{planId}/team/atlassian/{atlassianTeamId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_atlassian_team(plan_id: int, atlassian_team_id: str) -> Any`

Get Atlassian team in plan.

`GET /rest/api/3/plans/plan/{planId}/team/atlassian/{atlassianTeamId}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_atlassian_team(plan_id: int, atlassian_team_id: str, body: dict[str, typing.Any]) -> Any`

Update Atlassian team in plan.

`PUT /rest/api/3/plans/plan/{planId}/team/atlassian/{atlassianTeamId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_plan_only_team(plan_id: int, body: dict[str, typing.Any]) -> Any`

Create plan-only team.

`POST /rest/api/3/plans/plan/{planId}/team/planonly`

- Flags: neither
- A step that uses it is safe: no

### `delete_plan_only_team(plan_id: int, plan_only_team_id: int) -> Any`

Delete plan-only team.

`DELETE /rest/api/3/plans/plan/{planId}/team/planonly/{planOnlyTeamId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_plan_only_team(plan_id: int, plan_only_team_id: int) -> Any`

Get plan-only team.

`GET /rest/api/3/plans/plan/{planId}/team/planonly/{planOnlyTeamId}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_plan_only_team(plan_id: int, plan_only_team_id: int, body: dict[str, typing.Any]) -> Any`

Update plan-only team.

`PUT /rest/api/3/plans/plan/{planId}/team/planonly/{planOnlyTeamId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `trash_plan(plan_id: int) -> Any`

Trash plan.

`PUT /rest/api/3/plans/plan/{planId}/trash`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_policies(start_at: int | None = None, max_results: int | None = None, cursor: str | None = None) -> Any`

Get all policies.

`GET /rest/api/3/policies`

- Flags: read-only
- A step that uses it is safe: yes

### `get_policy_state(project_id_or_key: str) -> Any`

Get project policy state.

`GET /rest/api/3/policies/project/{projectIdOrKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_project_policies(project_id_or_key: str, body: dict[str, typing.Any]) -> Any`

Set the policies applied to a project.

`PUT /rest/api/3/policies/project/{projectIdOrKey}/policies`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_rules(project_id_or_key: str, rule_type_ids: list[str] | None = None) -> Any`

Get project policy rules.

`GET /rest/api/3/policies/project/{projectIdOrKey}/rules`

- Flags: read-only
- A step that uses it is safe: yes

### `validate_policy_application(project_id_or_key: str, body: dict[str, typing.Any]) -> Any`

Validate policy application to a project.

`POST /rest/api/3/policies/project/{projectIdOrKey}/validate`

- Flags: neither
- A step that uses it is safe: no

### `add_policy_to_projects(policy_id: str, body: dict[str, typing.Any]) -> Any`

Apply a policy to projects.

`POST /rest/api/3/policies/{policyId}/apply`

- Flags: neither
- A step that uses it is safe: no

### `remove_policy_from_projects(policy_id: str, body: dict[str, typing.Any]) -> Any`

Remove a policy from projects.

`POST /rest/api/3/policies/{policyId}/remove`

- Flags: neither
- A step that uses it is safe: no

### `get_priorities() -> Any`

Get priorities. Deprecated.

`GET /rest/api/3/priority`

- Flags: read-only
- A step that uses it is safe: yes

### `create_priority(body: dict[str, typing.Any]) -> Any`

Create priority.

`POST /rest/api/3/priority`

- Flags: neither
- A step that uses it is safe: no

### `set_default_priority(body: dict[str, typing.Any]) -> Any`

Set default priority.

`PUT /rest/api/3/priority/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `move_priorities(body: dict[str, typing.Any]) -> Any`

Move priorities.

`PUT /rest/api/3/priority/move`

- Flags: idempotent
- A step that uses it is safe: yes

### `search_priorities(start_at: str | None = None, max_results: str | None = None, id: list[str] | None = None, project_id: list[str] | None = None, priority_name: str | None = None, only_default: bool | None = None, expand: str | None = None) -> Any`

Search priorities.

`GET /rest/api/3/priority/search`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_priority(id: str) -> Any`

Delete priority.

`DELETE /rest/api/3/priority/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_priority(id: str) -> Any`

Get priority.

`GET /rest/api/3/priority/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_priority(id: str, body: dict[str, typing.Any]) -> Any`

Update priority.

`PUT /rest/api/3/priority/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_priority_schemes(start_at: str | None = None, max_results: str | None = None, priority_id: list[int] | None = None, scheme_id: list[int] | None = None, scheme_name: str | None = None, only_default: bool | None = None, order_by: str | None = None, expand: str | None = None) -> Any`

Get priority schemes.

`GET /rest/api/3/priorityscheme`

- Flags: read-only
- A step that uses it is safe: yes

### `create_priority_scheme(body: dict[str, typing.Any]) -> Any`

Create priority scheme.

`POST /rest/api/3/priorityscheme`

- Flags: neither
- A step that uses it is safe: no

### `suggested_priorities_for_mappings(body: dict[str, typing.Any]) -> Any`

Suggested priorities for mappings.

`POST /rest/api/3/priorityscheme/mappings`

- Flags: neither
- A step that uses it is safe: no

### `get_available_priorities_by_priority_scheme(scheme_id: str, start_at: str | None = None, max_results: str | None = None, query: str | None = None, exclude: list[str] | None = None) -> Any`

Get available priorities by priority scheme.

`GET /rest/api/3/priorityscheme/priorities/available`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_priority_scheme(scheme_id: int) -> Any`

Delete priority scheme.

`DELETE /rest/api/3/priorityscheme/{schemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_priority_scheme(scheme_id: int, body: dict[str, typing.Any]) -> Any`

Update priority scheme.

`PUT /rest/api/3/priorityscheme/{schemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_priorities_by_priority_scheme(scheme_id: str, start_at: str | None = None, max_results: str | None = None) -> Any`

Get priorities by priority scheme.

`GET /rest/api/3/priorityscheme/{schemeId}/priorities`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_by_priority_scheme(scheme_id: str, start_at: str | None = None, max_results: str | None = None, project_id: list[int] | None = None, query: str | None = None) -> Any`

Get projects by priority scheme.

`GET /rest/api/3/priorityscheme/{schemeId}/projects`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_projects(expand: str | None = None, recent: int | None = None, properties: list[str] | None = None) -> Any`

Get all projects. Deprecated.

`GET /rest/api/3/project`

- Flags: read-only
- A step that uses it is safe: yes

### `create_project(body: dict[str, typing.Any]) -> Any`

Create project.

`POST /rest/api/3/project`

- Flags: neither
- A step that uses it is safe: no

### `create_project_with_custom_template(body: dict[str, typing.Any]) -> Any`

Create custom project.

`POST /rest/api/3/project-template`

- Flags: neither
- A step that uses it is safe: no

### `edit_template(body: dict[str, typing.Any]) -> Any`

Edit a custom project template.

`PUT /rest/api/3/project-template/edit-template`

- Flags: idempotent
- A step that uses it is safe: yes

### `live_template(project_id: str | None = None, template_key: str | None = None) -> Any`

Gets a custom project template.

`GET /rest/api/3/project-template/live-template`

- Flags: read-only
- A step that uses it is safe: yes

### `remove_template(template_key: str) -> Any`

Deletes a custom project template.

`DELETE /rest/api/3/project-template/remove-template`

- Flags: idempotent
- A step that uses it is safe: yes

### `save_template(body: dict[str, typing.Any]) -> Any`

Save a custom project template.

`POST /rest/api/3/project-template/save-template`

- Flags: neither
- A step that uses it is safe: no

### `get_recent(expand: str | None = None, properties: list[dict[str, typing.Any]] | None = None) -> Any`

Get recent projects.

`GET /rest/api/3/project/recent`

- Flags: read-only
- A step that uses it is safe: yes

### `search_projects(start_at: int | None = None, max_results: int | None = None, order_by: str | None = None, id: list[int] | None = None, keys: list[str] | None = None, query: str | None = None, type_key: str | None = None, category_id: int | None = None, action: str | None = None, expand: str | None = None, status: list[str] | None = None, properties: list[dict[str, typing.Any]] | None = None, property_query: str | None = None, nulls_last: bool | None = None) -> Any`

Get projects paginated.

`GET /rest/api/3/project/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_project_types() -> Any`

Get all project types.

`GET /rest/api/3/project/type`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_accessible_project_types() -> Any`

Get licensed project types.

`GET /rest/api/3/project/type/accessible`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_type_by_key(project_type_key: str) -> Any`

Get project type by key.

`GET /rest/api/3/project/type/{projectTypeKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_accessible_project_type_by_key(project_type_key: str) -> Any`

Get accessible project type by key.

`GET /rest/api/3/project/type/{projectTypeKey}/accessible`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_project(project_id_or_key: str, enable_undo: bool | None = None) -> Any`

Delete project.

`DELETE /rest/api/3/project/{projectIdOrKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project(project_id_or_key: str, expand: str | None = None, properties: list[str] | None = None) -> Any`

Get project.

`GET /rest/api/3/project/{projectIdOrKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project(project_id_or_key: str, body: dict[str, typing.Any], expand: str | None = None) -> Any`

Update project.

`PUT /rest/api/3/project/{projectIdOrKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `archive_project(project_id_or_key: str) -> Any`

Archive project.

`POST /rest/api/3/project/{projectIdOrKey}/archive`

- Flags: neither
- A step that uses it is safe: no

### `update_project_avatar(project_id_or_key: str, body: dict[str, typing.Any]) -> Any`

Set project avatar.

`PUT /rest/api/3/project/{projectIdOrKey}/avatar`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_project_avatar(project_id_or_key: str, id: int) -> Any`

Delete project avatar.

`DELETE /rest/api/3/project/{projectIdOrKey}/avatar/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_project_avatar(project_id_or_key: str, body: bytes | str, x: int | None = None, y: int | None = None, size: int | None = None) -> Any`

Load project avatar.

`POST /rest/api/3/project/{projectIdOrKey}/avatar2`

- Flags: neither
- A step that uses it is safe: no

### `get_all_project_avatars(project_id_or_key: str) -> Any`

Get all project avatars.

`GET /rest/api/3/project/{projectIdOrKey}/avatars`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_classification_config(project_id_or_key: str) -> Any`

Get the classification configuration for a project.

`GET /rest/api/3/project/{projectIdOrKey}/classification-config`

- Flags: read-only
- A step that uses it is safe: yes

### `remove_default_project_classification(project_id_or_key: str) -> Any`

Remove the default data classification level from a project.

`DELETE /rest/api/3/project/{projectIdOrKey}/classification-level/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_default_project_classification(project_id_or_key: str) -> Any`

Get the default data classification level of a project.

`GET /rest/api/3/project/{projectIdOrKey}/classification-level/default`

- Flags: read-only
- A step that uses it is safe: yes

### `update_default_project_classification(project_id_or_key: str, body: dict[str, typing.Any]) -> Any`

Update the default data classification level of a project.

`PUT /rest/api/3/project/{projectIdOrKey}/classification-level/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_components_paginated(project_id_or_key: str, start_at: int | None = None, max_results: int | None = None, order_by: str | None = None, component_source: str | None = None, query: str | None = None) -> Any`

Get project components paginated.

`GET /rest/api/3/project/{projectIdOrKey}/component`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_components(project_id_or_key: str, component_source: str | None = None) -> Any`

Get project components.

`GET /rest/api/3/project/{projectIdOrKey}/components`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_project_asynchronously(project_id_or_key: str) -> Any`

Delete project asynchronously.

`POST /rest/api/3/project/{projectIdOrKey}/delete`

- Flags: neither
- A step that uses it is safe: no

### `get_features_for_project(project_id_or_key: str) -> Any`

Get project features.

`GET /rest/api/3/project/{projectIdOrKey}/features`

- Flags: read-only
- A step that uses it is safe: yes

### `toggle_feature_for_project(project_id_or_key: str, feature_key: str, body: dict[str, typing.Any]) -> Any`

Set project feature state.

`PUT /rest/api/3/project/{projectIdOrKey}/features/{featureKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_property_keys(project_id_or_key: str) -> Any`

Get project property keys.

`GET /rest/api/3/project/{projectIdOrKey}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_project_property(project_id_or_key: str, property_key: str) -> Any`

Delete project property.

`DELETE /rest/api/3/project/{projectIdOrKey}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_property(project_id_or_key: str, property_key: str) -> Any`

Get project property.

`GET /rest/api/3/project/{projectIdOrKey}/properties/{propertyKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_project_property(project_id_or_key: str, property_key: str, body: Any) -> Any`

Set project property.

`PUT /rest/api/3/project/{projectIdOrKey}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `restore(project_id_or_key: str) -> Any`

Restore deleted or archived project.

`POST /rest/api/3/project/{projectIdOrKey}/restore`

- Flags: neither
- A step that uses it is safe: no

### `get_project_roles(project_id_or_key: str) -> Any`

Get project roles for project.

`GET /rest/api/3/project/{projectIdOrKey}/role`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_actor(project_id_or_key: str, id: int, user: str | None = None, group: str | None = None, group_id: str | None = None) -> Any`

Delete actors from project role.

`DELETE /rest/api/3/project/{projectIdOrKey}/role/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_role(project_id_or_key: str, id: int, exclude_inactive_users: bool | None = None) -> Any`

Get project role for project.

`GET /rest/api/3/project/{projectIdOrKey}/role/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `add_actor_users(project_id_or_key: str, id: int, body: dict[str, typing.Any]) -> Any`

Add actors to project role.

`POST /rest/api/3/project/{projectIdOrKey}/role/{id}`

- Flags: neither
- A step that uses it is safe: no

### `set_actors(project_id_or_key: str, id: int, body: dict[str, typing.Any]) -> Any`

Set actors for project role.

`PUT /rest/api/3/project/{projectIdOrKey}/role/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_role_details(project_id_or_key: str, current_member: bool | None = None, exclude_connect_addons: bool | None = None, exclude_other_service_roles: bool | None = None) -> Any`

Get project role details.

`GET /rest/api/3/project/{projectIdOrKey}/roledetails`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_statuses(project_id_or_key: str) -> Any`

Get all statuses for project.

`GET /rest/api/3/project/{projectIdOrKey}/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_versions_paginated(project_id_or_key: str, start_at: int | None = None, max_results: int | None = None, order_by: str | None = None, query: str | None = None, status: str | None = None, expand: str | None = None) -> Any`

Get project versions paginated.

`GET /rest/api/3/project/{projectIdOrKey}/version`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_versions(project_id_or_key: str, expand: str | None = None) -> Any`

Get project versions.

`GET /rest/api/3/project/{projectIdOrKey}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_email(project_id: int) -> Any`

Get project's sender email.

`GET /rest/api/3/project/{projectId}/email`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project_email(project_id: int, body: dict[str, typing.Any]) -> Any`

Set project's sender email.

`PUT /rest/api/3/project/{projectId}/email`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_hierarchy(project_id: int) -> Any`

Get project issue type hierarchy.

`GET /rest/api/3/project/{projectId}/hierarchy`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_issue_security_scheme(project_key_or_id: str) -> Any`

Get project issue security scheme.

`GET /rest/api/3/project/{projectKeyOrId}/issuesecuritylevelscheme`

- Flags: read-only
- A step that uses it is safe: yes

### `get_notification_scheme_for_project(project_key_or_id: str, expand: str | None = None) -> Any`

Get project notification scheme.

`GET /rest/api/3/project/{projectKeyOrId}/notificationscheme`

- Flags: read-only
- A step that uses it is safe: yes

### `get_assigned_permission_scheme(project_key_or_id: str, expand: str | None = None) -> Any`

Get assigned permission scheme.

`GET /rest/api/3/project/{projectKeyOrId}/permissionscheme`

- Flags: read-only
- A step that uses it is safe: yes

### `assign_permission_scheme(project_key_or_id: str, body: dict[str, typing.Any], expand: str | None = None) -> Any`

Assign permission scheme.

`PUT /rest/api/3/project/{projectKeyOrId}/permissionscheme`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_security_levels_for_project(project_key_or_id: str) -> Any`

Get project issue security levels.

`GET /rest/api/3/project/{projectKeyOrId}/securitylevel`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_project_categories() -> Any`

Get all project categories.

`GET /rest/api/3/projectCategory`

- Flags: read-only
- A step that uses it is safe: yes

### `create_project_category(body: dict[str, typing.Any]) -> Any`

Create project category.

`POST /rest/api/3/projectCategory`

- Flags: neither
- A step that uses it is safe: no

### `remove_project_category(id: int) -> Any`

Delete project category.

`DELETE /rest/api/3/projectCategory/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_category_by_id(id: int) -> Any`

Get project category by ID.

`GET /rest/api/3/projectCategory/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project_category(id: int, body: dict[str, typing.Any]) -> Any`

Update project category.

`PUT /rest/api/3/projectCategory/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_fields(project_id: list[int], work_type_id: list[int], start_at: int | None = None, max_results: int | None = None, field_id: list[str] | None = None) -> Any`

Get fields for projects.

`GET /rest/api/3/projects/fields`

- Flags: read-only
- A step that uses it is safe: yes

### `validate_project_key(key: str | None = None) -> Any`

Validate project key.

`GET /rest/api/3/projectvalidate/key`

- Flags: read-only
- A step that uses it is safe: yes

### `get_valid_project_key(key: str | None = None) -> Any`

Get valid project key.

`GET /rest/api/3/projectvalidate/validProjectKey`

- Flags: read-only
- A step that uses it is safe: yes

### `get_valid_project_name(name: str) -> Any`

Get valid project name.

`GET /rest/api/3/projectvalidate/validProjectName`

- Flags: read-only
- A step that uses it is safe: yes

### `redact(body: dict[str, typing.Any]) -> Any`

Redact.

`POST /rest/api/3/redact`

- Flags: neither
- A step that uses it is safe: no

### `get_redaction_status(job_id: str) -> Any`

Get redaction status.

`GET /rest/api/3/redact/status/{jobId}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_resolutions() -> Any`

Get resolutions. Deprecated.

`GET /rest/api/3/resolution`

- Flags: read-only
- A step that uses it is safe: yes

### `create_resolution(body: dict[str, typing.Any]) -> Any`

Create resolution.

`POST /rest/api/3/resolution`

- Flags: neither
- A step that uses it is safe: no

### `set_default_resolution(body: dict[str, typing.Any]) -> Any`

Set default resolution.

`PUT /rest/api/3/resolution/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `move_resolutions(body: dict[str, typing.Any]) -> Any`

Move resolutions.

`PUT /rest/api/3/resolution/move`

- Flags: idempotent
- A step that uses it is safe: yes

### `search_resolutions(start_at: str | None = None, max_results: str | None = None, id: list[str] | None = None, only_default: bool | None = None) -> Any`

Search resolutions.

`GET /rest/api/3/resolution/search`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_resolution(id: str, replace_with: str) -> Any`

Delete resolution.

`DELETE /rest/api/3/resolution/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_resolution(id: str) -> Any`

Get resolution.

`GET /rest/api/3/resolution/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_resolution(id: str, body: dict[str, typing.Any]) -> Any`

Update resolution.

`PUT /rest/api/3/resolution/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_all_project_roles() -> Any`

Get all project roles.

`GET /rest/api/3/role`

- Flags: read-only
- A step that uses it is safe: yes

### `create_project_role(body: dict[str, typing.Any]) -> Any`

Create project role.

`POST /rest/api/3/role`

- Flags: neither
- A step that uses it is safe: no

### `delete_project_role(id: int, swap: int | None = None) -> Any`

Delete project role.

`DELETE /rest/api/3/role/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_role_by_id(id: int) -> Any`

Get project role by ID.

`GET /rest/api/3/role/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `partial_update_project_role(id: int, body: dict[str, typing.Any]) -> Any`

Partial update project role.

`POST /rest/api/3/role/{id}`

- Flags: neither
- A step that uses it is safe: no

### `fully_update_project_role(id: int, body: dict[str, typing.Any]) -> Any`

Fully update project role.

`PUT /rest/api/3/role/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_project_role_actors_from_role(id: int, user: str | None = None, group_id: str | None = None, group: str | None = None) -> Any`

Delete default actors from project role.

`DELETE /rest/api/3/role/{id}/actors`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_role_actors_for_role(id: int) -> Any`

Get default actors for project role.

`GET /rest/api/3/role/{id}/actors`

- Flags: read-only
- A step that uses it is safe: yes

### `add_project_role_actors_to_role(id: int, body: dict[str, typing.Any]) -> Any`

Add default actors to project role.

`POST /rest/api/3/role/{id}/actors`

- Flags: neither
- A step that uses it is safe: no

### `get_screens(start_at: int | None = None, max_results: int | None = None, id: list[int] | None = None, query_string: str | None = None, scope: list[str] | None = None, order_by: str | None = None) -> Any`

Get screens.

`GET /rest/api/3/screens`

- Flags: read-only
- A step that uses it is safe: yes

### `create_screen(body: dict[str, typing.Any]) -> Any`

Create screen.

`POST /rest/api/3/screens`

- Flags: neither
- A step that uses it is safe: no

### `add_field_to_default_screen(field_id: str) -> Any`

Add field to default screen.

`POST /rest/api/3/screens/addToDefault/{fieldId}`

- Flags: neither
- A step that uses it is safe: no

### `get_bulk_screen_tabs(screen_id: list[int] | None = None, tab_id: list[int] | None = None, start_at: int | None = None, max_result: int | None = None) -> Any`

Get bulk screen tabs.

`GET /rest/api/3/screens/tabs`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_screen(screen_id: int) -> Any`

Delete screen.

`DELETE /rest/api/3/screens/{screenId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_screen(screen_id: int, body: dict[str, typing.Any]) -> Any`

Update screen.

`PUT /rest/api/3/screens/{screenId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_available_screen_fields(screen_id: int) -> Any`

Get available screen fields.

`GET /rest/api/3/screens/{screenId}/availableFields`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_screen_tabs(screen_id: int, project_key: str | None = None) -> Any`

Get all screen tabs.

`GET /rest/api/3/screens/{screenId}/tabs`

- Flags: read-only
- A step that uses it is safe: yes

### `add_screen_tab(screen_id: int, body: dict[str, typing.Any]) -> Any`

Create screen tab.

`POST /rest/api/3/screens/{screenId}/tabs`

- Flags: neither
- A step that uses it is safe: no

### `delete_screen_tab(screen_id: int, tab_id: int) -> Any`

Delete screen tab.

`DELETE /rest/api/3/screens/{screenId}/tabs/{tabId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `rename_screen_tab(screen_id: int, tab_id: int, body: dict[str, typing.Any]) -> Any`

Update screen tab.

`PUT /rest/api/3/screens/{screenId}/tabs/{tabId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_all_screen_tab_fields(screen_id: int, tab_id: int, project_key: str | None = None) -> Any`

Get all screen tab fields.

`GET /rest/api/3/screens/{screenId}/tabs/{tabId}/fields`

- Flags: read-only
- A step that uses it is safe: yes

### `add_screen_tab_field(screen_id: int, tab_id: int, body: dict[str, typing.Any], skip_field_association: bool | None = None) -> Any`

Add screen tab field.

`POST /rest/api/3/screens/{screenId}/tabs/{tabId}/fields`

- Flags: neither
- A step that uses it is safe: no

### `remove_screen_tab_field(screen_id: int, tab_id: int, id: str) -> Any`

Remove screen tab field.

`DELETE /rest/api/3/screens/{screenId}/tabs/{tabId}/fields/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `move_screen_tab_field(screen_id: int, tab_id: int, id: str, body: dict[str, typing.Any]) -> Any`

Move screen tab field.

`POST /rest/api/3/screens/{screenId}/tabs/{tabId}/fields/{id}/move`

- Flags: neither
- A step that uses it is safe: no

### `move_screen_tab(screen_id: int, tab_id: int, pos: int) -> Any`

Move screen tab.

`POST /rest/api/3/screens/{screenId}/tabs/{tabId}/move/{pos}`

- Flags: neither
- A step that uses it is safe: no

### `get_screen_schemes(start_at: int | None = None, max_results: int | None = None, id: list[int] | None = None, expand: str | None = None, query_string: str | None = None, order_by: str | None = None) -> Any`

Get screen schemes.

`GET /rest/api/3/screenscheme`

- Flags: read-only
- A step that uses it is safe: yes

### `create_screen_scheme(body: dict[str, typing.Any]) -> Any`

Create screen scheme.

`POST /rest/api/3/screenscheme`

- Flags: neither
- A step that uses it is safe: no

### `delete_screen_scheme(screen_scheme_id: str) -> Any`

Delete screen scheme.

`DELETE /rest/api/3/screenscheme/{screenSchemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_screen_scheme(screen_scheme_id: str, body: dict[str, typing.Any]) -> Any`

Update screen scheme.

`PUT /rest/api/3/screenscheme/{screenSchemeId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `search_for_issues_using_jql(jql: str | None = None, start_at: int | None = None, max_results: int | None = None, validate_query: str | None = None, fields: list[str] | None = None, expand: str | None = None, properties: list[str] | None = None, fields_by_keys: bool | None = None, fail_fast: bool | None = None) -> Any`

Currently being removed. Search for issues using JQL (GET). Deprecated.

`GET /rest/api/3/search`

- Flags: read-only
- A step that uses it is safe: yes

### `search_for_issues_using_jql_post(body: dict[str, typing.Any]) -> Any`

Currently being removed. Search for issues using JQL (POST). Deprecated.

`POST /rest/api/3/search`

- Flags: neither
- A step that uses it is safe: no

### `count_issues(body: dict[str, typing.Any]) -> Any`

Count issues using JQL.

`POST /rest/api/3/search/approximate-count`

- Flags: neither
- A step that uses it is safe: no

### `search_and_reconsile_issues_using_jql(jql: str | None = None, next_page_token: str | None = None, max_results: int | None = None, fields: list[str] | None = None, expand: str | None = None, properties: list[str] | None = None, fields_by_keys: bool | None = None, fail_fast: bool | None = None, reconcile_issues: list[int] | None = None, include_archived_projects: bool | None = None) -> Any`

Search for issues using JQL enhanced search (GET).

`GET /rest/api/3/search/jql`

- Flags: read-only
- A step that uses it is safe: yes

### `search_and_reconsile_issues_using_jql_post(body: dict[str, typing.Any]) -> Any`

Search for issues using JQL enhanced search (POST).

`POST /rest/api/3/search/jql`

- Flags: neither
- A step that uses it is safe: no

### `get_issue_security_level(id: str) -> Any`

Get issue security level.

`GET /rest/api/3/securitylevel/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_server_info() -> Any`

Get Jira instance info.

`GET /rest/api/3/serverInfo`

- Flags: read-only
- A step that uses it is safe: yes

### `get_issue_navigator_default_columns() -> Any`

Get issue navigator default columns.

`GET /rest/api/3/settings/columns`

- Flags: read-only
- A step that uses it is safe: yes

### `set_issue_navigator_default_columns(body: dict[str, typing.Any]) -> Any`

Set issue navigator default columns.

`PUT /rest/api/3/settings/columns`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_statuses() -> Any`

Get all statuses.

`GET /rest/api/3/status`

- Flags: read-only
- A step that uses it is safe: yes

### `get_status(id_or_name: str) -> Any`

Get status.

`GET /rest/api/3/status/{idOrName}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_status_categories() -> Any`

Get all status categories.

`GET /rest/api/3/statuscategory`

- Flags: read-only
- A step that uses it is safe: yes

### `get_status_category(id_or_key: str) -> Any`

Get status category.

`GET /rest/api/3/statuscategory/{idOrKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_statuses_by_id(id: list[str]) -> Any`

Bulk delete Statuses.

`DELETE /rest/api/3/statuses`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_statuses_by_id(id: list[str]) -> Any`

Bulk get statuses.

`GET /rest/api/3/statuses`

- Flags: read-only
- A step that uses it is safe: yes

### `create_statuses(body: dict[str, typing.Any]) -> Any`

Bulk create statuses.

`POST /rest/api/3/statuses`

- Flags: neither
- A step that uses it is safe: no

### `update_statuses(body: dict[str, typing.Any]) -> Any`

Bulk update statuses.

`PUT /rest/api/3/statuses`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_statuses_by_name(name: list[str], project_id: str | None = None) -> Any`

Bulk get statuses by name.

`GET /rest/api/3/statuses/byNames`

- Flags: read-only
- A step that uses it is safe: yes

### `search(project_id: str | None = None, start_at: int | None = None, max_results: int | None = None, search_string: str | None = None, status_category: str | None = None, include_global_statuses: bool | None = None) -> Any`

Search statuses paginated.

`GET /rest/api/3/statuses/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_issue_type_usages_for_status(status_id: str, project_id: str, next_page_token: str | None = None, max_results: int | None = None) -> Any`

Get issue type usages by status and project.

`GET /rest/api/3/statuses/{statusId}/project/{projectId}/issueTypeUsages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_usages_for_status(status_id: str, next_page_token: str | None = None, max_results: int | None = None) -> Any`

Get project usages by status.

`GET /rest/api/3/statuses/{statusId}/projectUsages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workflow_usages_for_status(status_id: str, next_page_token: str | None = None, max_results: int | None = None) -> Any`

Get workflow usages by status.

`GET /rest/api/3/statuses/{statusId}/workflowUsages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_task(task_id: str) -> Any`

Get task.

`GET /rest/api/3/task/{taskId}`

- Flags: read-only
- A step that uses it is safe: yes

### `cancel_task(task_id: str) -> Any`

Cancel task.

`POST /rest/api/3/task/{taskId}/cancel`

- Flags: neither
- A step that uses it is safe: no

### `get_ui_modifications(start_at: int | None = None, max_results: int | None = None, expand: str | None = None) -> Any`

Get UI modifications.

`GET /rest/api/3/uiModifications`

- Flags: read-only
- A step that uses it is safe: yes

### `create_ui_modification(body: dict[str, typing.Any]) -> Any`

Create UI modification.

`POST /rest/api/3/uiModifications`

- Flags: neither
- A step that uses it is safe: no

### `delete_ui_modification(ui_modification_id: str) -> Any`

Delete UI modification.

`DELETE /rest/api/3/uiModifications/{uiModificationId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `update_ui_modification(ui_modification_id: str, body: dict[str, typing.Any]) -> Any`

Update UI modification.

`PUT /rest/api/3/uiModifications/{uiModificationId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_avatars(type: str, entity_id: str) -> Any`

Get avatars.

`GET /rest/api/3/universal_avatar/type/{type}/owner/{entityId}`

- Flags: read-only
- A step that uses it is safe: yes

### `store_avatar(type: str, entity_id: str, size: int, body: bytes | str, x: int | None = None, y: int | None = None) -> Any`

Load avatar.

`POST /rest/api/3/universal_avatar/type/{type}/owner/{entityId}`

- Flags: neither
- A step that uses it is safe: no

### `delete_avatar(type: str, owning_object_id: str, id: int) -> Any`

Delete avatar.

`DELETE /rest/api/3/universal_avatar/type/{type}/owner/{owningObjectId}/avatar/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_avatar_image_by_type(type: str, size: str | None = None, format: str | None = None) -> Any`

Get avatar image by type.

`GET /rest/api/3/universal_avatar/view/type/{type}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_avatar_image_by_id(type: str, id: int, size: str | None = None, format: str | None = None) -> Any`

Get avatar image by ID.

`GET /rest/api/3/universal_avatar/view/type/{type}/avatar/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_avatar_image_by_owner(type: str, entity_id: str, size: str | None = None, format: str | None = None) -> Any`

Get avatar image by owner.

`GET /rest/api/3/universal_avatar/view/type/{type}/owner/{entityId}`

- Flags: read-only
- A step that uses it is safe: yes

### `remove_user(account_id: str, username: str | None = None, key: str | None = None) -> Any`

Delete user.

`DELETE /rest/api/3/user`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_user(account_id: str | None = None, username: str | None = None, key: str | None = None, expand: str | None = None) -> Any`

Get user.

`GET /rest/api/3/user`

- Flags: read-only
- A step that uses it is safe: yes

### `create_user(body: dict[str, typing.Any]) -> Any`

Create user.

`POST /rest/api/3/user`

- Flags: neither
- A step that uses it is safe: no

### `find_bulk_assignable_users(project_keys: str, query: str | None = None, username: str | None = None, account_id: str | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Find users assignable to projects.

`GET /rest/api/3/user/assignable/multiProjectSearch`

- Flags: read-only
- A step that uses it is safe: yes

### `find_assignable_users(query: str | None = None, session_id: str | None = None, username: str | None = None, account_id: str | None = None, project: str | None = None, issue_key: str | None = None, issue_id: str | None = None, start_at: int | None = None, max_results: int | None = None, action_descriptor_id: int | None = None, recommend: bool | None = None, account_type: list[str] | None = None, app_type: list[str] | None = None) -> Any`

Find users assignable to issues.

`GET /rest/api/3/user/assignable/search`

- Flags: read-only
- A step that uses it is safe: yes

### `bulk_get_users(account_id: list[str], start_at: int | None = None, max_results: int | None = None, username: list[str] | None = None, key: list[str] | None = None) -> Any`

Bulk get users.

`GET /rest/api/3/user/bulk`

- Flags: read-only
- A step that uses it is safe: yes

### `bulk_get_users_migration(start_at: int | None = None, max_results: int | None = None, username: list[str] | None = None, key: list[str] | None = None) -> Any`

Get account IDs for users.

`GET /rest/api/3/user/bulk/migration`

- Flags: read-only
- A step that uses it is safe: yes

### `reset_user_columns(account_id: str | None = None, username: str | None = None) -> Any`

Reset user default columns.

`DELETE /rest/api/3/user/columns`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_user_default_columns(account_id: str | None = None, username: str | None = None) -> Any`

Get user default columns.

`GET /rest/api/3/user/columns`

- Flags: read-only
- A step that uses it is safe: yes

### `set_user_columns(body: dict[str, typing.Any], account_id: str | None = None) -> Any`

Set user default columns.

`PUT /rest/api/3/user/columns`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_user_email(account_id: str) -> Any`

Get user email.

`GET /rest/api/3/user/email`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_email_bulk(account_id: list[str]) -> Any`

Get user email bulk.

`GET /rest/api/3/user/email/bulk`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_groups(account_id: str, username: str | None = None, key: str | None = None) -> Any`

Get user groups.

`GET /rest/api/3/user/groups`

- Flags: read-only
- A step that uses it is safe: yes

### `find_users_with_all_permissions(permissions: str, query: str | None = None, username: str | None = None, account_id: str | None = None, issue_key: str | None = None, project_key: str | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Find users with permissions.

`GET /rest/api/3/user/permission/search`

- Flags: read-only
- A step that uses it is safe: yes

### `find_users_for_picker(query: str, max_results: int | None = None, show_avatar: bool | None = None, exclude: list[str] | None = None, exclude_account_ids: list[str] | None = None, avatar_size: str | None = None, exclude_connect_users: bool | None = None) -> Any`

Find users for picker.

`GET /rest/api/3/user/picker`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_property_keys(account_id: str | None = None, user_key: str | None = None, username: str | None = None) -> Any`

Get user property keys.

`GET /rest/api/3/user/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_user_property(property_key: str, account_id: str | None = None, user_key: str | None = None, username: str | None = None) -> Any`

Delete user property.

`DELETE /rest/api/3/user/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_user_property(property_key: str, account_id: str | None = None, user_key: str | None = None, username: str | None = None) -> Any`

Get user property.

`GET /rest/api/3/user/properties/{propertyKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_user_property(property_key: str, body: Any, account_id: str | None = None, user_key: str | None = None, username: str | None = None) -> Any`

Set user property.

`PUT /rest/api/3/user/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `find_users(query: str | None = None, username: str | None = None, account_id: str | None = None, start_at: int | None = None, max_results: int | None = None, property: str | None = None) -> Any`

Find users.

`GET /rest/api/3/user/search`

- Flags: read-only
- A step that uses it is safe: yes

### `find_users_by_query(query: str, start_at: int | None = None, max_results: int | None = None) -> Any`

Find users by query.

`GET /rest/api/3/user/search/query`

- Flags: read-only
- A step that uses it is safe: yes

### `find_user_keys_by_query(query: str, start_at: int | None = None, max_result: int | None = None) -> Any`

Find user keys by query.

`GET /rest/api/3/user/search/query/key`

- Flags: read-only
- A step that uses it is safe: yes

### `find_users_with_browse_permission(query: str | None = None, username: str | None = None, account_id: str | None = None, issue_key: str | None = None, project_key: str | None = None, start_at: int | None = None, max_results: int | None = None) -> Any`

Find users with browse permission.

`GET /rest/api/3/user/viewissue/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_users_default(start_at: int | None = None, max_results: int | None = None, expand: str | None = None) -> Any`

Get all users default.

`GET /rest/api/3/users`

- Flags: read-only
- A step that uses it is safe: yes

### `get_all_users(start_at: int | None = None, max_results: int | None = None, expand: str | None = None) -> Any`

Get all users.

`GET /rest/api/3/users/search`

- Flags: read-only
- A step that uses it is safe: yes

### `create_version(body: dict[str, typing.Any]) -> Any`

Create version.

`POST /rest/api/3/version`

- Flags: neither
- A step that uses it is safe: no

### `delete_version(id: str, move_fix_issues_to: str | None = None, move_affected_issues_to: str | None = None) -> Any`

Delete version. Deprecated.

`DELETE /rest/api/3/version/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_version(id: str, expand: str | None = None) -> Any`

Get version.

`GET /rest/api/3/version/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_version(id: str, body: dict[str, typing.Any]) -> Any`

Update version.

`PUT /rest/api/3/version/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `merge_versions(id: str, move_issues_to: str) -> Any`

Merge versions.

`PUT /rest/api/3/version/{id}/mergeto/{moveIssuesTo}`

- Flags: idempotent
- A step that uses it is safe: yes

### `move_version(id: str, body: dict[str, typing.Any]) -> Any`

Move version.

`POST /rest/api/3/version/{id}/move`

- Flags: neither
- A step that uses it is safe: no

### `get_version_related_issues(id: str) -> Any`

Get version's related issues count.

`GET /rest/api/3/version/{id}/relatedIssueCounts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_related_work(id: str) -> Any`

Get related work.

`GET /rest/api/3/version/{id}/relatedwork`

- Flags: read-only
- A step that uses it is safe: yes

### `create_related_work(id: str, body: dict[str, typing.Any]) -> Any`

Create related work.

`POST /rest/api/3/version/{id}/relatedwork`

- Flags: neither
- A step that uses it is safe: no

### `update_related_work(id: str, body: dict[str, typing.Any]) -> Any`

Update related work.

`PUT /rest/api/3/version/{id}/relatedwork`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_and_replace_version(id: str, body: dict[str, typing.Any]) -> Any`

Delete and replace version.

`POST /rest/api/3/version/{id}/removeAndSwap`

- Flags: neither
- A step that uses it is safe: no

### `get_version_unresolved_issues(id: str) -> Any`

Get version's unresolved issues count.

`GET /rest/api/3/version/{id}/unresolvedIssueCount`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_related_work(version_id: str, related_work_id: str) -> Any`

Delete related work.

`DELETE /rest/api/3/version/{versionId}/relatedwork/{relatedWorkId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_webhook_by_id(body: dict[str, typing.Any]) -> Any`

Delete webhooks by ID.

`DELETE /rest/api/3/webhook`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_dynamic_webhooks_for_app(start_at: int | None = None, max_results: int | None = None) -> Any`

Get dynamic webhooks for app.

`GET /rest/api/3/webhook`

- Flags: read-only
- A step that uses it is safe: yes

### `register_dynamic_webhooks(body: dict[str, typing.Any]) -> Any`

Register dynamic webhooks.

`POST /rest/api/3/webhook`

- Flags: neither
- A step that uses it is safe: no

### `get_failed_webhooks(max_results: int | None = None, after: int | None = None) -> Any`

Get failed webhooks.

`GET /rest/api/3/webhook/failed`

- Flags: read-only
- A step that uses it is safe: yes

### `refresh_webhooks(body: dict[str, typing.Any]) -> Any`

Extend webhook life.

`PUT /rest/api/3/webhook/refresh`

- Flags: idempotent
- A step that uses it is safe: yes

### `read_workflow_from_history(body: dict[str, typing.Any]) -> Any`

Read workflow version from history.

`POST /rest/api/3/workflow/history`

- Flags: neither
- A step that uses it is safe: no

### `list_workflow_history(body: dict[str, typing.Any], expand: str | None = None) -> Any`

List workflow history entries.

`POST /rest/api/3/workflow/history/list`

- Flags: neither
- A step that uses it is safe: no

### `get_workflow_transition_rule_configurations(types: list[str], start_at: int | None = None, max_results: int | None = None, keys: list[str] | None = None, workflow_names: list[str] | None = None, with_tags: list[str] | None = None, expand: str | None = None) -> Any`

Get workflow transition rule configurations.

`GET /rest/api/3/workflow/rule/config`

- Flags: read-only
- A step that uses it is safe: yes

### `update_workflow_transition_rule_configurations(body: dict[str, typing.Any]) -> Any`

Update workflow transition rule configurations.

`PUT /rest/api/3/workflow/rule/config`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_workflow_transition_rule_configurations(body: dict[str, typing.Any]) -> Any`

Delete workflow transition rule configurations.

`PUT /rest/api/3/workflow/rule/config/delete`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workflows_paginated(start_at: int | None = None, max_results: int | None = None, workflow_name: list[str] | None = None, expand: str | None = None, query_string: str | None = None, order_by: str | None = None, is_active: bool | None = None) -> Any`

Get workflows paginated. Deprecated.

`GET /rest/api/3/workflow/search`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_inactive_workflow(entity_id: str) -> Any`

Delete inactive workflow.

`DELETE /rest/api/3/workflow/{entityId}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workflow_project_issue_type_usages(workflow_id: str, project_id: int, next_page_token: str | None = None, max_results: int | None = None) -> Any`

Get issue types in a project that are using a given workflow.

`GET /rest/api/3/workflow/{workflowId}/project/{projectId}/issueTypeUsages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_usages_for_workflow(workflow_id: str, next_page_token: str | None = None, max_results: int | None = None) -> Any`

Get projects using a given workflow.

`GET /rest/api/3/workflow/{workflowId}/projectUsages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_workflow_scheme_usages_for_workflow(workflow_id: str, next_page_token: str | None = None, max_results: int | None = None) -> Any`

Get workflow schemes which are using a given workflow.

`GET /rest/api/3/workflow/{workflowId}/workflowSchemes`

- Flags: read-only
- A step that uses it is safe: yes

### `read_workflows(body: dict[str, typing.Any]) -> Any`

Bulk get workflows.

`POST /rest/api/3/workflows`

- Flags: neither
- A step that uses it is safe: no

### `workflow_capabilities(workflow_id: str | None = None, project_id: str | None = None, issue_type_id: str | None = None) -> Any`

Get available workflow capabilities.

`GET /rest/api/3/workflows/capabilities`

- Flags: read-only
- A step that uses it is safe: yes

### `copy_workflow(body: dict[str, typing.Any]) -> Any`

Copy workflow.

`POST /rest/api/3/workflows/copy`

- Flags: neither
- A step that uses it is safe: no

### `create_workflows(body: dict[str, typing.Any]) -> Any`

Bulk create workflows.

`POST /rest/api/3/workflows/create`

- Flags: neither
- A step that uses it is safe: no

### `validate_create_workflows(body: dict[str, typing.Any]) -> Any`

Validate create workflows.

`POST /rest/api/3/workflows/create/validation`

- Flags: neither
- A step that uses it is safe: no

### `get_default_editor() -> Any`

Get the user's default workflow editor. Deprecated.

`GET /rest/api/3/workflows/defaultEditor`

- Flags: read-only
- A step that uses it is safe: yes

### `read_workflow_previews(body: dict[str, typing.Any]) -> Any`

Preview workflow.

`POST /rest/api/3/workflows/preview`

- Flags: neither
- A step that uses it is safe: no

### `search_workflows(start_at: int | None = None, max_results: int | None = None, expand: str | None = None, query_string: str | None = None, order_by: str | None = None, scope: str | None = None, is_active: bool | None = None, project_id: int | None = None) -> Any`

Search workflows.

`GET /rest/api/3/workflows/search`

- Flags: read-only
- A step that uses it is safe: yes

### `update_workflows(body: dict[str, typing.Any]) -> Any`

Bulk update workflows.

`POST /rest/api/3/workflows/update`

- Flags: neither
- A step that uses it is safe: no

### `validate_update_workflows(body: dict[str, typing.Any]) -> Any`

Validate update workflows.

`POST /rest/api/3/workflows/update/validation`

- Flags: neither
- A step that uses it is safe: no

### `get_all_workflow_schemes(start_at: int | None = None, max_results: int | None = None) -> Any`

Get all workflow schemes.

`GET /rest/api/3/workflowscheme`

- Flags: read-only
- A step that uses it is safe: yes

### `create_workflow_scheme(body: dict[str, typing.Any]) -> Any`

Create workflow scheme.

`POST /rest/api/3/workflowscheme`

- Flags: neither
- A step that uses it is safe: no

### `get_workflow_scheme_project_associations(project_id: list[int]) -> Any`

Get workflow scheme project associations.

`GET /rest/api/3/workflowscheme/project`

- Flags: read-only
- A step that uses it is safe: yes

### `assign_scheme_to_project(body: dict[str, typing.Any]) -> Any`

Assign workflow scheme to project.

`PUT /rest/api/3/workflowscheme/project`

- Flags: idempotent
- A step that uses it is safe: yes

### `switch_workflow_scheme_for_project(body: dict[str, typing.Any]) -> Any`

Switch workflow scheme for project.

`POST /rest/api/3/workflowscheme/project/switch`

- Flags: neither
- A step that uses it is safe: no

### `read_workflow_schemes(body: dict[str, typing.Any]) -> Any`

Bulk get workflow schemes.

`POST /rest/api/3/workflowscheme/read`

- Flags: neither
- A step that uses it is safe: no

### `update_schemes(body: dict[str, typing.Any]) -> Any`

Update workflow scheme.

`POST /rest/api/3/workflowscheme/update`

- Flags: neither
- A step that uses it is safe: no

### `get_required_workflow_scheme_mappings(body: dict[str, typing.Any]) -> Any`

Get required status mappings for workflow scheme update.

`POST /rest/api/3/workflowscheme/update/mappings`

- Flags: neither
- A step that uses it is safe: no

### `delete_workflow_scheme(id: int) -> Any`

Delete workflow scheme.

`DELETE /rest/api/3/workflowscheme/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workflow_scheme(id: int, return_draft_if_exists: bool | None = None) -> Any`

Get workflow scheme.

`GET /rest/api/3/workflowscheme/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_workflow_scheme(id: int, body: dict[str, typing.Any]) -> Any`

Classic update workflow scheme.

`PUT /rest/api/3/workflowscheme/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_workflow_scheme_draft_from_parent(id: int) -> Any`

Create draft workflow scheme.

`POST /rest/api/3/workflowscheme/{id}/createdraft`

- Flags: neither
- A step that uses it is safe: no

### `delete_default_workflow(id: int, update_draft_if_needed: bool | None = None) -> Any`

Delete default workflow.

`DELETE /rest/api/3/workflowscheme/{id}/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_default_workflow(id: int, return_draft_if_exists: bool | None = None) -> Any`

Get default workflow.

`GET /rest/api/3/workflowscheme/{id}/default`

- Flags: read-only
- A step that uses it is safe: yes

### `update_default_workflow(id: int, body: dict[str, typing.Any]) -> Any`

Update default workflow.

`PUT /rest/api/3/workflowscheme/{id}/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_workflow_scheme_draft(id: int) -> Any`

Delete draft workflow scheme.

`DELETE /rest/api/3/workflowscheme/{id}/draft`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workflow_scheme_draft(id: int) -> Any`

Get draft workflow scheme.

`GET /rest/api/3/workflowscheme/{id}/draft`

- Flags: read-only
- A step that uses it is safe: yes

### `update_workflow_scheme_draft(id: int, body: dict[str, typing.Any]) -> Any`

Update draft workflow scheme.

`PUT /rest/api/3/workflowscheme/{id}/draft`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_draft_default_workflow(id: int) -> Any`

Delete draft default workflow.

`DELETE /rest/api/3/workflowscheme/{id}/draft/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_draft_default_workflow(id: int) -> Any`

Get draft default workflow.

`GET /rest/api/3/workflowscheme/{id}/draft/default`

- Flags: read-only
- A step that uses it is safe: yes

### `update_draft_default_workflow(id: int, body: dict[str, typing.Any]) -> Any`

Update draft default workflow.

`PUT /rest/api/3/workflowscheme/{id}/draft/default`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_workflow_scheme_draft_issue_type(id: int, issue_type: str) -> Any`

Delete workflow for issue type in draft workflow scheme.

`DELETE /rest/api/3/workflowscheme/{id}/draft/issuetype/{issueType}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workflow_scheme_draft_issue_type(id: int, issue_type: str) -> Any`

Get workflow for issue type in draft workflow scheme.

`GET /rest/api/3/workflowscheme/{id}/draft/issuetype/{issueType}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_workflow_scheme_draft_issue_type(id: int, issue_type: str, body: dict[str, typing.Any]) -> Any`

Set workflow for issue type in draft workflow scheme.

`PUT /rest/api/3/workflowscheme/{id}/draft/issuetype/{issueType}`

- Flags: idempotent
- A step that uses it is safe: yes

### `publish_draft_workflow_scheme(id: int, body: dict[str, typing.Any], validate_only: bool | None = None) -> Any`

Publish draft workflow scheme.

`POST /rest/api/3/workflowscheme/{id}/draft/publish`

- Flags: neither
- A step that uses it is safe: no

### `delete_draft_workflow_mapping(id: int, workflow_name: str) -> Any`

Delete issue types for workflow in draft workflow scheme.

`DELETE /rest/api/3/workflowscheme/{id}/draft/workflow`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_draft_workflow(id: int, workflow_name: str | None = None) -> Any`

Get issue types for workflows in draft workflow scheme.

`GET /rest/api/3/workflowscheme/{id}/draft/workflow`

- Flags: read-only
- A step that uses it is safe: yes

### `update_draft_workflow_mapping(id: int, workflow_name: str, body: dict[str, typing.Any]) -> Any`

Set issue types for workflow in workflow scheme.

`PUT /rest/api/3/workflowscheme/{id}/draft/workflow`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_workflow_scheme_issue_type(id: int, issue_type: str, update_draft_if_needed: bool | None = None) -> Any`

Delete workflow for issue type in workflow scheme.

`DELETE /rest/api/3/workflowscheme/{id}/issuetype/{issueType}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workflow_scheme_issue_type(id: int, issue_type: str, return_draft_if_exists: bool | None = None) -> Any`

Get workflow for issue type in workflow scheme.

`GET /rest/api/3/workflowscheme/{id}/issuetype/{issueType}`

- Flags: read-only
- A step that uses it is safe: yes

### `set_workflow_scheme_issue_type(id: int, issue_type: str, body: dict[str, typing.Any]) -> Any`

Set workflow for issue type in workflow scheme.

`PUT /rest/api/3/workflowscheme/{id}/issuetype/{issueType}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_workflow_mapping(id: int, workflow_name: str, update_draft_if_needed: bool | None = None) -> Any`

Delete issue types for workflow in workflow scheme.

`DELETE /rest/api/3/workflowscheme/{id}/workflow`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_workflow(id: int, workflow_name: str | None = None, return_draft_if_exists: bool | None = None) -> Any`

Get issue types for workflows in workflow scheme.

`GET /rest/api/3/workflowscheme/{id}/workflow`

- Flags: read-only
- A step that uses it is safe: yes

### `update_workflow_mapping(id: int, workflow_name: str, body: dict[str, typing.Any]) -> Any`

Set issue types for workflow in workflow scheme.

`PUT /rest/api/3/workflowscheme/{id}/workflow`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_usages_for_workflow_scheme(workflow_scheme_id: str, next_page_token: str | None = None, max_results: int | None = None) -> Any`

Get projects which are using a given workflow scheme.

`GET /rest/api/3/workflowscheme/{workflowSchemeId}/projectUsages`

- Flags: read-only
- A step that uses it is safe: yes

### `get_ids_of_worklogs_deleted_since(since: int | None = None) -> Any`

Get IDs of deleted worklogs.

`GET /rest/api/3/worklog/deleted`

- Flags: read-only
- A step that uses it is safe: yes

### `get_worklogs_for_ids(body: dict[str, typing.Any], expand: str | None = None) -> Any`

Get worklogs.

`POST /rest/api/3/worklog/list`

- Flags: neither
- A step that uses it is safe: no

### `get_ids_of_worklogs_modified_since(since: int | None = None, expand: str | None = None) -> Any`

Get IDs of updated worklogs.

`GET /rest/api/3/worklog/updated`

- Flags: read-only
- A step that uses it is safe: yes

### `addon_properties_resource_get_addon_properties_get(addon_key: str) -> Any`

Get app properties.

`GET /rest/atlassian-connect/1/addons/{addonKey}/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `addon_properties_resource_delete_addon_property_delete(addon_key: str, property_key: str) -> Any`

Delete app property.

`DELETE /rest/atlassian-connect/1/addons/{addonKey}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `addon_properties_resource_get_addon_property_get(addon_key: str, property_key: str) -> Any`

Get app property.

`GET /rest/atlassian-connect/1/addons/{addonKey}/properties/{propertyKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `addon_properties_resource_put_addon_property_put(addon_key: str, property_key: str, body: Any) -> Any`

Set app property.

`PUT /rest/atlassian-connect/1/addons/{addonKey}/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `dynamic_modules_resource_remove_modules_delete(module_key: list[str] | None = None) -> Any`

Remove modules.

`DELETE /rest/atlassian-connect/1/app/module/dynamic`

- Flags: idempotent
- A step that uses it is safe: yes

### `dynamic_modules_resource_get_modules_get() -> Any`

Get modules.

`GET /rest/atlassian-connect/1/app/module/dynamic`

- Flags: read-only
- A step that uses it is safe: yes

### `dynamic_modules_resource_register_modules_post(body: dict[str, typing.Any]) -> Any`

Register modules.

`POST /rest/atlassian-connect/1/app/module/dynamic`

- Flags: neither
- A step that uses it is safe: no

### `app_issue_field_value_update_resource_update_issue_fields_put(atlassian_transfer_id: str, body: dict[str, typing.Any]) -> Any`

Bulk update custom field value.

`PUT /rest/atlassian-connect/1/migration/field`

- Flags: idempotent
- A step that uses it is safe: yes

### `migration_resource_update_entity_properties_value_put(entity_type: str, atlassian_transfer_id: str, body: list[dict[str, typing.Any]]) -> Any`

Bulk update entity properties.

`PUT /rest/atlassian-connect/1/migration/properties/{entityType}`

- Flags: idempotent
- A step that uses it is safe: yes

### `migration_resource_workflow_rule_search_post(atlassian_transfer_id: str, body: dict[str, typing.Any]) -> Any`

Get workflow transition rule configurations.

`POST /rest/atlassian-connect/1/migration/workflow/rule/search`

- Flags: neither
- A step that uses it is safe: no

### `connect_to_forge_migration_fetch_task_resource_fetch_migration_task_get(connect_key: str, jira_issue_fields_key: str) -> Any`

Get Connect issue field migration task.

`GET /rest/atlassian-connect/1/migration/{connectKey}/{jiraIssueFieldsKey}/task`

- Flags: read-only
- A step that uses it is safe: yes

### `connect_to_forge_migration_task_submission_resource_submit_task_post(connect_key: str, jira_issue_fields_key: str, retrigger_completed_migration: bool | None = None) -> Any`

Submit Connect issue field migration task.

`POST /rest/atlassian-connect/1/migration/{connectKey}/{jiraIssueFieldsKey}/task`

- Flags: neither
- A step that uses it is safe: no

### `service_registry_resource_services_get(service_ids: list[str]) -> Any`

Retrieve the attributes of service registries.

`GET /rest/atlassian-connect/1/service-registry`

- Flags: read-only
- A step that uses it is safe: yes

### `get_forge_app_property_keys() -> Any`

Get app property keys (Forge).

`GET /rest/forge/1/app/properties`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_forge_app_property(property_key: str) -> Any`

Delete app property (Forge).

`DELETE /rest/forge/1/app/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_forge_app_property(property_key: str) -> Any`

Get app property (Forge).

`GET /rest/forge/1/app/properties/{propertyKey}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_forge_app_property(property_key: str, body: Any) -> Any`

Set app property (Forge).

`PUT /rest/forge/1/app/properties/{propertyKey}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_worklogs_by_issue_id_and_worklog_id(body: dict[str, typing.Any]) -> Any`

Get worklogs by issue id and worklog id.

`POST /rest/internal/api/latest/worklog/bulk`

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

### `JiraApi`

Calls Jira Cloud.

```toml
[drivers.jira]
use = "skein_drivers_jira.driver:JiraApi"
```

Install: `uv add "skein-drivers-jira @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/jira"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the site: https://your-site.atlassian.net. With an OAuth token or a token with scopes: https://api.atlassian.com/ex/jira/<cloud id>. | `base_url` | `SKEIN_DRIVERS__JIRA__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__JIRA__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__JIRA__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__JIRA__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__JIRA__CLIENT_KEY` |
| `auth` | str | "basic" | no | basic (email and API token), bearer (an OAuth token) or none. | `auth` | `SKEIN_DRIVERS__JIRA__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__JIRA__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__JIRA__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-jira/0.1.1" | no | The name Jira sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__JIRA__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__JIRA__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__JIRA__MAX_PAGES` |
| `email` | str | "" | no | The account of the API token. Needed with auth basic. | `email` | `SKEIN_DRIVERS__JIRA__EMAIL` |

### `ScriptedJira`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.jira]
use = "skein_drivers_jira.driver:ScriptedJira"
```

Install: `uv add "skein-drivers-jira @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/jira"`

No settings.

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of Jira.
# Real ones are in <capability>.json.
answers:
  start_batch: {}
  start_uniform: {}
  search_agent_sessions: {}
  get_banner: {}
  set_banner: null
  get_custom_fields_configurations: {}
  update_multiple_custom_field_values: null
  get_custom_field_configuration: {}
  update_custom_field_configuration: null
  update_custom_field_value: null
  get_application_property: []
  get_advanced_settings: []
  set_application_property: {}
  get_all_application_roles: []
  get_application_role: {}
  get_attachment_content: null
  get_attachment_meta: {}
  get_attachment_thumbnail: null
  remove_attachment: null
  get_attachment: {}
  expand_attachment_for_humans: {}
  expand_attachment_for_machines: {}
  get_audit_records: {}
  get_all_system_avatars: {}
  submit_bulk_delete: {}
  get_bulk_editable_fields: {}
  submit_bulk_edit: {}
  submit_bulk_move: {}
  get_available_transitions: {}
  submit_bulk_transition: {}
  submit_bulk_unwatch: {}
  submit_bulk_watch: {}
  get_bulk_operation_progress: {}
  get_bulk_changelogs: {}
  get_all_user_data_classification_levels: {}
  get_comments_by_ids: {}
  get_comment_property_keys: {}
  delete_comment_property: null
  get_comment_property: {}
  set_comment_property: null
  find_components_for_projects: {}
  create_component: {}
  delete_component: null
  get_component: {}
  update_component: {}
  get_component_related_issues: {}
  get_field_association_schemes: {}
  create_field_association_scheme: {}
  remove_fields_associated_with_schemes: {}
  update_fields_associated_with_schemes: {}
  remove_field_association_scheme_item_parameters: null
  update_field_association_scheme_item_parameters: {}
  get_projects_with_field_schemes: {}
  associate_projects_to_field_association_schemes: {}
  delete_field_association_scheme: {}
  get_field_association_scheme_by_id: {}
  update_field_association_scheme: {}
  clone_field_association_scheme: {}
  search_field_association_scheme_fields: {}
  get_field_association_scheme_item_parameters: {}
  search_field_association_scheme_projects: {}
  get_configuration: {}
  get_selected_time_tracking_implementation: {}
  select_time_tracking_implementation: null
  get_available_time_tracking_implementations: []
  get_shared_time_tracking_configuration: {}
  set_shared_time_tracking_configuration: {}
  get_custom_field_option: {}
  get_all_dashboards: {}
  create_dashboard: {}
  bulk_edit_dashboards: {}
  get_all_available_dashboard_gadgets: {}
  get_dashboards_paginated: {}
  get_all_gadgets: {}
  add_gadget: {}
  remove_gadget: null
  update_gadget: null
  get_dashboard_item_property_keys: {}
  delete_dashboard_item_property: null
  get_dashboard_item_property: {}
  set_dashboard_item_property: null
  delete_dashboard: null
  get_dashboard: {}
  update_dashboard: {}
  copy_dashboard: {}
  get_policy: {}
  get_policies: {}
  get_events: []
  analyse_expression: {}
  evaluate_jira_expression: {}
  evaluate_jsis_jira_expression: {}
  get_fields: []
  create_custom_field: {}
  remove_associations: null
  create_associations: null
  get_fields_paginated: {}
  get_trashed_fields_paginated: {}
  update_custom_field: null
  get_field_project_associations: {}
  get_contexts_for_field: {}
  create_custom_field_context: {}
  get_default_values: {}
  set_default_values: null
  get_context_default_values: {}
  set_context_default_values: null
  get_issue_type_mappings_for_contexts: {}
  get_custom_field_contexts_for_projects_and_issue_types: {}
  get_project_context_mapping: {}
  delete_custom_field_context: null
  update_custom_field_context: null
  add_issue_types_to_context: null
  remove_issue_types_from_context: null
  get_options_for_context: {}
  create_custom_field_option: {}
  update_custom_field_option: {}
  reorder_custom_field_options: null
  delete_custom_field_option: null
  replace_custom_field_option: null
  assign_projects_to_custom_field_context: null
  remove_custom_field_context_from_projects: null
  get_contexts_for_field_deprecated: {}
  get_screens_for_field: {}
  get_all_issue_field_options: {}
  create_issue_field_option: {}
  get_selectable_issue_field_options: {}
  get_visible_issue_field_options: {}
  delete_issue_field_option: null
  get_issue_field_option: {}
  update_issue_field_option: {}
  replace_issue_field_option: null
  delete_custom_field: null
  restore_custom_field: null
  trash_custom_field: null
  get_all_field_configurations: {}
  create_field_configuration: {}
  delete_field_configuration: null
  update_field_configuration: null
  get_field_configuration_items: {}
  update_field_configuration_items: null
  get_all_field_configuration_schemes: {}
  create_field_configuration_scheme: {}
  get_field_configuration_scheme_mappings: {}
  get_field_configuration_scheme_project_mapping: {}
  assign_field_configuration_scheme_to_project: null
  delete_field_configuration_scheme: null
  update_field_configuration_scheme: null
  set_field_configuration_scheme_mapping: null
  remove_issue_types_from_global_field_configuration_scheme: null
  create_filter: {}
  get_default_share_scope: {}
  set_default_share_scope: {}
  get_favourite_filters: []
  get_my_filters: []
  get_filters_paginated: {}
  delete_filter: null
  get_filter: {}
  update_filter: {}
  reset_columns: null
  get_columns: []
  set_columns: null
  delete_favourite_for_filter: {}
  set_favourite_for_filter: {}
  change_filter_owner: null
  get_share_permissions: []
  add_share_permission: []
  delete_share_permission: null
  get_share_permission: {}
  bulk_pin_unpin_projects_async: {}
  get_bulk_pin_status: {}
  remove_group: null
  get_group: {}
  create_group: {}
  bulk_get_groups: {}
  get_users_from_group: {}
  remove_user_from_group: null
  add_user_to_group: {}
  find_groups: {}
  find_users_and_groups: {}
  get_license: {}
  get_audit_entries: {}
  create_issue: {}
  archive_issues_async: null
  archive_issues: {}
  create_issues: {}
  bulk_fetch_issues: {}
  get_create_issue_meta: {}
  get_create_issue_meta_issue_types: {}
  get_create_issue_meta_issue_type_id: {}
  get_issue_adf_limit_report: {}
  get_issue_limit_report: {}
  get_issue_picker_resource: {}
  bulk_set_issues_properties_list: null
  bulk_set_issue_properties_by_issue: null
  bulk_delete_issue_property: null
  bulk_set_issue_property: null
  unarchive_issues: {}
  get_is_watching_issue_bulk: {}
  delete_issue: null
  get_issue: {}
  edit_issue: null
  get_repositories: {}
  assign_issue: null
  add_attachment: []
  get_change_logs: {}
  get_change_logs_by_ids: {}
  get_comments: {}
  add_comment: {}
  delete_comment: null
  get_comment: {}
  update_comment: {}
  get_edit_issue_meta: {}
  notify: null
  get_issue_property_keys: {}
  delete_issue_property: null
  get_issue_property: {}
  set_issue_property: null
  delete_remote_issue_link_by_global_id: null
  get_remote_issue_links: []
  create_or_update_remote_issue_link: {}
  delete_remote_issue_link_by_id: null
  get_remote_issue_link_by_id: {}
  update_remote_issue_link: null
  get_transitions: {}
  do_transition: null
  remove_vote: null
  get_votes: {}
  add_vote: null
  remove_watcher: null
  get_issue_watchers: {}
  add_watcher: null
  bulk_delete_worklogs: null
  get_issue_worklog: {}
  add_worklog: {}
  bulk_move_worklogs: null
  delete_worklog: null
  get_worklog: {}
  update_worklog: {}
  get_worklog_property_keys: {}
  delete_worklog_property: null
  get_worklog_property: {}
  set_worklog_property: null
  link_issues: null
  delete_issue_link: null
  get_issue_link: {}
  get_issue_link_types: {}
  create_issue_link_type: {}
  delete_issue_link_type: null
  get_issue_link_type: {}
  update_issue_link_type: {}
  export_archived_issues: {}
  get_issue_security_schemes: {}
  create_issue_security_scheme: {}
  get_security_levels: {}
  set_default_levels: null
  get_security_level_members: {}
  search_projects_using_security_schemes: {}
  associate_schemes_to_projects: null
  search_security_schemes: {}
  get_issue_security_scheme: {}
  update_issue_security_scheme: null
  get_issue_security_level_members: {}
  delete_security_scheme: null
  add_security_level: null
  remove_level: null
  update_security_level: null
  add_security_level_members: null
  remove_member_from_security_level: null
  get_issue_all_types: []
  create_issue_type: {}
  get_issue_types_for_project: []
  delete_issue_type: null
  get_issue_type: {}
  update_issue_type: {}
  get_alternative_issue_types: []
  create_issue_type_avatar: {}
  get_issue_type_property_keys: {}
  delete_issue_type_property: null
  get_issue_type_property: {}
  set_issue_type_property: null
  get_all_issue_type_schemes: {}
  create_issue_type_scheme: {}
  get_issue_type_schemes_mapping: {}
  get_issue_type_scheme_for_projects: {}
  assign_issue_type_scheme_to_project: null
  delete_issue_type_scheme: null
  update_issue_type_scheme: null
  add_issue_types_to_issue_type_scheme: null
  reorder_issue_types_in_issue_type_scheme: null
  remove_issue_type_from_issue_type_scheme: null
  get_issue_type_screen_schemes: {}
  create_issue_type_screen_scheme: {}
  get_issue_type_screen_scheme_mappings: {}
  get_issue_type_screen_scheme_project_associations: {}
  assign_issue_type_screen_scheme_to_project: null
  delete_issue_type_screen_scheme: null
  update_issue_type_screen_scheme: null
  append_mappings_for_issue_type_screen_scheme: null
  update_default_screen_scheme: null
  remove_mappings_from_issue_type_screen_scheme: null
  get_projects_for_issue_type_screen_scheme: {}
  get_auto_complete: {}
  get_auto_complete_post: {}
  get_field_auto_complete_for_query_string: {}
  get_precomputations: {}
  update_precomputations: {}
  get_precomputations_by_id: {}
  match_issues: {}
  parse_jql_queries: {}
  migrate_queries: {}
  sanitise_jql_queries: {}
  get_all_labels: {}
  get_approximate_license_count: {}
  get_approximate_application_license_count: {}
  get_my_permissions: {}
  remove_preference: null
  get_preference: null
  set_preference: null
  get_locale: {}
  set_locale: null
  get_current_user: {}
  get_notification_schemes: {}
  create_notification_scheme: {}
  get_notification_scheme_to_project_mappings: {}
  get_notification_scheme: {}
  update_notification_scheme: null
  add_notifications: null
  delete_notification_scheme: null
  remove_notification_from_notification_scheme: null
  get_all_permissions: {}
  get_bulk_permissions: {}
  get_permitted_projects: {}
  get_all_permission_schemes: {}
  create_permission_scheme: {}
  delete_permission_scheme: null
  get_permission_scheme: {}
  update_permission_scheme: {}
  get_permission_scheme_grants: {}
  create_permission_grant: {}
  delete_permission_scheme_entity: null
  get_permission_scheme_grant: {}
  get_plans: {}
  create_plan: null
  get_plan: {}
  update_plan: null
  archive_plan: null
  duplicate_plan: null
  get_teams: {}
  add_atlassian_team: null
  remove_atlassian_team: null
  get_atlassian_team: {}
  update_atlassian_team: null
  create_plan_only_team: null
  delete_plan_only_team: null
  get_plan_only_team: {}
  update_plan_only_team: null
  trash_plan: null
  list_policies: {}
  get_policy_state: []
  set_project_policies: null
  get_project_rules: []
  validate_policy_application: null
  add_policy_to_projects: {}
  remove_policy_from_projects: {}
  get_priorities: []
  create_priority: {}
  set_default_priority: null
  move_priorities: null
  search_priorities: {}
  delete_priority: null
  get_priority: {}
  update_priority: null
  get_priority_schemes: {}
  create_priority_scheme: {}
  suggested_priorities_for_mappings: {}
  get_available_priorities_by_priority_scheme: {}
  delete_priority_scheme: null
  update_priority_scheme: {}
  get_priorities_by_priority_scheme: {}
  get_projects_by_priority_scheme: {}
  get_all_projects: []
  create_project: {}
  create_project_with_custom_template: null
  edit_template: null
  live_template: {}
  remove_template: null
  save_template: {}
  get_recent: []
  search_projects: {}
  get_all_project_types: []
  get_all_accessible_project_types: []
  get_project_type_by_key: {}
  get_accessible_project_type_by_key: {}
  delete_project: null
  get_project: {}
  update_project: {}
  archive_project: null
  update_project_avatar: null
  delete_project_avatar: null
  create_project_avatar: {}
  get_all_project_avatars: {}
  get_project_classification_config: null
  remove_default_project_classification: null
  get_default_project_classification: null
  update_default_project_classification: null
  get_project_components_paginated: {}
  get_project_components: []
  delete_project_asynchronously: null
  get_features_for_project: {}
  toggle_feature_for_project: {}
  get_project_property_keys: {}
  delete_project_property: null
  get_project_property: {}
  set_project_property: null
  restore: {}
  get_project_roles: {}
  delete_actor: null
  get_project_role: {}
  add_actor_users: {}
  set_actors: {}
  get_project_role_details: []
  get_all_statuses: []
  get_project_versions_paginated: {}
  get_project_versions: []
  get_project_email: {}
  update_project_email: null
  get_hierarchy: {}
  get_project_issue_security_scheme: {}
  get_notification_scheme_for_project: {}
  get_assigned_permission_scheme: {}
  assign_permission_scheme: {}
  get_security_levels_for_project: {}
  get_all_project_categories: []
  create_project_category: {}
  remove_project_category: null
  get_project_category_by_id: {}
  update_project_category: {}
  get_project_fields: {}
  validate_project_key: {}
  get_valid_project_key: null
  get_valid_project_name: null
  redact: null
  get_redaction_status: {}
  get_resolutions: []
  create_resolution: {}
  set_default_resolution: null
  move_resolutions: null
  search_resolutions: {}
  delete_resolution: null
  get_resolution: {}
  update_resolution: null
  get_all_project_roles: []
  create_project_role: {}
  delete_project_role: null
  get_project_role_by_id: {}
  partial_update_project_role: {}
  fully_update_project_role: {}
  delete_project_role_actors_from_role: {}
  get_project_role_actors_for_role: {}
  add_project_role_actors_to_role: {}
  get_screens: {}
  create_screen: {}
  add_field_to_default_screen: null
  get_bulk_screen_tabs: null
  delete_screen: null
  update_screen: {}
  get_available_screen_fields: []
  get_all_screen_tabs: []
  add_screen_tab: {}
  delete_screen_tab: null
  rename_screen_tab: {}
  get_all_screen_tab_fields: []
  add_screen_tab_field: {}
  remove_screen_tab_field: null
  move_screen_tab_field: null
  move_screen_tab: null
  get_screen_schemes: {}
  create_screen_scheme: {}
  delete_screen_scheme: null
  update_screen_scheme: null
  search_for_issues_using_jql: {}
  search_for_issues_using_jql_post: {}
  count_issues: {}
  search_and_reconsile_issues_using_jql: {}
  search_and_reconsile_issues_using_jql_post: {}
  get_issue_security_level: {}
  get_server_info: {}
  get_issue_navigator_default_columns: []
  set_issue_navigator_default_columns: null
  get_statuses: []
  get_status: {}
  get_status_categories: []
  get_status_category: {}
  delete_statuses_by_id: null
  get_statuses_by_id: []
  create_statuses: []
  update_statuses: null
  get_statuses_by_name: []
  search: {}
  get_project_issue_type_usages_for_status: {}
  get_project_usages_for_status: {}
  get_workflow_usages_for_status: {}
  get_task: {}
  cancel_task: null
  get_ui_modifications: {}
  create_ui_modification: {}
  delete_ui_modification: null
  update_ui_modification: null
  get_avatars: {}
  store_avatar: {}
  delete_avatar: null
  get_avatar_image_by_type: {}
  get_avatar_image_by_id: {}
  get_avatar_image_by_owner: {}
  remove_user: null
  get_user: {}
  create_user: {}
  find_bulk_assignable_users: []
  find_assignable_users: []
  bulk_get_users: {}
  bulk_get_users_migration: []
  reset_user_columns: null
  get_user_default_columns: []
  set_user_columns: null
  get_user_email: {}
  get_user_email_bulk: {}
  get_user_groups: []
  find_users_with_all_permissions: []
  find_users_for_picker: {}
  get_user_property_keys: {}
  delete_user_property: null
  get_user_property: {}
  set_user_property: null
  find_users: []
  find_users_by_query: {}
  find_user_keys_by_query: {}
  find_users_with_browse_permission: []
  get_all_users_default: []
  get_all_users: []
  create_version: {}
  delete_version: null
  get_version: {}
  update_version: {}
  merge_versions: null
  move_version: {}
  get_version_related_issues: {}
  get_related_work: []
  create_related_work: {}
  update_related_work: {}
  delete_and_replace_version: null
  get_version_unresolved_issues: {}
  delete_related_work: null
  delete_webhook_by_id: null
  get_dynamic_webhooks_for_app: {}
  register_dynamic_webhooks: {}
  get_failed_webhooks: {}
  refresh_webhooks: {}
  read_workflow_from_history: {}
  list_workflow_history: {}
  get_workflow_transition_rule_configurations: {}
  update_workflow_transition_rule_configurations: {}
  delete_workflow_transition_rule_configurations: {}
  get_workflows_paginated: {}
  delete_inactive_workflow: null
  get_workflow_project_issue_type_usages: {}
  get_project_usages_for_workflow: {}
  get_workflow_scheme_usages_for_workflow: {}
  read_workflows: {}
  workflow_capabilities: {}
  copy_workflow: {}
  create_workflows: {}
  validate_create_workflows: {}
  get_default_editor: {}
  read_workflow_previews: {}
  search_workflows: {}
  update_workflows: {}
  validate_update_workflows: {}
  get_all_workflow_schemes: {}
  create_workflow_scheme: {}
  get_workflow_scheme_project_associations: {}
  assign_scheme_to_project: null
  switch_workflow_scheme_for_project: null
  read_workflow_schemes: []
  update_schemes: null
  get_required_workflow_scheme_mappings: {}
  delete_workflow_scheme: null
  get_workflow_scheme: {}
  update_workflow_scheme: {}
  create_workflow_scheme_draft_from_parent: {}
  delete_default_workflow: {}
  get_default_workflow: {}
  update_default_workflow: {}
  delete_workflow_scheme_draft: null
  get_workflow_scheme_draft: {}
  update_workflow_scheme_draft: {}
  delete_draft_default_workflow: {}
  get_draft_default_workflow: {}
  update_draft_default_workflow: {}
  delete_workflow_scheme_draft_issue_type: {}
  get_workflow_scheme_draft_issue_type: {}
  set_workflow_scheme_draft_issue_type: {}
  publish_draft_workflow_scheme: null
  delete_draft_workflow_mapping: null
  get_draft_workflow: {}
  update_draft_workflow_mapping: {}
  delete_workflow_scheme_issue_type: {}
  get_workflow_scheme_issue_type: {}
  set_workflow_scheme_issue_type: {}
  delete_workflow_mapping: null
  get_workflow: {}
  update_workflow_mapping: {}
  get_project_usages_for_workflow_scheme: {}
  get_ids_of_worklogs_deleted_since: {}
  get_worklogs_for_ids: []
  get_ids_of_worklogs_modified_since: {}
  addon_properties_resource_get_addon_properties_get: {}
  addon_properties_resource_delete_addon_property_delete: null
  addon_properties_resource_get_addon_property_get: {}
  addon_properties_resource_put_addon_property_put: {}
  dynamic_modules_resource_remove_modules_delete: null
  dynamic_modules_resource_get_modules_get: {}
  dynamic_modules_resource_register_modules_post: null
  app_issue_field_value_update_resource_update_issue_fields_put: null
  migration_resource_update_entity_properties_value_put: null
  migration_resource_workflow_rule_search_post: {}
  connect_to_forge_migration_fetch_task_resource_fetch_migration_task_get: {}
  connect_to_forge_migration_task_submission_resource_submit_task_post: null
  service_registry_resource_services_get: []
  get_forge_app_property_keys: {}
  delete_forge_app_property: null
  get_forge_app_property: {}
  put_forge_app_property: {}
  get_worklogs_by_issue_id_and_worklog_id: {}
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
