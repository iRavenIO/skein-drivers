# Driver `sentry`

API Reference.

Package `skein-drivers-sentry` · interface 1

## About

295 operations, by tag, and a raw call for each method:

- Users: retrieve_api_index, list_organizations, retrieve_user_details
- Organizations: get_organization, update_organization,
  get_organization_chunk_upload_options, upload_organization_chunks,
  resolve_organization_event_id, list_organization_members, add_organization_member,
  get_organization_member, update_organization_member, delete_organization_member,
  list_organization_auth_tokens, create_organization_auth_token,
  delete_organization_auth_token, list_organization_project_keys,
  list_organization_projects, list_organization_relay_usage, list_organization_repos,
  list_organization_repo_commits, resolve_organization_short_id,
  get_organization_stats_summary, list_organization_stats_v2
- Explore: list_organization_ai_conversations, retrieve_organization_ai_conversation,
  list_organization_events, list_organization_events_dropped,
  list_organization_events_timeseries, star_organization_service_span,
  unstar_organization_service_span, list_organization_trace_metrics,
  retrieve_trace_item_statistics, list_organization_trace_logs,
  retrieve_project_trace_item
- Releases: assemble_organization_artifact_bundle,
  list_organization_release_threshold_statuses, list_organization_releases,
  create_organization_release, get_organization_release, update_organization_release,
  delete_organization_release, list_organization_release_commits,
  list_organization_release_deploys, create_organization_release_deploy,
  list_organization_release_files, upload_organization_release_file,
  get_organization_release_file, update_organization_release_file,
  delete_organization_release_file, get_organization_previous_release_with_commits,
  get_organization_sessions, list_project_releases, list_project_release_commits,
  list_project_release_files, upload_project_release_file, get_project_release_file,
  update_project_release_file, delete_project_release_file,
  get_project_release_setup_completion, retrieve_files_changed_in_a_release_s_commits
- Monitors: fetch_organization_available_actions, list_organization_detectors,
  update_organization_detectors, delete_organization_detectors,
  get_organization_detector, update_organization_detector, delete_organization_detector,
  create_organization_project_detector, list_organization_workflows,
  create_organization_workflow, update_organization_workflows,
  delete_organization_workflows, get_organization_workflow,
  update_organization_workflow, delete_organization_workflow
- Integrations: list_organization_code_mappings, create_organization_code_mapping,
  update_organization_code_mapping, delete_organization_code_mapping,
  bulk_upsert_organization_code_mappings, list_organization_codeowners_associations,
  get_organization_config_integrations, create_organization_external_user,
  update_organization_external_user, delete_organization_external_user,
  list_organization_forwarding, create_organization_forwarding,
  update_organization_forwarding, delete_organization_forwarding,
  list_organization_integrations, get_organization_integration,
  delete_organization_integration, update_organization_repository_settings,
  list_stack_code_mapping_prefixes, get_project_stacktrace_link,
  create_team_external_team, update_team_external_team, delete_team_external_team
- Dashboards: list_organization_dashboards, create_organization_dashboard,
  get_organization_dashboard, update_organization_dashboard,
  delete_organization_dashboard, list_organization_dashboard_revisions,
  restore_organization_dashboard_revision
- Discover: list_organization_discover_saved_queries,
  create_organization_discover_saved_query, get_organization_discover_saved_query,
  update_organization_discover_saved_query, delete_organization_discover_saved_query,
  list_organization_tags, list_organization_trace_item_attributes,
  get_organization_trace_meta, get_organization_trace
- Projects: resolve_organization_dsn, create_organization_project, get_project,
  update_project, delete_project, list_project_code_owners, create_project_code_owners,
  retrieve_project_code_owners, update_project_code_owners, delete_project_code_owners,
  list_a_project_s_custom_inbound_filters, create_a_custom_inbound_filter,
  retrieve_a_custom_inbound_filter, update_a_custom_inbound_filter,
  delete_a_custom_inbound_filter, assemble_project_debug_files,
  list_project_debug_files, list_project_filters, update_project_filter,
  list_project_keys, create_project_key, get_project_key, update_project_key,
  delete_project_key, list_project_members, get_project_ownership,
  update_project_ownership, list_project_repositories, link_project_repository,
  list_project_seer_repositories, add_project_seer_repositories,
  replace_project_seer_repositories, list_project_stats, list_project_symbol_sources,
  add_project_symbol_source, update_project_symbol_source, delete_project_symbol_source,
  add_project_team, delete_project_team, list_a_project_s_user_feedback,
  submit_user_feedback, list_project_users, create_team_project, list_a_tag_s_values,
  list_a_project_s_service_hooks, register_a_new_service_hook, retrieve_a_service_hook,
  update_a_service_hook, remove_a_service_hook, enable_spike_protection,
  disable_spike_protection
- Environments: list_organization_environments, list_project_environments,
  bulk_update_project_environments, get_project_environment, update_project_environment
- Flags: list_organization_flag_logs, retrieve_organization_flag_log
- Events: list_organization_issue_views, create_organization_issue_view,
  list_organization_issues, update_organization_issues, delete_organization_issues,
  list_project_events, get_project_event, list_project_event_attachments,
  get_project_event_attachment, get_project_event_source_map_debug,
  list_a_project_s_issues, bulk_mutate_a_list_of_issues, bulk_remove_a_list_of_issues,
  get_organization_issue, update_organization_issue, delete_organization_issue,
  list_organization_issue_events, get_organization_issue_event,
  list_organization_issue_hashes, get_organization_issue_tag,
  list_organization_issue_tag_values, get_organization_shared_issue
- Integration: validate_organization_integration_channel,
  list_organization_integration_channels, list_organization_integration_repositories,
  list_organization_sentry_app_components, list_organization_sentry_apps,
  execute_sentry_app_installation_external_issue_action,
  get_sentry_app_installation_external_request_options, get_sentry_app,
  update_sentry_app, delete_sentry_app,
  list_an_organization_s_integration_platform_installations,
  create_or_update_an_external_issue, delete_an_external_issue,
  list_organization_issue_external_issues, delete_organization_issue_external_issue,
  list_organization_issue_integrations,
  retrieve_an_integration_s_issue_config_for_an_issue,
  create_an_external_issue_and_link_it_to_an_issue,
  link_an_existing_external_issue_to_an_issue, unlink_an_external_issue_from_an_issue
- Teams: add_organization_member_team, update_organization_member_team,
  delete_organization_member_team, list_organization_teams, create_organization_team,
  list_organization_user_teams, list_project_teams, get_team, update_team, delete_team,
  list_team_members, list_team_projects
- Crons: list_organization_monitors, create_organization_monitor,
  get_organization_monitor, update_organization_monitor, delete_organization_monitor,
  list_organization_monitor_checkins, get_project_monitor, update_project_monitor,
  delete_project_monitor, list_project_monitor_checkins
- Notebooks: create_a_notebook, retrieve_a_notebook, create_a_notebook_block,
  update_a_notebook_block, delete_a_notebook_block, reorder_notebook_blocks
- Spike Protection: list_organization_notifications_actions,
  create_organization_notifications_action, get_organization_notifications_action,
  update_organization_notifications_action, delete_organization_notifications_action
- Mobile Builds: get_organization_preprod_artifact_install_details,
  get_organization_preprod_artifact_size_analysis, assemble_project_preprod_artifact,
  get_project_preprod_size_analysis_status_check_rules,
  create_project_preprod_size_analysis_skipped_status_check,
  get_project_installable_build_latest
- Snapshots: get_organization_preprod_artifact_snapshot,
  delete_organization_preprod_artifact_snapshot,
  get_organization_preprod_snapshot_archive_status,
  start_organization_preprod_snapshot_archive,
  get_organization_preprod_artifact_snapshot_image,
  get_organization_preprod_artifact_snapshot_latest_base,
  get_project_preprod_snapshot_status_check_rules,
  create_project_preprod_snapshot_skipped_status_check,
  upload_project_preprod_artifact_snapshot
- Profiling: list_organization_profiling_chunks, get_organization_profiling_flamegraph,
  get_project_profiling_profile
- Replays: get_organization_replay_count, list_organization_replay_selectors,
  list_organization_replays, get_organization_replay, delete_project_replay,
  list_project_replay_clicks, list_project_replay_recording_segments,
  get_project_replay_recording_segment, list_project_replay_viewed_by,
  list_project_replay_deletion_jobs, create_project_replay_deletion_job,
  get_project_replay_deletion_job
- SCIM: list_organization_scim_v2_groups, provision_organization_scim_v2_group,
  get_organization_scim_v2_group, update_organization_scim_v2_group,
  delete_organization_scim_v2_group, list_organization_scim_v2_resource_types,
  get_organization_scim_v2_resource_type, get_organization_scim_v2_schema,
  get_organization_scim_v2_service_provider_config, list_organization_scim_v2_users,
  provision_organization_scim_v2_user, get_organization_scim_v2_user,
  update_organization_scim_v2_user, delete_organization_scim_v2_user
- Seer: list_seer_models, get_organization_issue_autofix_state,
  start_organization_issue_autofix

## Capabilities

### `retrieve_api_index() -> Any`

Retrieve the Current Credentials.

`GET /`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organizations(owner: bool | None = None, cursor: str | None = None, query: str | None = None, sort_by: str | None = None, per_page: int | None = None) -> Any`

List Your Organizations.

`GET /organizations/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization(organization_id_or_slug: str, detailed: str | None = None) -> Any`

Retrieve an Organization.

`GET /organizations/{organization_id_or_slug}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization(organization_id_or_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an Organization.

`PUT /organizations/{organization_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_ai_conversations(organization_id_or_slug: str, project: list[int | str] | None = None, environment: list[str] | None = None, stats_period: str | None = None, start: str | None = None, end: str | None = None, query: str | None = None, sort: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List an Organization's AI Conversations.

`GET /organizations/{organization_id_or_slug}/agents/conversations/`

- Flags: read-only
- A step that uses it is safe: yes

### `retrieve_organization_ai_conversation(organization_id_or_slug: str, conversation_id: str, project: list[int | str] | None = None, environment: list[str] | None = None, stats_period: str | None = None, start: str | None = None, end: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

Retrieve an Organization's AI Conversation.

`GET /organizations/{organization_id_or_slug}/agents/conversations/{conversation_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `assemble_organization_artifact_bundle(organization_id_or_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Assemble an Artifact Bundle.

`POST /organizations/{organization_id_or_slug}/artifactbundle/assemble/`

- Flags: neither
- A step that uses it is safe: no

### `fetch_organization_available_actions(organization_id_or_slug: str, type: list[str] | None = None) -> Any`

List Available Alert Actions.

`GET /organizations/{organization_id_or_slug}/available-actions/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_chunk_upload_options(organization_id_or_slug: str) -> Any`

Retrieve Chunk Upload Options.

`GET /organizations/{organization_id_or_slug}/chunk-upload/`

- Flags: read-only
- A step that uses it is safe: yes

### `upload_organization_chunks(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Upload File Chunks.

`POST /organizations/{organization_id_or_slug}/chunk-upload/`

- Flags: neither
- A step that uses it is safe: no

### `list_organization_code_mappings(organization_id_or_slug: str, integration_id: str | None = None, project: list[str] | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List an Organization's Code Mappings.

`GET /organizations/{organization_id_or_slug}/code-mappings/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_code_mapping(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create an Organization Code Mapping.

`POST /organizations/{organization_id_or_slug}/code-mappings/`

- Flags: neither
- A step that uses it is safe: no

### `update_organization_code_mapping(organization_id_or_slug: str, config_id: int, body: dict[str, typing.Any]) -> Any`

Update an Organization Code Mapping.

`PUT /organizations/{organization_id_or_slug}/code-mappings/{config_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_code_mapping(organization_id_or_slug: str, config_id: int) -> Any`

Delete an Organization Code Mapping.

`DELETE /organizations/{organization_id_or_slug}/code-mappings/{config_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `bulk_upsert_organization_code_mappings(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create or Update Organization Code Mappings in Bulk.

`POST /organizations/{organization_id_or_slug}/code-mappings/bulk/`

- Flags: neither
- A step that uses it is safe: no

### `list_organization_codeowners_associations(organization_id_or_slug: str, project: list[str] | None = None, provider: str | None = None) -> Any`

List Code Owner Associations.

`GET /organizations/{organization_id_or_slug}/codeowners-associations/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_config_integrations(organization_id_or_slug: str, provider_key: str | None = None) -> Any`

Get Integration Provider Information.

`GET /organizations/{organization_id_or_slug}/config/integrations/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_dashboards(organization_id_or_slug: str, filter: list[str] | None = None, query: str | None = None, sort: str | None = None, pin: str | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

List an Organization's Custom Dashboards.

`GET /organizations/{organization_id_or_slug}/dashboards/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_dashboard(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a New Dashboard for an Organization.

`POST /organizations/{organization_id_or_slug}/dashboards/`

- Flags: neither
- A step that uses it is safe: no

### `get_organization_dashboard(organization_id_or_slug: str, dashboard_id: int) -> Any`

Retrieve an Organization's Custom Dashboard.

`GET /organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_dashboard(organization_id_or_slug: str, dashboard_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Edit an Organization's Custom Dashboard.

`PUT /organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_dashboard(organization_id_or_slug: str, dashboard_id: int) -> Any`

Delete an Organization's Custom Dashboard.

`DELETE /organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_dashboard_revisions(organization_id_or_slug: str, dashboard_id: int, per_page: int | None = None, cursor: str | None = None) -> Any`

List a Custom Dashboard's Revisions.

`GET /organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/revisions/`

- Flags: read-only
- A step that uses it is safe: yes

### `restore_organization_dashboard_revision(organization_id_or_slug: str, dashboard_id: int, revision_id: int) -> Any`

Restore a Custom Dashboard Revision.

`POST /organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/revisions/{revision_id}/restore/`

- Flags: neither
- A step that uses it is safe: no

### `list_organization_detectors(organization_id_or_slug: str, project: list[int | str] | None = None, query: str | None = None, sort_by: str | None = None, id: list[int] | None = None, type: list[str] | None = None, enabled: bool | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

Fetch an Organization's Monitors.

`GET /organizations/{organization_id_or_slug}/detectors/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_detectors(organization_id_or_slug: str, body: dict[str, typing.Any], project: list[int | str] | None = None, query: str | None = None, id: list[int] | None = None) -> Any`

Mutate an Organization's Monitors.

`PUT /organizations/{organization_id_or_slug}/detectors/`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `delete_organization_detectors(organization_id_or_slug: str, project: list[int | str] | None = None, query: str | None = None, sort_by: str | None = None, id: list[int] | None = None) -> Any`

Bulk Delete Monitors.

`DELETE /organizations/{organization_id_or_slug}/detectors/`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `get_organization_detector(organization_id_or_slug: str, detector_id: int) -> Any`

Fetch a Monitor.

`GET /organizations/{organization_id_or_slug}/detectors/{detector_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_detector(organization_id_or_slug: str, detector_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a Monitor by ID.

`PUT /organizations/{organization_id_or_slug}/detectors/{detector_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_detector(organization_id_or_slug: str, detector_id: int) -> Any`

Delete a Monitor.

`DELETE /organizations/{organization_id_or_slug}/detectors/{detector_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_discover_saved_queries(organization_id_or_slug: str, per_page: int | None = None, cursor: str | None = None, query: str | None = None, sort_by: str | None = None) -> Any`

List an Organization's Discover Saved Queries.

`GET /organizations/{organization_id_or_slug}/discover/saved/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_discover_saved_query(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a New Saved Query.

`POST /organizations/{organization_id_or_slug}/discover/saved/`

- Flags: neither
- A step that uses it is safe: no

### `get_organization_discover_saved_query(organization_id_or_slug: str, query_id: int) -> Any`

Retrieve an Organization's Discover Saved Query.

`GET /organizations/{organization_id_or_slug}/discover/saved/{query_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_discover_saved_query(organization_id_or_slug: str, query_id: int, body: dict[str, typing.Any]) -> Any`

Edit an Organization's Discover Saved Query.

`PUT /organizations/{organization_id_or_slug}/discover/saved/{query_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_discover_saved_query(organization_id_or_slug: str, query_id: int) -> Any`

Delete an Organization's Discover Saved Query.

`DELETE /organizations/{organization_id_or_slug}/discover/saved/{query_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `resolve_organization_dsn(organization_id_or_slug: str, dsn: str) -> Any`

Resolve a DSN to Its Project.

`GET /organizations/{organization_id_or_slug}/dsn-lookup/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_environments(organization_id_or_slug: str, visibility: str | None = None) -> Any`

List an Organization's Environments.

`GET /organizations/{organization_id_or_slug}/environments/`

- Flags: read-only
- A step that uses it is safe: yes

### `resolve_organization_event_id(organization_id_or_slug: str, event_id: str) -> Any`

Resolve an Event ID.

`GET /organizations/{organization_id_or_slug}/eventids/{event_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_events(organization_id_or_slug: str, field: list[str], dataset: str, end: str | None = None, environment: list[str] | None = None, referrer: str | None = None, project: list[int | str] | None = None, start: str | None = None, stats_period: str | None = None, per_page: int | None = None, query: str | None = None, sort: str | None = None, allow_aggregate_conditions: bool | None = None, cursor: str | None = None) -> Any`

Query Explore Events in Table Format.

`GET /organizations/{organization_id_or_slug}/events/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_events_dropped(organization_id_or_slug: str, dataset: str, end: str | None = None, environment: list[str] | None = None, project: list[int | str] | None = None, start: str | None = None, stats_period: str | None = None, interval: int | str | None = None, outcome: str | None = None, reason: str | None = None) -> Any`

Query Dropped and Accepted Events/Stats by Outcome and Reason.

`GET /organizations/{organization_id_or_slug}/events-dropped/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_events_timeseries(organization_id_or_slug: str, dataset: str, end: str | None = None, environment: list[str] | None = None, project: list[int | str] | None = None, start: str | None = None, stats_period: str | None = None, top_events: int | None = None, comparison_delta: int | None = None, interval: int | str | None = None, sort: str | None = None, group_by: list[str] | None = None, y_axis: list[str] | None = None, transformations_0: list[str] | None = None, query: str | None = None, disable_aggregate_extrapolation: str | None = None, prevent_metric_aggregates: str | None = None, exclude_other: str | None = None) -> Any`

Query Explore Events in Timeseries Format.

`GET /organizations/{organization_id_or_slug}/events-timeseries/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_external_user(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create an External User.

`POST /organizations/{organization_id_or_slug}/external-users/`

- Flags: neither
- A step that uses it is safe: no

### `update_organization_external_user(organization_id_or_slug: str, external_user_id: int, body: dict[str, typing.Any]) -> Any`

Update an External User.

`PUT /organizations/{organization_id_or_slug}/external-users/{external_user_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_external_user(organization_id_or_slug: str, external_user_id: int) -> Any`

Delete an External User.

`DELETE /organizations/{organization_id_or_slug}/external-users/{external_user_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_flag_logs(organization_id_or_slug: str, start: str | None = None, end: str | None = None, stats_period: str | None = None, stats_period_start: str | None = None, stats_period_end: str | None = None, flag: list[str] | None = None, provider: list[str] | None = None, sort: str | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

List an Organization's Flag Logs.

`GET /organizations/{organization_id_or_slug}/flags/logs/`

- Flags: read-only
- A step that uses it is safe: yes

### `retrieve_organization_flag_log(organization_id_or_slug: str, flag_log_id: int) -> Any`

Retrieve an Organization's Flag Log.

`GET /organizations/{organization_id_or_slug}/flags/logs/{flag_log_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_forwarding(organization_id_or_slug: str) -> Any`

Retrieve Data Forwarders for an Organization.

`GET /organizations/{organization_id_or_slug}/forwarding/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_forwarding(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a Data Forwarder for an Organization.

`POST /organizations/{organization_id_or_slug}/forwarding/`

- Flags: neither
- A step that uses it is safe: no

### `update_organization_forwarding(organization_id_or_slug: str, data_forwarder_id: int, body: dict[str, typing.Any]) -> Any`

Update a Data Forwarder for an Organization.

`PUT /organizations/{organization_id_or_slug}/forwarding/{data_forwarder_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_forwarding(organization_id_or_slug: str, data_forwarder_id: int) -> Any`

Delete a Data Forwarder for an Organization.

`DELETE /organizations/{organization_id_or_slug}/forwarding/{data_forwarder_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_issue_views(organization_id_or_slug: str, created_by: str | None = None, sort: list[str] | None = None, query: str | None = None, cursor: str | None = None) -> Any`

List Issue Views.

`GET /organizations/{organization_id_or_slug}/group-search-views/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_issue_view(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create an Issue View.

`POST /organizations/{organization_id_or_slug}/group-search-views/`

- Flags: neither
- A step that uses it is safe: no

### `list_organization_integrations(organization_id_or_slug: str, provider_key: str | None = None, features: list[str] | None = None, include_config: bool | None = None, cursor: str | None = None) -> Any`

List an Organization's Available Integrations.

`GET /organizations/{organization_id_or_slug}/integrations/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_integration(organization_id_or_slug: str, integration_id: str) -> Any`

Retrieve an Integration for an Organization.

`GET /organizations/{organization_id_or_slug}/integrations/{integration_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_organization_integration(organization_id_or_slug: str, integration_id: str) -> Any`

Delete an Integration for an Organization.

`DELETE /organizations/{organization_id_or_slug}/integrations/{integration_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `validate_organization_integration_channel(organization_id_or_slug: str, integration_id: str, channel: str) -> Any`

Validate a Messaging Channel for an Integration.

`GET /organizations/{organization_id_or_slug}/integrations/{integration_id}/channel-validate/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_integration_channels(organization_id_or_slug: str, integration_id: str) -> Any`

List Messaging Channels for an Integration.

`GET /organizations/{organization_id_or_slug}/integrations/{integration_id}/channels/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_integration_repositories(organization_id_or_slug: str, integration_id: str, search: str | None = None, installable_only: bool | None = None, accessible_only: bool | None = None) -> Any`

List Repositories Available to an Integration.

`GET /organizations/{organization_id_or_slug}/integrations/{integration_id}/repos/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_issues(organization_id_or_slug: str, environment: list[str] | None = None, project: list[int | str] | None = None, stats_period: str | None = None, stats_period_start: str | None = None, stats_period_end: str | None = None, start: str | None = None, end: str | None = None, group_stats_period: str | None = None, short_id_lookup: str | None = None, query: str | None = None, sort: str | None = None, limit: int | None = None, expand: list[str] | None = None, collapse: list[str] | None = None, cursor: str | None = None) -> Any`

List an Organization's Issues.

`GET /organizations/{organization_id_or_slug}/issues/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_issues(organization_id_or_slug: str, environment: list[str] | None = None, project: list[int | str] | None = None, id: list[int] | None = None, stats_period: str | None = None, start: str | None = None, end: str | None = None, query: str | None = None, sort: str | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Bulk Mutate an Organization's Issues.

`PUT /organizations/{organization_id_or_slug}/issues/`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `delete_organization_issues(organization_id_or_slug: str, environment: list[str] | None = None, project: list[int | str] | None = None, id: list[int] | None = None, stats_period: str | None = None, start: str | None = None, end: str | None = None, query: str | None = None, sort: str | None = None) -> Any`

Bulk Remove an Organization's Issues.

`DELETE /organizations/{organization_id_or_slug}/issues/`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `list_organization_members(organization_id_or_slug: str, query: str | None = None, cursor: str | None = None) -> Any`

List an Organization's Members.

`GET /organizations/{organization_id_or_slug}/members/`

- Flags: read-only
- A step that uses it is safe: yes

### `add_organization_member(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Add a Member to an Organization.

`POST /organizations/{organization_id_or_slug}/members/`

- Flags: neither
- A step that uses it is safe: no

### `get_organization_member(organization_id_or_slug: str, member_id: str) -> Any`

Retrieve an Organization Member.

`GET /organizations/{organization_id_or_slug}/members/{member_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_member(organization_id_or_slug: str, member_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an Organization Member's Roles.

`PUT /organizations/{organization_id_or_slug}/members/{member_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_member(organization_id_or_slug: str, member_id: str) -> Any`

Delete an Organization Member.

`DELETE /organizations/{organization_id_or_slug}/members/{member_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `add_organization_member_team(organization_id_or_slug: str, member_id: str, team_id_or_slug: str) -> Any`

Add an Organization Member to a Team.

`POST /organizations/{organization_id_or_slug}/members/{member_id}/teams/{team_id_or_slug}/`

- Flags: neither
- A step that uses it is safe: no

### `update_organization_member_team(organization_id_or_slug: str, member_id: str, team_id_or_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an Organization Member's Team Role.

`PUT /organizations/{organization_id_or_slug}/members/{member_id}/teams/{team_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_member_team(organization_id_or_slug: str, member_id: str, team_id_or_slug: str) -> Any`

Delete an Organization Member from a Team.

`DELETE /organizations/{organization_id_or_slug}/members/{member_id}/teams/{team_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_monitors(organization_id_or_slug: str, project: list[int | str] | None = None, environment: list[str] | None = None, owner: str | None = None, cursor: str | None = None) -> Any`

Retrieve Monitors for an Organization.

`GET /organizations/{organization_id_or_slug}/monitors/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_monitor(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a Monitor.

`POST /organizations/{organization_id_or_slug}/monitors/`

- Flags: neither
- A step that uses it is safe: no

### `get_organization_monitor(organization_id_or_slug: str, monitor_id_or_slug: str, environment: list[str] | None = None) -> Any`

Retrieve a Monitor.

`GET /organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_monitor(organization_id_or_slug: str, monitor_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Update a Monitor.

`PUT /organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_monitor(organization_id_or_slug: str, monitor_id_or_slug: str, environment: list[str] | None = None) -> Any`

Delete a Monitor or Monitor Environments.

`DELETE /organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_monitor_checkins(organization_id_or_slug: str, monitor_id_or_slug: str, cursor: str | None = None) -> Any`

Retrieve Check-Ins for a Monitor.

`GET /organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/checkins/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_a_notebook(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a notebook.

`POST /organizations/{organization_id_or_slug}/notebooks/`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_a_notebook(organization_id_or_slug: str, notebook_id: str) -> Any`

Retrieve a notebook.

`GET /organizations/{organization_id_or_slug}/notebooks/{notebook_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_a_notebook_block(organization_id_or_slug: str, notebook_id: str, body: dict[str, typing.Any]) -> Any`

Create a notebook block.

`POST /organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/`

- Flags: neither
- A step that uses it is safe: no

### `update_a_notebook_block(organization_id_or_slug: str, notebook_id: str, block_id: str, body: dict[str, typing.Any]) -> Any`

Update a notebook block.

`PUT /organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/{block_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_a_notebook_block(organization_id_or_slug: str, notebook_id: str, block_id: str, body: dict[str, typing.Any]) -> Any`

Delete a notebook block.

`DELETE /organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/{block_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `reorder_notebook_blocks(organization_id_or_slug: str, notebook_id: str, body: dict[str, typing.Any]) -> Any`

Reorder notebook blocks.

`PUT /organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/order/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_notifications_actions(organization_id_or_slug: str, project: list[int | str] | None = None, project_id_or_slug: list[str] | None = None, trigger_type: str | None = None) -> Any`

List Spike Protection Notifications.

`GET /organizations/{organization_id_or_slug}/notifications/actions/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_notifications_action(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a Spike Protection Notification Action.

`POST /organizations/{organization_id_or_slug}/notifications/actions/`

- Flags: neither
- A step that uses it is safe: no

### `get_organization_notifications_action(organization_id_or_slug: str, action_id: int) -> Any`

Retrieve a Spike Protection Notification Action.

`GET /organizations/{organization_id_or_slug}/notifications/actions/{action_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_notifications_action(organization_id_or_slug: str, action_id: int, body: dict[str, typing.Any]) -> Any`

Update a Spike Protection Notification Action.

`PUT /organizations/{organization_id_or_slug}/notifications/actions/{action_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_notifications_action(organization_id_or_slug: str, action_id: int) -> Any`

Delete a Spike Protection Notification Action.

`DELETE /organizations/{organization_id_or_slug}/notifications/actions/{action_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_auth_tokens(organization_id_or_slug: str) -> Any`

List an Organization's Org Auth Tokens.

`GET /organizations/{organization_id_or_slug}/org-auth-tokens/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_auth_token(organization_id_or_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Create an Org Auth Token.

`POST /organizations/{organization_id_or_slug}/org-auth-tokens/`

- Flags: neither
- A step that uses it is safe: no

### `delete_organization_auth_token(organization_id_or_slug: str, token_id: int) -> Any`

Revoke an Org Auth Token.

`DELETE /organizations/{organization_id_or_slug}/org-auth-tokens/{token_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_organization_preprod_artifact_install_details(organization_id_or_slug: str, artifact_id: str) -> Any`

Retrieve install info for a given artifact.

`GET /organizations/{organization_id_or_slug}/preprodartifacts/{artifact_id}/install-details/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_preprod_artifact_size_analysis(organization_id_or_slug: str, artifact_id: str, base_artifact_id: str | None = None) -> Any`

Retrieve Size Analysis results for a given artifact.

`GET /organizations/{organization_id_or_slug}/preprodartifacts/{artifact_id}/size-analysis/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_preprod_artifact_snapshot(organization_id_or_slug: str, snapshot_id: str, compact_metadata: str | None = None) -> Any`

Retrieve Snapshot details.

`GET /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_organization_preprod_artifact_snapshot(organization_id_or_slug: str, snapshot_id: str) -> Any`

Delete a Snapshot.

`DELETE /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_organization_preprod_snapshot_archive_status(organization_id_or_slug: str, snapshot_id: str) -> Any`

Retrieve a Snapshot Archive's Status.

`GET /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/archive/`

- Flags: read-only
- A step that uses it is safe: yes

### `start_organization_preprod_snapshot_archive(organization_id_or_slug: str, snapshot_id: str) -> Any`

Build a Snapshot Archive.

`POST /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/archive/`

- Flags: neither
- A step that uses it is safe: no

### `get_organization_preprod_artifact_snapshot_image(organization_id_or_slug: str, snapshot_id: str, image_identifier: str) -> Any`

Retrieve Snapshot image detail.

`GET /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/images/{image_identifier}/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_preprod_artifact_snapshot_latest_base(organization_id_or_slug: str, app_id: str, branch: str | None = None, project: int | str | None = None, compact_metadata: str | None = None) -> Any`

Retrieve latest base Snapshot.

`GET /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/latest-base/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_profiling_chunks(organization_id_or_slug: str, project: str, profiler_id: str, stats_period: str | None = None, start: str | None = None, end: str | None = None) -> Any`

Retrieve Profile Chunks for an Organization.

`GET /organizations/{organization_id_or_slug}/profiling/chunks/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_profiling_flamegraph(organization_id_or_slug: str, project: list[int | str] | None = None, environment: list[str] | None = None, stats_period: str | None = None, start: str | None = None, end: str | None = None, fingerprint: int | None = None, data_source: str | None = None, query: str | None = None, expand: list[str] | None = None) -> Any`

Retrieve a Flamegraph for an Organization.

`GET /organizations/{organization_id_or_slug}/profiling/flamegraph/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_project_keys(organization_id_or_slug: str, cursor: str | None = None, team: str | None = None, status: str | None = None) -> Any`

List an Organization's Client Keys.

`GET /organizations/{organization_id_or_slug}/project-keys/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_projects(organization_id_or_slug: str, cursor: str | None = None, per_page: int | None = None, query: str | None = None) -> Any`

List an Organization's Projects.

`GET /organizations/{organization_id_or_slug}/projects/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_project(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a Project for an Organization.

`POST /organizations/{organization_id_or_slug}/projects/`

- Flags: neither
- A step that uses it is safe: no

### `create_organization_project_detector(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a Monitor for a Project.

`POST /organizations/{organization_id_or_slug}/projects/{project_id_or_slug}/detectors/`

- Flags: neither
- A step that uses it is safe: no

### `list_organization_relay_usage(organization_id_or_slug: str) -> Any`

List an Organization's trusted Relays.

`GET /organizations/{organization_id_or_slug}/relay_usage/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_release_threshold_statuses(organization_id_or_slug: str, start: str, end: str, environment: list[str] | None = None, project_slug: list[str] | None = None, release: list[str] | None = None, project: list[int | str] | None = None) -> Any`

Retrieve Statuses of Release Thresholds (Alpha).

`GET /organizations/{organization_id_or_slug}/release-threshold-statuses/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_releases(organization_id_or_slug: str, project: list[int | str] | None = None, environment: list[str] | None = None, query: str | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

List an Organization's Releases.

`GET /organizations/{organization_id_or_slug}/releases/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_release(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a New Release for an Organization.

`POST /organizations/{organization_id_or_slug}/releases/`

- Flags: neither
- A step that uses it is safe: no

### `get_organization_release(organization_id_or_slug: str, version: str, project_id: str | None = None, project: int | str | None = None, health: bool | None = None, adoption_stages: bool | None = None, summary_stats_period: str | None = None, health_stats_period: str | None = None, sort: str | None = None, status: str | None = None, query: str | None = None) -> Any`

Retrieve an Organization's Release.

`GET /organizations/{organization_id_or_slug}/releases/{version}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_release(organization_id_or_slug: str, version: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an Organization's Release.

`PUT /organizations/{organization_id_or_slug}/releases/{version}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_release(organization_id_or_slug: str, version: str) -> Any`

Delete an Organization's Release.

`DELETE /organizations/{organization_id_or_slug}/releases/{version}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_release_commits(organization_id_or_slug: str, version: str, cursor: str | None = None) -> Any`

List an Organization Release's Commits.

`GET /organizations/{organization_id_or_slug}/releases/{version}/commits/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_release_deploys(organization_id_or_slug: str, version: str, cursor: str | None = None) -> Any`

List a Release's Deploys.

`GET /organizations/{organization_id_or_slug}/releases/{version}/deploys/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_release_deploy(organization_id_or_slug: str, version: str, body: dict[str, typing.Any]) -> Any`

Create a Deploy.

`POST /organizations/{organization_id_or_slug}/releases/{version}/deploys/`

- Flags: neither
- A step that uses it is safe: no

### `list_organization_release_files(organization_id_or_slug: str, version: str, query: list[str] | None = None, checksum: list[str] | None = None, cursor: str | None = None) -> Any`

List an Organization's Release Files.

`GET /organizations/{organization_id_or_slug}/releases/{version}/files/`

- Flags: read-only
- A step that uses it is safe: yes

### `upload_organization_release_file(organization_id_or_slug: str, version: str, body: dict[str, typing.Any]) -> Any`

Upload a New Organization Release File.

`POST /organizations/{organization_id_or_slug}/releases/{version}/files/`

- Flags: neither
- A step that uses it is safe: no

### `get_organization_release_file(organization_id_or_slug: str, version: str, file_id: str, download: str | None = None) -> Any`

Retrieve an Organization Release's File.

`GET /organizations/{organization_id_or_slug}/releases/{version}/files/{file_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_release_file(organization_id_or_slug: str, version: str, file_id: str, body: dict[str, typing.Any]) -> Any`

Update an Organization Release File.

`PUT /organizations/{organization_id_or_slug}/releases/{version}/files/{file_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_release_file(organization_id_or_slug: str, version: str, file_id: str) -> Any`

Delete an Organization Release's File.

`DELETE /organizations/{organization_id_or_slug}/releases/{version}/files/{file_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_organization_previous_release_with_commits(organization_id_or_slug: str, version: str, project: list[int | str] | None = None) -> Any`

Retrieve an Organization's Previous Release with Commits.

`GET /organizations/{organization_id_or_slug}/releases/{version}/previous-with-commits/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_replay_count(organization_id_or_slug: str, query: str, data_source: str, environment: list[str] | None = None, start: str | None = None, end: str | None = None, stats_period: str | None = None, project: list[int | str] | None = None, project_id_or_slug: list[str] | None = None, return_ids: bool | None = None) -> Any`

Retrieve a Count of Replays for a Given Issue or Transaction.

`GET /organizations/{organization_id_or_slug}/replay-count/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_replay_selectors(organization_id_or_slug: str, environment: list[str] | None = None, stats_period: str | None = None, start: str | None = None, end: str | None = None, project: list[int | str] | None = None, project_slug: list[str] | None = None, sort: str | None = None, sort_by: str | None = None, order_by: str | None = None, cursor: str | None = None, per_page: int | None = None, query: str | None = None) -> Any`

List an Organization's Selectors.

`GET /organizations/{organization_id_or_slug}/replay-selectors/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_replays(organization_id_or_slug: str, stats_period: str | None = None, start: str | None = None, end: str | None = None, field: list[str] | None = None, project: list[int | str] | None = None, project_slug: list[str] | None = None, environment: list[str] | None = None, sort: str | None = None, sort_by: str | None = None, order_by: str | None = None, query: str | None = None, query_referrer: str | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

List an Organization's Replays.

`GET /organizations/{organization_id_or_slug}/replays/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_replay(organization_id_or_slug: str, replay_id: str, stats_period: str | None = None, start: str | None = None, end: str | None = None, field: list[str] | None = None, project: list[int | str] | None = None, project_slug: list[str] | None = None, environment: list[str] | None = None, sort: str | None = None, sort_by: str | None = None, order_by: str | None = None, query: str | None = None, query_referrer: str | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

Retrieve a Replay Instance.

`GET /organizations/{organization_id_or_slug}/replays/{replay_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_repos(organization_id_or_slug: str, query: str | None = None, status: str | None = None, integration_id: str | None = None, expand: list[str] | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List an Organization's Repositories.

`GET /organizations/{organization_id_or_slug}/repos/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_repo_commits(organization_id_or_slug: str, repo_id: str, cursor: str | None = None) -> Any`

List a Repository's Commits.

`GET /organizations/{organization_id_or_slug}/repos/{repo_id}/commits/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_repository_settings(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Update Settings for Organization Repositories.

`PUT /organizations/{organization_id_or_slug}/repos/settings/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_scim_v2_groups(organization_id_or_slug: str, start_index: int | None = None, count: int | None = None, filter: str | None = None, excluded_attributes: list[str] | None = None) -> Any`

List an Organization's Paginated Teams.

`GET /organizations/{organization_id_or_slug}/scim/v2/Groups`

- Flags: read-only
- A step that uses it is safe: yes

### `provision_organization_scim_v2_group(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Provision a New Team.

`POST /organizations/{organization_id_or_slug}/scim/v2/Groups`

- Flags: neither
- A step that uses it is safe: no

### `get_organization_scim_v2_group(organization_id_or_slug: str, team_id_or_slug: str) -> Any`

Query an Individual Team.

`GET /organizations/{organization_id_or_slug}/scim/v2/Groups/{team_id_or_slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_scim_v2_group(organization_id_or_slug: str, team_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Update a Team's Attributes.

`PATCH /organizations/{organization_id_or_slug}/scim/v2/Groups/{team_id_or_slug}`

- Flags: neither
- A step that uses it is safe: no

### `delete_organization_scim_v2_group(organization_id_or_slug: str, team_id_or_slug: str) -> Any`

Delete an Individual Team.

`DELETE /organizations/{organization_id_or_slug}/scim/v2/Groups/{team_id_or_slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_scim_v2_resource_types(organization_id_or_slug: str) -> Any`

List the SCIM Resource Types.

`GET /organizations/{organization_id_or_slug}/scim/v2/ResourceTypes`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_scim_v2_resource_type(organization_id_or_slug: str, resource_type_name: str) -> Any`

Query an Individual SCIM Resource Type.

`GET /organizations/{organization_id_or_slug}/scim/v2/ResourceTypes/{resource_type_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_scim_v2_schema(organization_id_or_slug: str, schema_uri: str) -> Any`

Query an Individual SCIM Schema.

`GET /organizations/{organization_id_or_slug}/scim/v2/Schemas/{schema_uri}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_scim_v2_service_provider_config(organization_id_or_slug: str) -> Any`

Retrieve the SCIM Service Provider Configuration.

`GET /organizations/{organization_id_or_slug}/scim/v2/ServiceProviderConfig`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_scim_v2_users(organization_id_or_slug: str, start_index: int | None = None, count: int | None = None, filter: str | None = None, excluded_attributes: list[str] | None = None) -> Any`

List an Organization's SCIM Members.

`GET /organizations/{organization_id_or_slug}/scim/v2/Users`

- Flags: read-only
- A step that uses it is safe: yes

### `provision_organization_scim_v2_user(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Provision a New Organization Member.

`POST /organizations/{organization_id_or_slug}/scim/v2/Users`

- Flags: neither
- A step that uses it is safe: no

### `get_organization_scim_v2_user(organization_id_or_slug: str, member_id: str) -> Any`

Query an Individual Organization Member.

`GET /organizations/{organization_id_or_slug}/scim/v2/Users/{member_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_scim_v2_user(organization_id_or_slug: str, member_id: str, body: dict[str, typing.Any]) -> Any`

Update an Organization Member's Attributes.

`PATCH /organizations/{organization_id_or_slug}/scim/v2/Users/{member_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_organization_scim_v2_user(organization_id_or_slug: str, member_id: str) -> Any`

Delete an Organization Member via SCIM.

`DELETE /organizations/{organization_id_or_slug}/scim/v2/Users/{member_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_sentry_app_components(organization_id_or_slug: str, cursor: str | None = None, filter: str | None = None) -> Any`

List an Organization's Installed Sentry App Components.

`GET /organizations/{organization_id_or_slug}/sentry-app-components/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_sentry_apps(organization_id_or_slug: str) -> Any`

Retrieve the custom integrations created by an organization.

`GET /organizations/{organization_id_or_slug}/sentry-apps/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_sessions(organization_id_or_slug: str, field: list[str], start: str | None = None, end: str | None = None, environment: list[str] | None = None, stats_period: str | None = None, project: list[int | str] | None = None, per_page: int | None = None, interval: str | None = None, group_by: list[str] | None = None, order_by: str | None = None, include_totals: int | None = None, include_series: int | None = None, query: str | None = None) -> Any`

Retrieve Release Health Session Statistics.

`GET /organizations/{organization_id_or_slug}/sessions/`

- Flags: read-only
- A step that uses it is safe: yes

### `resolve_organization_short_id(organization_id_or_slug: str, issue_id: str, collapse: list[str] | None = None) -> Any`

Resolve a Short ID.

`GET /organizations/{organization_id_or_slug}/shortids/{issue_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `star_organization_service_span(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Star a Service Span.

`POST /organizations/{organization_id_or_slug}/starred-service-spans/`

- Flags: neither
- A step that uses it is safe: no

### `unstar_organization_service_span(organization_id_or_slug: str, service_span: str, project_id: int) -> Any`

Unstar a Service Span.

`DELETE /organizations/{organization_id_or_slug}/starred-service-spans/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_organization_stats_summary(organization_id_or_slug: str, field: str, stats_period: str | None = None, interval: str | None = None, start: str | None = None, end: str | None = None, project: list[typing.Any] | None = None, category: str | None = None, outcome: str | None = None, reason: str | None = None, download: bool | None = None) -> Any`

Retrieve an Organization's Events Count by Project.

`GET /organizations/{organization_id_or_slug}/stats-summary/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_stats_v2(organization_id_or_slug: str, group_by: list[str], field: str, stats_period: str | None = None, interval: str | None = None, start: str | None = None, end: str | None = None, project: list[typing.Any] | None = None, category: str | None = None, outcome: str | None = None, reason: str | None = None) -> Any`

Retrieve Event Counts for an Organization (v2).

`GET /organizations/{organization_id_or_slug}/stats_v2/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_tags(organization_id_or_slug: str, project: list[int | str] | None = None, environment: list[str] | None = None, stats_period: str | None = None, start: str | None = None, end: str | None = None, dataset: str | None = None, use_cache: str | None = None, use_flags_backend: str | None = None) -> Any`

List an Organization's Tags.

`GET /organizations/{organization_id_or_slug}/tags/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_teams(organization_id_or_slug: str, detailed: str | None = None, cursor: str | None = None, per_page: int | None = None, query: str | None = None) -> Any`

List an Organization's Teams.

`GET /organizations/{organization_id_or_slug}/teams/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_team(organization_id_or_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a New Team.

`POST /organizations/{organization_id_or_slug}/teams/`

- Flags: neither
- A step that uses it is safe: no

### `list_organization_trace_item_attributes(organization_id_or_slug: str, stats_period: str | None = None, start: str | None = None, end: str | None = None, environment: list[str] | None = None, project: list[int | str] | None = None, dataset: str | None = None, item_type: str | None = None, attribute_type: list[str] | None = None, substring_match: str | None = None, query: str | None = None, expand: list[str] | None = None, cursor: str | None = None) -> Any`

List Trace Item Attributes.

`GET /organizations/{organization_id_or_slug}/trace-items/attributes/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_trace_metrics(organization_id_or_slug: str, project: list[int | str] | None = None, environment: list[str] | None = None, stats_period: str | None = None, start: str | None = None, end: str | None = None, query: str | None = None, sort: str | None = None, expand: list[str] | None = None, context_only: bool | None = None) -> Any`

List an Organization's Trace Metrics.

`GET /organizations/{organization_id_or_slug}/trace-items/metrics/`

- Flags: read-only
- A step that uses it is safe: yes

### `retrieve_trace_item_statistics(organization_id_or_slug: str, stats_type: list[str], project: list[int | str] | None = None, environment: list[str] | None = None, stats_period: str | None = None, start: str | None = None, end: str | None = None, query: str | None = None, substring_match: str | None = None, trace_items_limit: int | None = None, item_type: str | None = None, cursor: str | None = None) -> Any`

Retrieve trace item statistics.

`GET /organizations/{organization_id_or_slug}/trace-items/stats/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_trace_logs(organization_id_or_slug: str, stats_period: str | None = None, start: str | None = None, end: str | None = None, trace_id: list[str] | None = None, replay_id: str | None = None, query: str | None = None, sort: list[str] | None = None, timestamp: str | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

List Logs for Traces or a Replay.

`GET /organizations/{organization_id_or_slug}/trace-logs/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_trace_meta(organization_id_or_slug: str, trace_id: str, stats_period: str | None = None, start: str | None = None, end: str | None = None, timestamp: str | None = None, include_uptime: str | None = None) -> Any`

Retrieve Trace Metadata.

`GET /organizations/{organization_id_or_slug}/trace-meta/{trace_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_trace(organization_id_or_slug: str, trace_id: str, stats_period: str | None = None, start: str | None = None, end: str | None = None, referrer: str | None = None, timestamp: str | None = None, error_id: str | None = None, additional_attributes: list[str] | None = None, include_uptime: str | None = None) -> Any`

Retrieve a Trace.

`GET /organizations/{organization_id_or_slug}/trace/{trace_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_user_teams(organization_id_or_slug: str) -> Any`

List a User's Teams for an Organization.

`GET /organizations/{organization_id_or_slug}/user-teams/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_workflows(organization_id_or_slug: str, sort_by: str | None = None, query: str | None = None, id: list[int] | None = None, detector: list[int] | None = None, type: list[str] | None = None, project: list[int | str] | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

Fetch Alerts.

`GET /organizations/{organization_id_or_slug}/workflows/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_organization_workflow(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create an Alert for an Organization.

`POST /organizations/{organization_id_or_slug}/workflows/`

- Flags: neither
- A step that uses it is safe: no

### `update_organization_workflows(organization_id_or_slug: str, body: dict[str, typing.Any], query: str | None = None, id: list[int] | None = None, project: list[int | str] | None = None) -> Any`

Mutate an Organization's Alerts.

`PUT /organizations/{organization_id_or_slug}/workflows/`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `delete_organization_workflows(organization_id_or_slug: str, query: str | None = None, id: list[int] | None = None, project: list[int | str] | None = None) -> Any`

Bulk Delete Alerts.

`DELETE /organizations/{organization_id_or_slug}/workflows/`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `get_organization_workflow(organization_id_or_slug: str, workflow_id: int) -> Any`

Fetch an Alert.

`GET /organizations/{organization_id_or_slug}/workflows/{workflow_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_workflow(organization_id_or_slug: str, workflow_id: int, body: dict[str, typing.Any]) -> Any`

Update an Alert by ID.

`PUT /organizations/{organization_id_or_slug}/workflows/{workflow_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_workflow(organization_id_or_slug: str, workflow_id: int) -> Any`

Delete an Alert.

`DELETE /organizations/{organization_id_or_slug}/workflows/{workflow_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

Retrieve a Project.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Update a Project.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_project(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

Delete a Project.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_stack_code_mapping_prefixes(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

List Stack Trace Directory Prefixes for Code Mapping Autocomplete.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/code-mapping-prefixes/stack/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_code_owners(organization_id_or_slug: str, project_id_or_slug: str, expand: list[str] | None = None) -> Any`

List a Project's CODEOWNERS Configurations.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_project_code_owners(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a CODEOWNERS Configuration for a Project.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_project_code_owners(organization_id_or_slug: str, project_id_or_slug: str, codeowners_id: str) -> Any`

Retrieve a Project's CODEOWNERS Configuration.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/{codeowners_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project_code_owners(organization_id_or_slug: str, project_id_or_slug: str, codeowners_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a Project's CODEOWNERS Configuration.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/{codeowners_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_project_code_owners(organization_id_or_slug: str, project_id_or_slug: str, codeowners_id: str) -> Any`

Delete a Project's CODEOWNERS Configuration.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/{codeowners_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_a_project_s_custom_inbound_filters(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

List a project s custom inbound filters.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_a_custom_inbound_filter(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a custom inbound filter.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_a_custom_inbound_filter(organization_id_or_slug: str, project_id_or_slug: str, filter_id: str) -> Any`

Retrieve a custom inbound filter.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/{filter_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_a_custom_inbound_filter(organization_id_or_slug: str, project_id_or_slug: str, filter_id: str, body: dict[str, typing.Any]) -> Any`

Update a custom inbound filter.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/{filter_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_a_custom_inbound_filter(organization_id_or_slug: str, project_id_or_slug: str, filter_id: str) -> Any`

Delete a custom inbound filter.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/{filter_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_project_environments(organization_id_or_slug: str, project_id_or_slug: str, visibility: str | None = None) -> Any`

List a Project's Environments.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/environments/`

- Flags: read-only
- A step that uses it is safe: yes

### `bulk_update_project_environments(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Bulk update project environments.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/environments/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_environment(organization_id_or_slug: str, project_id_or_slug: str, environment: str) -> Any`

Retrieve a Project Environment.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/environments/{environment}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project_environment(organization_id_or_slug: str, project_id_or_slug: str, environment: str, body: dict[str, typing.Any]) -> Any`

Update a Project Environment.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/environments/{environment}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_project_events(organization_id_or_slug: str, project_id_or_slug: str, stats_period: str | None = None, stats_period_start: str | None = None, stats_period_end: str | None = None, start: str | None = None, end: str | None = None, cursor: str | None = None, full: bool | None = None, sample: bool | None = None) -> Any`

List a Project's Error Events.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/events/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_event(organization_id_or_slug: str, project_id_or_slug: str, event_id: str, environment: list[str] | None = None, start: str | None = None, end: str | None = None, stats_period: str | None = None, stats_period_start: str | None = None, stats_period_end: str | None = None, collapse: list[str] | None = None) -> Any`

Retrieve an Event for a Project.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_event_attachments(organization_id_or_slug: str, project_id_or_slug: str, event_id: str, query: str | None = None, cursor: str | None = None) -> Any`

List an Event's Attachments.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/attachments/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_event_attachment(organization_id_or_slug: str, project_id_or_slug: str, event_id: str, attachment_id: str, download: str | None = None) -> Any`

Retrieve an Event Attachment.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/attachments/{attachment_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_event_source_map_debug(organization_id_or_slug: str, project_id_or_slug: str, event_id: str) -> Any`

Get Debug Information Related to Source Maps for a Given Event.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/source-map-debug/`

- Flags: read-only
- A step that uses it is safe: yes

### `assemble_project_debug_files(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Assemble Debug Information Files.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/files/difs/assemble/`

- Flags: neither
- A step that uses it is safe: no

### `list_project_debug_files(organization_id_or_slug: str, project_id_or_slug: str, query: str | None = None, debug_id: str | None = None, code_id: str | None = None, file_formats: list[str] | None = None, cursor: str | None = None) -> Any`

List a Project's Debug Information Files.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/files/dsyms/`

- Flags: read-only
- A step that uses it is safe: yes

### `assemble_project_preprod_artifact(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Assemble a Mobile Build.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/files/preprodartifacts/assemble/`

- Flags: neither
- A step that uses it is safe: no

### `list_project_filters(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

List a Project's Data Filters.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/filters/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project_filter(organization_id_or_slug: str, project_id_or_slug: str, filter_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an Inbound Data Filter.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/filters/{filter_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_project_keys(organization_id_or_slug: str, project_id_or_slug: str, cursor: str | None = None, status: str | None = None) -> Any`

List a Project's Client Keys.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/keys/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_project_key(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a New Client Key.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/keys/`

- Flags: neither
- A step that uses it is safe: no

### `get_project_key(organization_id_or_slug: str, project_id_or_slug: str, key_id: str) -> Any`

Retrieve a Client Key.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/keys/{key_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project_key(organization_id_or_slug: str, project_id_or_slug: str, key_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a Client Key.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/keys/{key_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_project_key(organization_id_or_slug: str, project_id_or_slug: str, key_id: str) -> Any`

Delete a Client Key.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/keys/{key_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_project_members(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

List a Project's Organization Members.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/members/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_monitor(organization_id_or_slug: str, project_id_or_slug: str, monitor_id_or_slug: str) -> Any`

Retrieve a Monitor for a Project.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project_monitor(organization_id_or_slug: str, project_id_or_slug: str, monitor_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Update a Monitor for a Project.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_project_monitor(organization_id_or_slug: str, project_id_or_slug: str, monitor_id_or_slug: str, environment: list[str] | None = None) -> Any`

Delete a Monitor or Monitor Environments for a Project.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_project_monitor_checkins(organization_id_or_slug: str, project_id_or_slug: str, monitor_id_or_slug: str) -> Any`

Retrieve Check-Ins for a Monitor by Project.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/checkins/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_ownership(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

Retrieve Ownership Configuration for a Project.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/ownership/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project_ownership(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Update Ownership Configuration for a Project.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/ownership/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_preprod_size_analysis_status_check_rules(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

Retrieve Size Analysis status check rules for a project.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/size-analysis/status-check-rules/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_project_preprod_size_analysis_skipped_status_check(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a skipped Size Analysis status check.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/size-analysis/status-checks/skip/`

- Flags: neither
- A step that uses it is safe: no

### `get_project_preprod_snapshot_status_check_rules(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

Retrieve Snapshot status check rules for a project.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/snapshots/status-check-rules/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_project_preprod_snapshot_skipped_status_check(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a skipped Snapshot status check.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/snapshots/status-checks/skip/`

- Flags: neither
- A step that uses it is safe: no

### `get_project_installable_build_latest(organization_id_or_slug: str, project_id_or_slug: str, app_id: str, platform: str, build_version: str | None = None, build_number: int | str | None = None, main_binary_identifier: str | None = None, build_configuration: str | None = None, codesigning_type: str | None = None, install_groups: list[str] | None = None) -> Any`

Get the latest installable build for a project.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/preprodartifacts/build-distribution/latest/`

- Flags: read-only
- A step that uses it is safe: yes

### `upload_project_preprod_artifact_snapshot(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Upload a Snapshot.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/preprodartifacts/snapshots/`

- Flags: neither
- A step that uses it is safe: no

### `get_project_profiling_profile(organization_id_or_slug: str, project_id_or_slug: str, profile_id: str) -> Any`

Retrieve a Profile.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/profiling/profiles/{profile_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_releases(organization_id_or_slug: str, project_id_or_slug: str, environment: list[str] | None = None, query: str | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

List a Project's Releases.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_release_commits(organization_id_or_slug: str, project_id_or_slug: str, version: str, cursor: str | None = None) -> Any`

List a Project Release's Commits.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/commits/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_release_files(organization_id_or_slug: str, project_id_or_slug: str, version: str, query: list[str] | None = None, checksum: list[str] | None = None, cursor: str | None = None) -> Any`

List a Project's Release Files.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/`

- Flags: read-only
- A step that uses it is safe: yes

### `upload_project_release_file(organization_id_or_slug: str, project_id_or_slug: str, version: str, body: dict[str, typing.Any]) -> Any`

Upload a New Project Release File.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/`

- Flags: neither
- A step that uses it is safe: no

### `get_project_release_file(organization_id_or_slug: str, project_id_or_slug: str, version: str, file_id: str, download: str | None = None) -> Any`

Retrieve a Project Release's File.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/{file_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_project_release_file(organization_id_or_slug: str, project_id_or_slug: str, version: str, file_id: str, body: dict[str, typing.Any]) -> Any`

Update a Project Release File.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/{file_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_project_release_file(organization_id_or_slug: str, project_id_or_slug: str, version: str, file_id: str) -> Any`

Delete a Project Release's File.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/{file_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_release_setup_completion(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

Retrieve a Project's Release Setup Progress.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/completion/`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_project_replay(organization_id_or_slug: str, project_id_or_slug: str, replay_id: str) -> Any`

Delete a Replay Instance.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_project_replay_clicks(organization_id_or_slug: str, project_id_or_slug: str, replay_id: str, cursor: str | None = None, environment: list[str] | None = None, per_page: int | None = None, query: str | None = None) -> Any`

List Clicked Nodes.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/clicks/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_replay_recording_segments(organization_id_or_slug: str, project_id_or_slug: str, replay_id: str, cursor: str | None = None, per_page: int | None = None) -> Any`

List Recording Segments.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/recording-segments/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_project_replay_recording_segment(organization_id_or_slug: str, project_id_or_slug: str, replay_id: str, segment_id: int) -> Any`

Retrieve a Recording Segment.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/recording-segments/{segment_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_replay_viewed_by(organization_id_or_slug: str, project_id_or_slug: str, replay_id: str) -> Any`

List Users Who Have Viewed a Replay.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/viewed-by/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_replay_deletion_jobs(organization_id_or_slug: str, project_id_or_slug: str) -> Any`

List Replay Batch-Deletion Jobs.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/jobs/delete/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_project_replay_deletion_job(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create Replay Batch Deletion Job.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/jobs/delete/`

- Flags: neither
- A step that uses it is safe: no

### `get_project_replay_deletion_job(organization_id_or_slug: str, project_id_or_slug: str, job_id: int) -> Any`

Retrieve a Replay Batch-Deletion Job.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/jobs/delete/{job_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_repositories(organization_id_or_slug: str, project_id_or_slug: str, include_mapping_count: str | None = None) -> Any`

List Repositories Linked to a Project.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/repo/`

- Flags: read-only
- A step that uses it is safe: yes

### `link_project_repository(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Link a Repository to a Project.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/repo/`

- Flags: neither
- A step that uses it is safe: no

### `list_project_seer_repositories(organization_id_or_slug: str, project_id_or_slug: str, query: str | None = None, sort_by: str | None = None, cursor: str | None = None, per_page: int | None = None) -> Any`

List Repositories Configured for Seer.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/seer/repos/`

- Flags: read-only
- A step that uses it is safe: yes

### `add_project_seer_repositories(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Add Repositories to Seer for a Project.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/seer/repos/`

- Flags: neither
- A step that uses it is safe: no

### `replace_project_seer_repositories(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Replace Repositories Configured for Seer.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/seer/repos/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_project_stacktrace_link(organization_id_or_slug: str, project_id_or_slug: str, file: str, platform: str | None = None, abs_path: str | None = None, commit_id: str | None = None, sdk_name: str | None = None, module: str | None = None, package: str | None = None, line_no: str | None = None, group_id: str | None = None) -> Any`

Get a Source Code Link for a Stack Trace Frame.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/stacktrace-link/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_stats(organization_id_or_slug: str, project_id_or_slug: str, stat: str | None = None, since: float | None = None, until: float | None = None, resolution: str | None = None) -> Any`

Retrieve Event Counts for a Project.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/stats/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_project_symbol_sources(organization_id_or_slug: str, project_id_or_slug: str, id: str | None = None) -> Any`

Retrieve a Project's Symbol Sources.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/`

- Flags: read-only
- A step that uses it is safe: yes

### `add_project_symbol_source(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Add a Symbol Source to a Project.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/`

- Flags: neither
- A step that uses it is safe: no

### `update_project_symbol_source(organization_id_or_slug: str, project_id_or_slug: str, id: str, body: dict[str, typing.Any]) -> Any`

Update a Project's Symbol Source.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_project_symbol_source(organization_id_or_slug: str, project_id_or_slug: str, id: str) -> Any`

Delete a Symbol Source from a Project.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_project_teams(organization_id_or_slug: str, project_id_or_slug: str, cursor: str | None = None) -> Any`

List a Project's Teams.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/teams/`

- Flags: read-only
- A step that uses it is safe: yes

### `add_project_team(organization_id_or_slug: str, project_id_or_slug: str, team_id_or_slug: str) -> Any`

Add a Team to a Project.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/teams/{team_id_or_slug}/`

- Flags: neither
- A step that uses it is safe: no

### `delete_project_team(organization_id_or_slug: str, project_id_or_slug: str, team_id_or_slug: str) -> Any`

Delete a Team from a Project.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/teams/{team_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `retrieve_project_trace_item(organization_id_or_slug: str, project_id_or_slug: str, item_id: str, trace_id: str, item_type: str, routing_hint: str | None = None, timestamp: str | None = None, stats_period: str | None = None, start: str | None = None, end: str | None = None) -> Any`

Retrieve a Trace Item.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/trace-items/{item_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_a_project_s_user_feedback(organization_id_or_slug: str, project_id_or_slug: str, cursor: str | None = None) -> Any`

List a project s user feedback.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/user-feedback/`

- Flags: read-only
- A step that uses it is safe: yes

### `submit_user_feedback(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Submit user feedback. Deprecated.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/user-feedback/`

- Flags: neither
- A step that uses it is safe: no

### `list_project_users(organization_id_or_slug: str, project_id_or_slug: str, query: str | None = None, cursor: str | None = None) -> Any`

List a Project's Users.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/users/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_seer_models() -> Any`

List Seer AI Models.

`GET /seer/models/`

- Flags: read-only
- A step that uses it is safe: yes

### `execute_sentry_app_installation_external_issue_action(uuid: str, body: dict[str, typing.Any], expected_external_issue_url: str | None = None) -> Any`

Create or Link an External Issue Through a Sentry App.

`POST /sentry-app-installations/{uuid}/external-issue-actions/`

- Flags: neither
- A step that uses it is safe: no

### `get_sentry_app_installation_external_request_options(uuid: str, uri: str, project_id: int | None = None, query: str | None = None, dependent_data: str | None = None) -> Any`

Retrieve a Sentry App's Select Field Options.

`GET /sentry-app-installations/{uuid}/external-requests/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_sentry_app(sentry_app_id_or_slug: str) -> Any`

Retrieve a custom integration by ID or slug.

`GET /sentry-apps/{sentry_app_id_or_slug}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_sentry_app(sentry_app_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Update an existing custom integration.

`PUT /sentry-apps/{sentry_app_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_sentry_app(sentry_app_id_or_slug: str) -> Any`

Delete a custom integration.

`DELETE /sentry-apps/{sentry_app_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_team(organization_id_or_slug: str, team_id_or_slug: str, expand: str | None = None, collapse: str | None = None) -> Any`

Retrieve a Team.

`GET /teams/{organization_id_or_slug}/{team_id_or_slug}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_team(organization_id_or_slug: str, team_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Update a Team.

`PUT /teams/{organization_id_or_slug}/{team_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_team(organization_id_or_slug: str, team_id_or_slug: str) -> Any`

Delete a Team.

`DELETE /teams/{organization_id_or_slug}/{team_id_or_slug}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `create_team_external_team(organization_id_or_slug: str, team_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create an External Team.

`POST /teams/{organization_id_or_slug}/{team_id_or_slug}/external-teams/`

- Flags: neither
- A step that uses it is safe: no

### `update_team_external_team(organization_id_or_slug: str, team_id_or_slug: str, external_team_id: int, body: dict[str, typing.Any]) -> Any`

Update an External Team.

`PUT /teams/{organization_id_or_slug}/{team_id_or_slug}/external-teams/{external_team_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_team_external_team(organization_id_or_slug: str, team_id_or_slug: str, external_team_id: int) -> Any`

Delete an External Team.

`DELETE /teams/{organization_id_or_slug}/{team_id_or_slug}/external-teams/{external_team_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_team_members(organization_id_or_slug: str, team_id_or_slug: str, cursor: str | None = None) -> Any`

List a Team's Members.

`GET /teams/{organization_id_or_slug}/{team_id_or_slug}/members/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_team_projects(organization_id_or_slug: str, team_id_or_slug: str, cursor: str | None = None) -> Any`

List a Team's Projects.

`GET /teams/{organization_id_or_slug}/{team_id_or_slug}/projects/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_team_project(organization_id_or_slug: str, team_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Create a New Project.

`POST /teams/{organization_id_or_slug}/{team_id_or_slug}/projects/`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_user_details(user_id: str) -> Any`

Retrieve a User's Details.

`GET /users/{user_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_a_tag_s_values(organization_id_or_slug: str, project_id_or_slug: str, key: str, cursor: str | None = None) -> Any`

List a tag s values.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/tags/{key}/values/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_a_project_s_service_hooks(organization_id_or_slug: str, project_id_or_slug: str, cursor: str | None = None) -> Any`

List a project s service hooks.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/`

- Flags: read-only
- A step that uses it is safe: yes

### `register_a_new_service_hook(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Register a new service hook.

`POST /projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/`

- Flags: neither
- A step that uses it is safe: no

### `retrieve_a_service_hook(organization_id_or_slug: str, project_id_or_slug: str, hook_id: str) -> Any`

Retrieve a service hook.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/{hook_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_a_service_hook(organization_id_or_slug: str, project_id_or_slug: str, hook_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a service hook.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/{hook_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `remove_a_service_hook(organization_id_or_slug: str, project_id_or_slug: str, hook_id: str) -> Any`

Remove a service hook.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/{hook_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_a_project_s_issues(organization_id_or_slug: str, project_id_or_slug: str, stats_period: str | None = None, short_id_lookup: str | None = None, query: str | None = None, hashes: str | None = None, sort: str | None = None, limit: int | None = None, cursor: str | None = None) -> Any`

List a project s issues. Deprecated.

`GET /projects/{organization_id_or_slug}/{project_id_or_slug}/issues/`

- Flags: read-only
- A step that uses it is safe: yes

### `bulk_mutate_a_list_of_issues(organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, typing.Any], id: int | None = None, query: str | None = None) -> Any`

Bulk mutate a list of issues.

`PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/issues/`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `bulk_remove_a_list_of_issues(organization_id_or_slug: str, project_id_or_slug: str, id: int | None = None, query: str | None = None) -> Any`

Bulk remove a list of issues.

`DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/issues/`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `retrieve_files_changed_in_a_release_s_commits(organization_id_or_slug: str, version: str) -> Any`

Retrieve files changed in a release s commits.

`GET /organizations/{organization_id_or_slug}/releases/{version}/commitfiles/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_an_organization_s_integration_platform_installations(organization_id_or_slug: str, cursor: str | None = None) -> Any`

List an organization s integration platform installations.

`GET /organizations/{organization_id_or_slug}/sentry-app-installations/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_or_update_an_external_issue(uuid: str, body: dict[str, typing.Any]) -> Any`

Create or update an external issue.

`POST /sentry-app-installations/{uuid}/external-issues/`

- Flags: neither
- A step that uses it is safe: no

### `delete_an_external_issue(uuid: str, external_issue_id: str) -> Any`

Delete an external issue.

`DELETE /sentry-app-installations/{uuid}/external-issues/{external_issue_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `enable_spike_protection(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Enable spike protection.

`POST /organizations/{organization_id_or_slug}/spike-protections/`

- Flags: neither
- A step that uses it is safe: no

### `disable_spike_protection(organization_id_or_slug: str, body: dict[str, typing.Any]) -> Any`

Disable spike protection.

`DELETE /organizations/{organization_id_or_slug}/spike-protections/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_organization_issue(organization_id_or_slug: str, issue_id: str, environment: list[str] | None = None, expand: list[str] | None = None, collapse: list[str] | None = None) -> Any`

Retrieve an Issue.

`GET /organizations/{organization_id_or_slug}/issues/{issue_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `update_organization_issue(organization_id_or_slug: str, issue_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update an Issue.

`PUT /organizations/{organization_id_or_slug}/issues/{issue_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_organization_issue(organization_id_or_slug: str, issue_id: str) -> Any`

Remove an Issue.

`DELETE /organizations/{organization_id_or_slug}/issues/{issue_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_organization_issue_autofix_state(organization_id_or_slug: str, issue_id: str, llm_format: str | None = None) -> Any`

Retrieve Seer Issue Fix State.

`GET /organizations/{organization_id_or_slug}/issues/{issue_id}/autofix/`

- Flags: read-only
- A step that uses it is safe: yes

### `start_organization_issue_autofix(organization_id_or_slug: str, issue_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Start Seer Issue Fix.

`POST /organizations/{organization_id_or_slug}/issues/{issue_id}/autofix/`

- Flags: neither
- A step that uses it is safe: no

### `list_organization_issue_events(organization_id_or_slug: str, issue_id: str, start: str | None = None, end: str | None = None, stats_period: str | None = None, stats_period_start: str | None = None, stats_period_end: str | None = None, environment: list[str] | None = None, full: bool | None = None, sample: bool | None = None, query: str | None = None, per_page: int | None = None, cursor: str | None = None) -> Any`

List an Issue's Events.

`GET /organizations/{organization_id_or_slug}/issues/{issue_id}/events/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_issue_event(organization_id_or_slug: str, issue_id: str, event_id: str, environment: list[str] | None = None, start: str | None = None, end: str | None = None, stats_period: str | None = None, stats_period_start: str | None = None, stats_period_end: str | None = None, collapse: list[str] | None = None, llm_format: str | None = None) -> Any`

Retrieve an Issue Event.

`GET /organizations/{organization_id_or_slug}/issues/{issue_id}/events/{event_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_issue_external_issues(organization_id_or_slug: str, issue_id: str, cursor: str | None = None) -> Any`

Retrieve custom integration issue links for the given Sentry issue.

`GET /organizations/{organization_id_or_slug}/issues/{issue_id}/external-issues/`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_organization_issue_external_issue(organization_id_or_slug: str, issue_id: str, external_issue_id: str) -> Any`

Unlink a Custom Integration's External Issue.

`DELETE /organizations/{organization_id_or_slug}/issues/{issue_id}/external-issues/{external_issue_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `list_organization_issue_hashes(organization_id_or_slug: str, issue_id: str, full: bool | None = None, cursor: str | None = None) -> Any`

List an Issue's Hashes.

`GET /organizations/{organization_id_or_slug}/issues/{issue_id}/hashes/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_issue_integrations(organization_id_or_slug: str, issue_id: str, cursor: str | None = None, per_page: int | None = None) -> Any`

List an Issue's Tracker Integrations and Links.

`GET /organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/`

- Flags: read-only
- A step that uses it is safe: yes

### `retrieve_an_integration_s_issue_config_for_an_issue(organization_id_or_slug: str, issue_id: str, integration_id: str, action: str) -> Any`

Retrieve an integration s issue config for an issue.

`GET /organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/`

- Flags: read-only
- A step that uses it is safe: yes

### `create_an_external_issue_and_link_it_to_an_issue(organization_id_or_slug: str, issue_id: str, integration_id: str, body: dict[str, typing.Any]) -> Any`

Create an external issue and link it to an issue.

`POST /organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/`

- Flags: neither
- A step that uses it is safe: no

### `link_an_existing_external_issue_to_an_issue(organization_id_or_slug: str, issue_id: str, integration_id: str, body: dict[str, typing.Any]) -> Any`

Link an existing external issue to an issue.

`PUT /organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `unlink_an_external_issue_from_an_issue(organization_id_or_slug: str, issue_id: str, integration_id: str, external_issue: int) -> Any`

Unlink an external issue from an issue.

`DELETE /organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_organization_issue_tag(organization_id_or_slug: str, issue_id: str, key: str, environment: list[str] | None = None) -> Any`

Retrieve Tag Details.

`GET /organizations/{organization_id_or_slug}/issues/{issue_id}/tags/{key}/`

- Flags: read-only
- A step that uses it is safe: yes

### `list_organization_issue_tag_values(organization_id_or_slug: str, issue_id: str, key: str, sort: str | None = None, environment: list[str] | None = None) -> Any`

List a Tag's Values for an Issue.

`GET /organizations/{organization_id_or_slug}/issues/{issue_id}/tags/{key}/values/`

- Flags: read-only
- A step that uses it is safe: yes

### `get_organization_shared_issue(organization_id_or_slug: str, share_id: str) -> Any`

Retrieve a Shared Issue.

`GET /organizations/{organization_id_or_slug}/shared/issues/{share_id}/`

- Flags: read-only
- A step that uses it is safe: yes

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

### `ScriptedSentry`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.sentry]
use = "skein_drivers_sentry.driver:ScriptedSentry"
```

Install: `uv add "skein-drivers-sentry @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/sentry"`

No settings.

### `SentryApi`

Calls Sentry.

```toml
[drivers.sentry]
use = "skein_drivers_sentry.driver:SentryApi"
```

Install: `uv add "skein-drivers-sentry @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/sentry"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | "https://us.sentry.io/api/0" | no | The address of the service. | `base_url` | `SKEIN_DRIVERS__SENTRY__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__SENTRY__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__SENTRY__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__SENTRY__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__SENTRY__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__SENTRY__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__SENTRY__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__SENTRY__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-openapi/0.8.0" | no | The name the service sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__SENTRY__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__SENTRY__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__SENTRY__MAX_PAGES` |

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of Sentry.
# Real ones are in <capability>.json.
answers:
  retrieve_api_index: {}
  list_organizations: []
  get_organization: {}
  update_organization: {}
  list_organization_ai_conversations: []
  retrieve_organization_ai_conversation: {}
  assemble_organization_artifact_bundle: {}
  fetch_organization_available_actions: []
  get_organization_chunk_upload_options: {}
  upload_organization_chunks: null
  list_organization_code_mappings: []
  create_organization_code_mapping: {}
  update_organization_code_mapping: {}
  delete_organization_code_mapping: null
  bulk_upsert_organization_code_mappings: {}
  list_organization_codeowners_associations: {}
  get_organization_config_integrations: {}
  list_organization_dashboards: []
  create_organization_dashboard: {}
  get_organization_dashboard: {}
  update_organization_dashboard: {}
  delete_organization_dashboard: null
  list_organization_dashboard_revisions: []
  restore_organization_dashboard_revision: {}
  list_organization_detectors: []
  update_organization_detectors: []
  delete_organization_detectors: null
  get_organization_detector: {}
  update_organization_detector: {}
  delete_organization_detector: null
  list_organization_discover_saved_queries: []
  create_organization_discover_saved_query: {}
  get_organization_discover_saved_query: {}
  update_organization_discover_saved_query: {}
  delete_organization_discover_saved_query: null
  resolve_organization_dsn: {}
  list_organization_environments: []
  resolve_organization_event_id: {}
  list_organization_events: {}
  list_organization_events_dropped: {}
  list_organization_events_timeseries: {}
  create_organization_external_user: {}
  update_organization_external_user: {}
  delete_organization_external_user: null
  list_organization_flag_logs: {}
  retrieve_organization_flag_log: {}
  list_organization_forwarding: []
  create_organization_forwarding: {}
  update_organization_forwarding: {}
  delete_organization_forwarding: null
  list_organization_issue_views: []
  create_organization_issue_view: {}
  list_organization_integrations: []
  get_organization_integration: {}
  delete_organization_integration: null
  validate_organization_integration_channel: {}
  list_organization_integration_channels: {}
  list_organization_integration_repositories: {}
  list_organization_issues: []
  update_organization_issues: {}
  delete_organization_issues: null
  list_organization_members: []
  add_organization_member: {}
  get_organization_member: {}
  update_organization_member: {}
  delete_organization_member: null
  add_organization_member_team: {}
  update_organization_member_team: {}
  delete_organization_member_team: {}
  list_organization_monitors: []
  create_organization_monitor: {}
  get_organization_monitor: {}
  update_organization_monitor: {}
  delete_organization_monitor: null
  list_organization_monitor_checkins: []
  create_a_notebook: {}
  retrieve_a_notebook: {}
  create_a_notebook_block: {}
  update_a_notebook_block: {}
  delete_a_notebook_block: null
  reorder_notebook_blocks: {}
  list_organization_notifications_actions: {}
  create_organization_notifications_action: {}
  get_organization_notifications_action: {}
  update_organization_notifications_action: {}
  delete_organization_notifications_action: null
  list_organization_auth_tokens: []
  create_organization_auth_token: {}
  delete_organization_auth_token: null
  get_organization_preprod_artifact_install_details: {}
  get_organization_preprod_artifact_size_analysis: {}
  get_organization_preprod_artifact_snapshot: {}
  delete_organization_preprod_artifact_snapshot: null
  get_organization_preprod_snapshot_archive_status: {}
  start_organization_preprod_snapshot_archive: {}
  get_organization_preprod_artifact_snapshot_image: {}
  get_organization_preprod_artifact_snapshot_latest_base: {}
  list_organization_profiling_chunks: {}
  get_organization_profiling_flamegraph: {}
  list_organization_project_keys: []
  list_organization_projects: []
  create_organization_project: {}
  create_organization_project_detector: {}
  list_organization_relay_usage: []
  list_organization_release_threshold_statuses: {}
  list_organization_releases: []
  create_organization_release: {}
  get_organization_release: {}
  update_organization_release: {}
  delete_organization_release: null
  list_organization_release_commits: []
  list_organization_release_deploys: []
  create_organization_release_deploy: {}
  list_organization_release_files: []
  upload_organization_release_file: {}
  get_organization_release_file: {}
  update_organization_release_file: {}
  delete_organization_release_file: null
  get_organization_previous_release_with_commits: {}
  get_organization_replay_count: {}
  list_organization_replay_selectors: {}
  list_organization_replays: {}
  get_organization_replay: {}
  list_organization_repos: []
  list_organization_repo_commits: []
  update_organization_repository_settings: []
  list_organization_scim_v2_groups: {}
  provision_organization_scim_v2_group: {}
  get_organization_scim_v2_group: {}
  update_organization_scim_v2_group: null
  delete_organization_scim_v2_group: null
  list_organization_scim_v2_resource_types: {}
  get_organization_scim_v2_resource_type: {}
  get_organization_scim_v2_schema: {}
  get_organization_scim_v2_service_provider_config: {}
  list_organization_scim_v2_users: {}
  provision_organization_scim_v2_user: {}
  get_organization_scim_v2_user: {}
  update_organization_scim_v2_user: null
  delete_organization_scim_v2_user: null
  list_organization_sentry_app_components: []
  list_organization_sentry_apps: []
  get_organization_sessions: {}
  resolve_organization_short_id: {}
  star_organization_service_span: null
  unstar_organization_service_span: null
  get_organization_stats_summary: {}
  list_organization_stats_v2: {}
  list_organization_tags: []
  list_organization_teams: []
  create_organization_team: {}
  list_organization_trace_item_attributes: []
  list_organization_trace_metrics: []
  retrieve_trace_item_statistics: {}
  list_organization_trace_logs: {}
  get_organization_trace_meta: {}
  get_organization_trace: []
  list_organization_user_teams: []
  list_organization_workflows: []
  create_organization_workflow: {}
  update_organization_workflows: []
  delete_organization_workflows: null
  get_organization_workflow: {}
  update_organization_workflow: {}
  delete_organization_workflow: null
  get_project: {}
  update_project: {}
  delete_project: null
  list_stack_code_mapping_prefixes: {}
  list_project_code_owners: []
  create_project_code_owners: {}
  retrieve_project_code_owners: {}
  update_project_code_owners: {}
  delete_project_code_owners: null
  list_a_project_s_custom_inbound_filters: []
  create_a_custom_inbound_filter: {}
  retrieve_a_custom_inbound_filter: {}
  update_a_custom_inbound_filter: {}
  delete_a_custom_inbound_filter: null
  list_project_environments: []
  bulk_update_project_environments: []
  get_project_environment: {}
  update_project_environment: {}
  list_project_events: []
  get_project_event: {}
  list_project_event_attachments: []
  get_project_event_attachment: {}
  get_project_event_source_map_debug: {}
  assemble_project_debug_files: {}
  list_project_debug_files: []
  assemble_project_preprod_artifact: {}
  list_project_filters: []
  update_project_filter: null
  list_project_keys: []
  create_project_key: {}
  get_project_key: {}
  update_project_key: {}
  delete_project_key: null
  list_project_members: []
  get_project_monitor: {}
  update_project_monitor: {}
  delete_project_monitor: null
  list_project_monitor_checkins: []
  get_project_ownership: {}
  update_project_ownership: {}
  get_project_preprod_size_analysis_status_check_rules: {}
  create_project_preprod_size_analysis_skipped_status_check: null
  get_project_preprod_snapshot_status_check_rules: {}
  create_project_preprod_snapshot_skipped_status_check: null
  get_project_installable_build_latest: {}
  upload_project_preprod_artifact_snapshot: {}
  get_project_profiling_profile: {}
  list_project_releases: []
  list_project_release_commits: []
  list_project_release_files: []
  upload_project_release_file: {}
  get_project_release_file: {}
  update_project_release_file: {}
  delete_project_release_file: null
  get_project_release_setup_completion: []
  delete_project_replay: null
  list_project_replay_clicks: {}
  list_project_replay_recording_segments: []
  get_project_replay_recording_segment: {}
  list_project_replay_viewed_by: {}
  list_project_replay_deletion_jobs: {}
  create_project_replay_deletion_job: {}
  get_project_replay_deletion_job: {}
  list_project_repositories: []
  link_project_repository: {}
  list_project_seer_repositories: []
  add_project_seer_repositories: null
  replace_project_seer_repositories: null
  get_project_stacktrace_link: {}
  list_project_stats: []
  list_project_symbol_sources: []
  add_project_symbol_source: {}
  update_project_symbol_source: {}
  delete_project_symbol_source: null
  list_project_teams: []
  add_project_team: {}
  delete_project_team: {}
  retrieve_project_trace_item: {}
  list_a_project_s_user_feedback: []
  submit_user_feedback: {}
  list_project_users: []
  list_seer_models: {}
  execute_sentry_app_installation_external_issue_action: {}
  get_sentry_app_installation_external_request_options: {}
  get_sentry_app: {}
  update_sentry_app: {}
  delete_sentry_app: null
  get_team: {}
  update_team: {}
  delete_team: null
  create_team_external_team: {}
  update_team_external_team: {}
  delete_team_external_team: null
  list_team_members: []
  list_team_projects: []
  create_team_project: {}
  retrieve_user_details: {}
  list_a_tag_s_values: []
  list_a_project_s_service_hooks: []
  register_a_new_service_hook: {}
  retrieve_a_service_hook: {}
  update_a_service_hook: {}
  remove_a_service_hook: null
  list_a_project_s_issues: []
  bulk_mutate_a_list_of_issues: {}
  bulk_remove_a_list_of_issues: null
  retrieve_files_changed_in_a_release_s_commits: null
  list_an_organization_s_integration_platform_installations: []
  create_or_update_an_external_issue: {}
  delete_an_external_issue: null
  enable_spike_protection: null
  disable_spike_protection: null
  get_organization_issue: {}
  update_organization_issue: {}
  delete_organization_issue: null
  get_organization_issue_autofix_state: {}
  start_organization_issue_autofix: {}
  list_organization_issue_events: []
  get_organization_issue_event: {}
  list_organization_issue_external_issues: []
  delete_organization_issue_external_issue: null
  list_organization_issue_hashes: []
  list_organization_issue_integrations: []
  retrieve_an_integration_s_issue_config_for_an_issue: {}
  create_an_external_issue_and_link_it_to_an_issue: {}
  link_an_existing_external_issue_to_an_issue: {}
  unlink_an_external_issue_from_an_issue: null
  get_organization_issue_tag: {}
  list_organization_issue_tag_values: []
  get_organization_shared_issue: {}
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
