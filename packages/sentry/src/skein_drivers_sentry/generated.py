"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class Sentry(Driver):
    """API Reference, version v0.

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
    """

    server: ClassVar[str] = "https://us.sentry.io/api/0"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "retrieve_api_index": {"method": "GET", "path": "/"},
        "list_organizations": {
            "method": "GET",
            "path": "/organizations/",
            "params": {
                "owner": "query owner",
                "cursor": "query cursor",
                "query": "query query",
                "sort_by": "query sortBy",
                "per_page": "query per_page",
            },
        },
        "get_organization": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "detailed": "query detailed",
            },
        },
        "update_organization": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "list_organization_ai_conversations": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/agents/conversations/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "environment": "query environment",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "query": "query query",
                "sort": "query sort",
                "cursor": "query cursor",
                "per_page": "query per_page",
            },
        },
        "retrieve_organization_ai_conversation": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/agents/conversations/{conversation_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "conversation_id": "path conversation_id",
                "project": "query project",
                "environment": "query environment",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "cursor": "query cursor",
                "per_page": "query per_page",
            },
        },
        "assemble_organization_artifact_bundle": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/artifactbundle/assemble/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "fetch_organization_available_actions": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/available-actions/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "type": "query type",
            },
        },
        "get_organization_chunk_upload_options": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/chunk-upload/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
        },
        "upload_organization_chunks": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/chunk-upload/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "multipart/form-data",
        },
        "list_organization_code_mappings": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/code-mappings/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "integration_id": "query integrationId",
                "project": "query project",
                "cursor": "query cursor",
                "per_page": "query per_page",
            },
        },
        "create_organization_code_mapping": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/code-mappings/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "update_organization_code_mapping": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/code-mappings/{config_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "config_id": "path config_id",
            },
            "body": "application/json",
        },
        "delete_organization_code_mapping": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/code-mappings/{config_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "config_id": "path config_id",
            },
        },
        "bulk_upsert_organization_code_mappings": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/code-mappings/bulk/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "list_organization_codeowners_associations": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/codeowners-associations/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "provider": "query provider",
            },
        },
        "get_organization_config_integrations": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/config/integrations/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "provider_key": "query providerKey",
            },
        },
        "list_organization_dashboards": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/dashboards/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "filter": "query filter",
                "query": "query query",
                "sort": "query sort",
                "pin": "query pin",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "create_organization_dashboard": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/dashboards/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "get_organization_dashboard": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "dashboard_id": "path dashboard_id",
            },
        },
        "update_organization_dashboard": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "dashboard_id": "path dashboard_id",
            },
            "body": "application/json",
        },
        "delete_organization_dashboard": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "dashboard_id": "path dashboard_id",
            },
        },
        "list_organization_dashboard_revisions": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/revisions/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "dashboard_id": "path dashboard_id",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "restore_organization_dashboard_revision": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/revisions/{revision_id}/restore/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "dashboard_id": "path dashboard_id",
                "revision_id": "path revision_id",
            },
        },
        "list_organization_detectors": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/detectors/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "query": "query query",
                "sort_by": "query sortBy",
                "id": "query id",
                "type": "query type",
                "enabled": "query enabled",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "update_organization_detectors": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/detectors/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "query": "query query",
                "id": "query id",
            },
            "body": "application/json",
            "unsafe": True,
        },
        "delete_organization_detectors": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/detectors/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "query": "query query",
                "sort_by": "query sortBy",
                "id": "query id",
            },
            "unsafe": True,
        },
        "get_organization_detector": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/detectors/{detector_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "detector_id": "path detector_id",
            },
        },
        "update_organization_detector": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/detectors/{detector_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "detector_id": "path detector_id",
            },
            "body": "application/json",
        },
        "delete_organization_detector": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/detectors/{detector_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "detector_id": "path detector_id",
            },
        },
        "list_organization_discover_saved_queries": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/discover/saved/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "per_page": "query per_page",
                "cursor": "query cursor",
                "query": "query query",
                "sort_by": "query sortBy",
            },
        },
        "create_organization_discover_saved_query": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/discover/saved/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "get_organization_discover_saved_query": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/discover/saved/{query_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "query_id": "path query_id",
            },
        },
        "update_organization_discover_saved_query": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/discover/saved/{query_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "query_id": "path query_id",
            },
            "body": "application/json",
        },
        "delete_organization_discover_saved_query": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/discover/saved/{query_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "query_id": "path query_id",
            },
        },
        "resolve_organization_dsn": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/dsn-lookup/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "dsn": "query dsn",
            },
        },
        "list_organization_environments": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/environments/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "visibility": "query visibility",
            },
        },
        "resolve_organization_event_id": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/eventids/{event_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "event_id": "path event_id",
            },
        },
        "list_organization_events": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/events/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "field": "query field",
                "dataset": "query dataset",
                "end": "query end",
                "environment": "query environment",
                "referrer": "query referrer",
                "project": "query project",
                "start": "query start",
                "stats_period": "query statsPeriod",
                "per_page": "query per_page",
                "query": "query query",
                "sort": "query sort",
                "allow_aggregate_conditions": "query allowAggregateConditions",
                "cursor": "query cursor",
            },
        },
        "list_organization_events_dropped": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/events-dropped/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "dataset": "query dataset",
                "end": "query end",
                "environment": "query environment",
                "project": "query project",
                "start": "query start",
                "stats_period": "query statsPeriod",
                "interval": "query interval",
                "outcome": "query outcome",
                "reason": "query reason",
            },
        },
        "list_organization_events_timeseries": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/events-timeseries/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "dataset": "query dataset",
                "end": "query end",
                "environment": "query environment",
                "project": "query project",
                "start": "query start",
                "stats_period": "query statsPeriod",
                "top_events": "query topEvents",
                "comparison_delta": "query comparisonDelta",
                "interval": "query interval",
                "sort": "query sort",
                "group_by": "query groupBy",
                "y_axis": "query yAxis",
                "transformations_0": "query transformations[0]",
                "query": "query query",
                "disable_aggregate_extrapolation": "query disableAggregateExtrapolation",
                "prevent_metric_aggregates": "query preventMetricAggregates",
                "exclude_other": "query excludeOther",
            },
        },
        "create_organization_external_user": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/external-users/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "update_organization_external_user": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/external-users/{external_user_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "external_user_id": "path external_user_id",
            },
            "body": "application/json",
        },
        "delete_organization_external_user": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/external-users/{external_user_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "external_user_id": "path external_user_id",
            },
        },
        "list_organization_flag_logs": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/flags/logs/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "start": "query start",
                "end": "query end",
                "stats_period": "query statsPeriod",
                "stats_period_start": "query statsPeriodStart",
                "stats_period_end": "query statsPeriodEnd",
                "flag": "query flag",
                "provider": "query provider",
                "sort": "query sort",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "retrieve_organization_flag_log": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/flags/logs/{flag_log_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "flag_log_id": "path flag_log_id",
            },
        },
        "list_organization_forwarding": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/forwarding/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
        },
        "create_organization_forwarding": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/forwarding/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "update_organization_forwarding": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/forwarding/{data_forwarder_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "data_forwarder_id": "path data_forwarder_id",
            },
            "body": "application/json",
        },
        "delete_organization_forwarding": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/forwarding/{data_forwarder_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "data_forwarder_id": "path data_forwarder_id",
            },
        },
        "list_organization_issue_views": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/group-search-views/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "created_by": "query createdBy",
                "sort": "query sort",
                "query": "query query",
                "cursor": "query cursor",
            },
        },
        "create_organization_issue_view": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/group-search-views/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "list_organization_integrations": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/integrations/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "provider_key": "query providerKey",
                "features": "query features",
                "include_config": "query includeConfig",
                "cursor": "query cursor",
            },
        },
        "get_organization_integration": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/integrations/{integration_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "integration_id": "path integration_id",
            },
        },
        "delete_organization_integration": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/integrations/{integration_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "integration_id": "path integration_id",
            },
        },
        "validate_organization_integration_channel": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/integrations/{integration_id}/channel-validate/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "integration_id": "path integration_id",
                "channel": "query channel",
            },
        },
        "list_organization_integration_channels": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/integrations/{integration_id}/channels/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "integration_id": "path integration_id",
            },
        },
        "list_organization_integration_repositories": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/integrations/{integration_id}/repos/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "integration_id": "path integration_id",
                "search": "query search",
                "installable_only": "query installableOnly",
                "accessible_only": "query accessibleOnly",
            },
        },
        "list_organization_issues": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "environment": "query environment",
                "project": "query project",
                "stats_period": "query statsPeriod",
                "stats_period_start": "query statsPeriodStart",
                "stats_period_end": "query statsPeriodEnd",
                "start": "query start",
                "end": "query end",
                "group_stats_period": "query groupStatsPeriod",
                "short_id_lookup": "query shortIdLookup",
                "query": "query query",
                "sort": "query sort",
                "limit": "query limit",
                "expand": "query expand",
                "collapse": "query collapse",
                "cursor": "query cursor",
            },
        },
        "update_organization_issues": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/issues/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "environment": "query environment",
                "project": "query project",
                "id": "query id",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "query": "query query",
                "sort": "query sort",
            },
            "body": "application/json",
            "unsafe": True,
        },
        "delete_organization_issues": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/issues/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "environment": "query environment",
                "project": "query project",
                "id": "query id",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "query": "query query",
                "sort": "query sort",
            },
            "unsafe": True,
        },
        "list_organization_members": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/members/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "query": "query query",
                "cursor": "query cursor",
            },
        },
        "add_organization_member": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/members/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "get_organization_member": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/members/{member_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "member_id": "path member_id",
            },
        },
        "update_organization_member": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/members/{member_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "member_id": "path member_id",
            },
            "body": "application/json",
        },
        "delete_organization_member": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/members/{member_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "member_id": "path member_id",
            },
        },
        "add_organization_member_team": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/members/{member_id}/teams/{team_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "member_id": "path member_id",
                "team_id_or_slug": "path team_id_or_slug",
            },
        },
        "update_organization_member_team": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/members/{member_id}/teams/{team_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "member_id": "path member_id",
                "team_id_or_slug": "path team_id_or_slug",
            },
            "body": "application/json",
        },
        "delete_organization_member_team": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/members/{member_id}/teams/{team_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "member_id": "path member_id",
                "team_id_or_slug": "path team_id_or_slug",
            },
        },
        "list_organization_monitors": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/monitors/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "environment": "query environment",
                "owner": "query owner",
                "cursor": "query cursor",
            },
        },
        "create_organization_monitor": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/monitors/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "get_organization_monitor": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "monitor_id_or_slug": "path monitor_id_or_slug",
                "environment": "query environment",
            },
        },
        "update_organization_monitor": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "monitor_id_or_slug": "path monitor_id_or_slug",
            },
            "body": "application/json",
        },
        "delete_organization_monitor": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "monitor_id_or_slug": "path monitor_id_or_slug",
                "environment": "query environment",
            },
        },
        "list_organization_monitor_checkins": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/checkins/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "monitor_id_or_slug": "path monitor_id_or_slug",
                "cursor": "query cursor",
            },
        },
        "create_a_notebook": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/notebooks/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "retrieve_a_notebook": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/notebooks/{notebook_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "notebook_id": "path notebook_id",
            },
        },
        "create_a_notebook_block": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "notebook_id": "path notebook_id",
            },
            "body": "application/json",
        },
        "update_a_notebook_block": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/{block_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "notebook_id": "path notebook_id",
                "block_id": "path block_id",
            },
            "body": "application/json",
        },
        "delete_a_notebook_block": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/{block_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "notebook_id": "path notebook_id",
                "block_id": "path block_id",
            },
            "body": "application/json",
        },
        "reorder_notebook_blocks": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/order/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "notebook_id": "path notebook_id",
            },
            "body": "application/json",
        },
        "list_organization_notifications_actions": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/notifications/actions/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "project_id_or_slug": "query project_id_or_slug",
                "trigger_type": "query triggerType",
            },
        },
        "create_organization_notifications_action": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/notifications/actions/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "get_organization_notifications_action": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/notifications/actions/{action_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "action_id": "path action_id",
            },
        },
        "update_organization_notifications_action": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/notifications/actions/{action_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "action_id": "path action_id",
            },
            "body": "application/json",
        },
        "delete_organization_notifications_action": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/notifications/actions/{action_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "action_id": "path action_id",
            },
        },
        "list_organization_auth_tokens": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/org-auth-tokens/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
        },
        "create_organization_auth_token": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/org-auth-tokens/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "delete_organization_auth_token": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/org-auth-tokens/{token_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "token_id": "path token_id",
            },
        },
        "get_organization_preprod_artifact_install_details": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/preprodartifacts/{artifact_id}/install-details/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "artifact_id": "path artifact_id",
            },
        },
        "get_organization_preprod_artifact_size_analysis": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/preprodartifacts/{artifact_id}/size-analysis/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "artifact_id": "path artifact_id",
                "base_artifact_id": "query baseArtifactId",
            },
        },
        "get_organization_preprod_artifact_snapshot": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "snapshot_id": "path snapshot_id",
                "compact_metadata": "query compact_metadata",
            },
        },
        "delete_organization_preprod_artifact_snapshot": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "snapshot_id": "path snapshot_id",
            },
        },
        "get_organization_preprod_snapshot_archive_status": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/archive/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "snapshot_id": "path snapshot_id",
            },
        },
        "start_organization_preprod_snapshot_archive": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/archive/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "snapshot_id": "path snapshot_id",
            },
        },
        "get_organization_preprod_artifact_snapshot_image": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/images/{image_identifier}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "snapshot_id": "path snapshot_id",
                "image_identifier": "path image_identifier",
            },
        },
        "get_organization_preprod_artifact_snapshot_latest_base": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/preprodartifacts/snapshots/latest-base/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "app_id": "query app_id",
                "branch": "query branch",
                "project": "query project",
                "compact_metadata": "query compact_metadata",
            },
        },
        "list_organization_profiling_chunks": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/profiling/chunks/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "profiler_id": "query profiler_id",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
            },
        },
        "get_organization_profiling_flamegraph": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/profiling/flamegraph/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "environment": "query environment",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "fingerprint": "query fingerprint",
                "data_source": "query dataSource",
                "query": "query query",
                "expand": "query expand",
            },
        },
        "list_organization_project_keys": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/project-keys/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "cursor": "query cursor",
                "team": "query team",
                "status": "query status",
            },
        },
        "list_organization_projects": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/projects/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "cursor": "query cursor",
                "per_page": "query per_page",
                "query": "query query",
            },
        },
        "create_organization_project": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/projects/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "create_organization_project_detector": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/projects/{project_id_or_slug}/detectors/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "list_organization_relay_usage": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/relay_usage/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
        },
        "list_organization_release_threshold_statuses": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/release-threshold-statuses/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "start": "query start",
                "end": "query end",
                "environment": "query environment",
                "project_slug": "query projectSlug",
                "release": "query release",
                "project": "query project",
            },
        },
        "list_organization_releases": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/releases/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "environment": "query environment",
                "query": "query query",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "create_organization_release": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/releases/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "get_organization_release": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
                "project_id": "query project_id",
                "project": "query project",
                "health": "query health",
                "adoption_stages": "query adoptionStages",
                "summary_stats_period": "query summaryStatsPeriod",
                "health_stats_period": "query healthStatsPeriod",
                "sort": "query sort",
                "status": "query status",
                "query": "query query",
            },
        },
        "update_organization_release": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
            },
            "body": "application/json",
        },
        "delete_organization_release": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
            },
        },
        "list_organization_release_commits": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/commits/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
                "cursor": "query cursor",
            },
        },
        "list_organization_release_deploys": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/deploys/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
                "cursor": "query cursor",
            },
        },
        "create_organization_release_deploy": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/deploys/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
            },
            "body": "application/json",
        },
        "list_organization_release_files": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/files/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
                "query": "query query",
                "checksum": "query checksum",
                "cursor": "query cursor",
            },
        },
        "upload_organization_release_file": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/files/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
            },
            "body": "multipart/form-data",
        },
        "get_organization_release_file": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/files/{file_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
                "file_id": "path file_id",
                "download": "query download",
            },
        },
        "update_organization_release_file": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/files/{file_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
                "file_id": "path file_id",
            },
            "body": "application/json",
        },
        "delete_organization_release_file": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/files/{file_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
                "file_id": "path file_id",
            },
        },
        "get_organization_previous_release_with_commits": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/previous-with-commits/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
                "project": "query project",
            },
        },
        "get_organization_replay_count": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/replay-count/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "query": "query query",
                "data_source": "query data_source",
                "environment": "query environment",
                "start": "query start",
                "end": "query end",
                "stats_period": "query statsPeriod",
                "project": "query project",
                "project_id_or_slug": "query project_id_or_slug",
                "return_ids": "query returnIds",
            },
        },
        "list_organization_replay_selectors": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/replay-selectors/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "environment": "query environment",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "project": "query project",
                "project_slug": "query projectSlug",
                "sort": "query sort",
                "sort_by": "query sortBy",
                "order_by": "query orderBy",
                "cursor": "query cursor",
                "per_page": "query per_page",
                "query": "query query",
            },
        },
        "list_organization_replays": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/replays/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "field": "query field",
                "project": "query project",
                "project_slug": "query projectSlug",
                "environment": "query environment",
                "sort": "query sort",
                "sort_by": "query sortBy",
                "order_by": "query orderBy",
                "query": "query query",
                "query_referrer": "query queryReferrer",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "get_organization_replay": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/replays/{replay_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "replay_id": "path replay_id",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "field": "query field",
                "project": "query project",
                "project_slug": "query projectSlug",
                "environment": "query environment",
                "sort": "query sort",
                "sort_by": "query sortBy",
                "order_by": "query orderBy",
                "query": "query query",
                "query_referrer": "query queryReferrer",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "list_organization_repos": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/repos/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "query": "query query",
                "status": "query status",
                "integration_id": "query integration_id",
                "expand": "query expand",
                "cursor": "query cursor",
                "per_page": "query per_page",
            },
        },
        "list_organization_repo_commits": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/repos/{repo_id}/commits/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "repo_id": "path repo_id",
                "cursor": "query cursor",
            },
        },
        "update_organization_repository_settings": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/repos/settings/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "list_organization_scim_v2_groups": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Groups",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "start_index": "query startIndex",
                "count": "query count",
                "filter": "query filter",
                "excluded_attributes": "query excludedAttributes",
            },
        },
        "provision_organization_scim_v2_group": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Groups",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "get_organization_scim_v2_group": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Groups/{team_id_or_slug}",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
            },
        },
        "update_organization_scim_v2_group": {
            "method": "PATCH",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Groups/{team_id_or_slug}",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
            },
            "body": "application/json",
        },
        "delete_organization_scim_v2_group": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Groups/{team_id_or_slug}",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
            },
        },
        "list_organization_scim_v2_resource_types": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/ResourceTypes",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
        },
        "get_organization_scim_v2_resource_type": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/ResourceTypes/{resource_type_name}",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "resource_type_name": "path resource_type_name",
            },
        },
        "get_organization_scim_v2_schema": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Schemas/{schema_uri}",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "schema_uri": "path schema_uri",
            },
        },
        "get_organization_scim_v2_service_provider_config": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/ServiceProviderConfig",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
        },
        "list_organization_scim_v2_users": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Users",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "start_index": "query startIndex",
                "count": "query count",
                "filter": "query filter",
                "excluded_attributes": "query excludedAttributes",
            },
        },
        "provision_organization_scim_v2_user": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Users",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "get_organization_scim_v2_user": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Users/{member_id}",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "member_id": "path member_id",
            },
        },
        "update_organization_scim_v2_user": {
            "method": "PATCH",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Users/{member_id}",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "member_id": "path member_id",
            },
            "body": "application/json",
        },
        "delete_organization_scim_v2_user": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/scim/v2/Users/{member_id}",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "member_id": "path member_id",
            },
        },
        "list_organization_sentry_app_components": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/sentry-app-components/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "cursor": "query cursor",
                "filter": "query filter",
            },
        },
        "list_organization_sentry_apps": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/sentry-apps/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
        },
        "get_organization_sessions": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/sessions/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "field": "query field",
                "start": "query start",
                "end": "query end",
                "environment": "query environment",
                "stats_period": "query statsPeriod",
                "project": "query project",
                "per_page": "query per_page",
                "interval": "query interval",
                "group_by": "query groupBy",
                "order_by": "query orderBy",
                "include_totals": "query includeTotals",
                "include_series": "query includeSeries",
                "query": "query query",
            },
        },
        "resolve_organization_short_id": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/shortids/{issue_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "collapse": "query collapse",
            },
        },
        "star_organization_service_span": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/starred-service-spans/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "unstar_organization_service_span": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/starred-service-spans/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "service_span": "query service_span",
                "project_id": "query project_id",
            },
        },
        "get_organization_stats_summary": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/stats-summary/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "field": "query field",
                "stats_period": "query statsPeriod",
                "interval": "query interval",
                "start": "query start",
                "end": "query end",
                "project": "query project",
                "category": "query category",
                "outcome": "query outcome",
                "reason": "query reason",
                "download": "query download",
            },
        },
        "list_organization_stats_v2": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/stats_v2/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "group_by": "query groupBy",
                "field": "query field",
                "stats_period": "query statsPeriod",
                "interval": "query interval",
                "start": "query start",
                "end": "query end",
                "project": "query project",
                "category": "query category",
                "outcome": "query outcome",
                "reason": "query reason",
            },
        },
        "list_organization_tags": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/tags/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "environment": "query environment",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "dataset": "query dataset",
                "use_cache": "query use_cache",
                "use_flags_backend": "query useFlagsBackend",
            },
        },
        "list_organization_teams": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/teams/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "detailed": "query detailed",
                "cursor": "query cursor",
                "per_page": "query per_page",
                "query": "query query",
            },
        },
        "create_organization_team": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/teams/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "list_organization_trace_item_attributes": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/trace-items/attributes/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "environment": "query environment",
                "project": "query project",
                "dataset": "query dataset",
                "item_type": "query itemType",
                "attribute_type": "query attributeType",
                "substring_match": "query substringMatch",
                "query": "query query",
                "expand": "query expand",
                "cursor": "query cursor",
            },
        },
        "list_organization_trace_metrics": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/trace-items/metrics/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project": "query project",
                "environment": "query environment",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "query": "query query",
                "sort": "query sort",
                "expand": "query expand",
                "context_only": "query contextOnly",
            },
        },
        "retrieve_trace_item_statistics": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/trace-items/stats/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "stats_type": "query statsType",
                "project": "query project",
                "environment": "query environment",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "query": "query query",
                "substring_match": "query substringMatch",
                "trace_items_limit": "query traceItemsLimit",
                "item_type": "query itemType",
                "cursor": "query cursor",
            },
        },
        "list_organization_trace_logs": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/trace-logs/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "trace_id": "query traceId",
                "replay_id": "query replayId",
                "query": "query query",
                "sort": "query sort",
                "timestamp": "query timestamp",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "get_organization_trace_meta": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/trace-meta/{trace_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "trace_id": "path trace_id",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "timestamp": "query timestamp",
                "include_uptime": "query include_uptime",
            },
        },
        "get_organization_trace": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/trace/{trace_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "trace_id": "path trace_id",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
                "referrer": "query referrer",
                "timestamp": "query timestamp",
                "error_id": "query errorId",
                "additional_attributes": "query additional_attributes",
                "include_uptime": "query include_uptime",
            },
        },
        "list_organization_user_teams": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/user-teams/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
        },
        "list_organization_workflows": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/workflows/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "sort_by": "query sortBy",
                "query": "query query",
                "id": "query id",
                "detector": "query detector",
                "type": "query type",
                "project": "query project",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "create_organization_workflow": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/workflows/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "update_organization_workflows": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/workflows/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "query": "query query",
                "id": "query id",
                "project": "query project",
            },
            "body": "application/json",
            "unsafe": True,
        },
        "delete_organization_workflows": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/workflows/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "query": "query query",
                "id": "query id",
                "project": "query project",
            },
            "unsafe": True,
        },
        "get_organization_workflow": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/workflows/{workflow_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "workflow_id": "path workflow_id",
            },
        },
        "update_organization_workflow": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/workflows/{workflow_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "workflow_id": "path workflow_id",
            },
            "body": "application/json",
        },
        "delete_organization_workflow": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/workflows/{workflow_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "workflow_id": "path workflow_id",
            },
        },
        "get_project": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "update_project": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "delete_project": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "list_stack_code_mapping_prefixes": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/code-mapping-prefixes/stack/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "list_project_code_owners": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "expand": "query expand",
            },
        },
        "create_project_code_owners": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "retrieve_project_code_owners": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/{codeowners_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "codeowners_id": "path codeowners_id",
            },
        },
        "update_project_code_owners": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/{codeowners_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "codeowners_id": "path codeowners_id",
            },
            "body": "application/json",
        },
        "delete_project_code_owners": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/{codeowners_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "codeowners_id": "path codeowners_id",
            },
        },
        "list_a_project_s_custom_inbound_filters": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "create_a_custom_inbound_filter": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "retrieve_a_custom_inbound_filter": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/{filter_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "filter_id": "path filter_id",
            },
        },
        "update_a_custom_inbound_filter": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/{filter_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "filter_id": "path filter_id",
            },
            "body": "application/json",
        },
        "delete_a_custom_inbound_filter": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/{filter_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "filter_id": "path filter_id",
            },
        },
        "list_project_environments": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/environments/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "visibility": "query visibility",
            },
        },
        "bulk_update_project_environments": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/environments/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "get_project_environment": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/environments/{environment}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "environment": "path environment",
            },
        },
        "update_project_environment": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/environments/{environment}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "environment": "path environment",
            },
            "body": "application/json",
        },
        "list_project_events": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/events/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "stats_period": "query statsPeriod",
                "stats_period_start": "query statsPeriodStart",
                "stats_period_end": "query statsPeriodEnd",
                "start": "query start",
                "end": "query end",
                "cursor": "query cursor",
                "full": "query full",
                "sample": "query sample",
            },
        },
        "get_project_event": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "event_id": "path event_id",
                "environment": "query environment",
                "start": "query start",
                "end": "query end",
                "stats_period": "query statsPeriod",
                "stats_period_start": "query statsPeriodStart",
                "stats_period_end": "query statsPeriodEnd",
                "collapse": "query collapse",
            },
        },
        "list_project_event_attachments": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/attachments/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "event_id": "path event_id",
                "query": "query query",
                "cursor": "query cursor",
            },
        },
        "get_project_event_attachment": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/attachments/{attachment_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "event_id": "path event_id",
                "attachment_id": "path attachment_id",
                "download": "query download",
            },
        },
        "get_project_event_source_map_debug": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/source-map-debug/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "event_id": "path event_id",
            },
        },
        "assemble_project_debug_files": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/files/difs/assemble/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "list_project_debug_files": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/files/dsyms/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "query": "query query",
                "debug_id": "query debug_id",
                "code_id": "query code_id",
                "file_formats": "query file_formats",
                "cursor": "query cursor",
            },
        },
        "assemble_project_preprod_artifact": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/files/preprodartifacts/assemble/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "list_project_filters": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/filters/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "update_project_filter": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/filters/{filter_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "filter_id": "path filter_id",
            },
            "body": "application/json",
        },
        "list_project_keys": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/keys/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "cursor": "query cursor",
                "status": "query status",
            },
        },
        "create_project_key": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/keys/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "get_project_key": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/keys/{key_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "key_id": "path key_id",
            },
        },
        "update_project_key": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/keys/{key_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "key_id": "path key_id",
            },
            "body": "application/json",
        },
        "delete_project_key": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/keys/{key_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "key_id": "path key_id",
            },
        },
        "list_project_members": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/members/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "get_project_monitor": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "monitor_id_or_slug": "path monitor_id_or_slug",
            },
        },
        "update_project_monitor": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "monitor_id_or_slug": "path monitor_id_or_slug",
            },
            "body": "application/json",
        },
        "delete_project_monitor": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "monitor_id_or_slug": "path monitor_id_or_slug",
                "environment": "query environment",
            },
        },
        "list_project_monitor_checkins": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/checkins/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "monitor_id_or_slug": "path monitor_id_or_slug",
            },
        },
        "get_project_ownership": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/ownership/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "update_project_ownership": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/ownership/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "get_project_preprod_size_analysis_status_check_rules": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/size-analysis/status-check-rules/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "create_project_preprod_size_analysis_skipped_status_check": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/size-analysis/status-checks/skip/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "get_project_preprod_snapshot_status_check_rules": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/snapshots/status-check-rules/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "create_project_preprod_snapshot_skipped_status_check": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/snapshots/status-checks/skip/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "get_project_installable_build_latest": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/preprodartifacts/build-distribution/latest/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "app_id": "query appId",
                "platform": "query platform",
                "build_version": "query buildVersion",
                "build_number": "query buildNumber",
                "main_binary_identifier": "query mainBinaryIdentifier",
                "build_configuration": "query buildConfiguration",
                "codesigning_type": "query codesigningType",
                "install_groups": "query installGroups",
            },
        },
        "upload_project_preprod_artifact_snapshot": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/preprodartifacts/snapshots/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "get_project_profiling_profile": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/profiling/profiles/{profile_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "profile_id": "path profile_id",
            },
        },
        "list_project_releases": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/releases/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "environment": "query environment",
                "query": "query query",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "list_project_release_commits": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/commits/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "version": "path version",
                "cursor": "query cursor",
            },
        },
        "list_project_release_files": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "version": "path version",
                "query": "query query",
                "checksum": "query checksum",
                "cursor": "query cursor",
            },
        },
        "upload_project_release_file": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "version": "path version",
            },
            "body": "multipart/form-data",
        },
        "get_project_release_file": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/{file_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "version": "path version",
                "file_id": "path file_id",
                "download": "query download",
            },
        },
        "update_project_release_file": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/{file_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "version": "path version",
                "file_id": "path file_id",
            },
            "body": "application/json",
        },
        "delete_project_release_file": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/{file_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "version": "path version",
                "file_id": "path file_id",
            },
        },
        "get_project_release_setup_completion": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/releases/completion/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "delete_project_replay": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "replay_id": "path replay_id",
            },
        },
        "list_project_replay_clicks": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/clicks/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "replay_id": "path replay_id",
                "cursor": "query cursor",
                "environment": "query environment",
                "per_page": "query per_page",
                "query": "query query",
            },
        },
        "list_project_replay_recording_segments": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/recording-segments/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "replay_id": "path replay_id",
                "cursor": "query cursor",
                "per_page": "query per_page",
            },
        },
        "get_project_replay_recording_segment": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/recording-segments/{segment_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "replay_id": "path replay_id",
                "segment_id": "path segment_id",
            },
        },
        "list_project_replay_viewed_by": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/viewed-by/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "replay_id": "path replay_id",
            },
        },
        "list_project_replay_deletion_jobs": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/replays/jobs/delete/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
        },
        "create_project_replay_deletion_job": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/replays/jobs/delete/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "get_project_replay_deletion_job": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/replays/jobs/delete/{job_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "job_id": "path job_id",
            },
        },
        "list_project_repositories": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/repo/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "include_mapping_count": "query includeMappingCount",
            },
        },
        "link_project_repository": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/repo/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "list_project_seer_repositories": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/seer/repos/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "query": "query query",
                "sort_by": "query sortBy",
                "cursor": "query cursor",
                "per_page": "query per_page",
            },
        },
        "add_project_seer_repositories": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/seer/repos/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "replace_project_seer_repositories": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/seer/repos/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "get_project_stacktrace_link": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/stacktrace-link/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "file": "query file",
                "platform": "query platform",
                "abs_path": "query absPath",
                "commit_id": "query commitId",
                "sdk_name": "query sdkName",
                "module": "query module",
                "package": "query package",
                "line_no": "query lineNo",
                "group_id": "query groupId",
            },
        },
        "list_project_stats": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/stats/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "stat": "query stat",
                "since": "query since",
                "until": "query until",
                "resolution": "query resolution",
            },
        },
        "list_project_symbol_sources": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "id": "query id",
            },
        },
        "add_project_symbol_source": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "update_project_symbol_source": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "id": "query id",
            },
            "body": "application/json",
        },
        "delete_project_symbol_source": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "id": "query id",
            },
        },
        "list_project_teams": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/teams/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "cursor": "query cursor",
            },
        },
        "add_project_team": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/teams/{team_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
            },
        },
        "delete_project_team": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/teams/{team_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
            },
        },
        "retrieve_project_trace_item": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/trace-items/{item_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "item_id": "path item_id",
                "trace_id": "query trace_id",
                "item_type": "query item_type",
                "routing_hint": "query routing_hint",
                "timestamp": "query timestamp",
                "stats_period": "query statsPeriod",
                "start": "query start",
                "end": "query end",
            },
        },
        "list_a_project_s_user_feedback": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/user-feedback/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "cursor": "query cursor",
            },
        },
        "submit_user_feedback": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/user-feedback/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "list_project_users": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/users/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "query": "query query",
                "cursor": "query cursor",
            },
        },
        "list_seer_models": {
            "method": "GET",
            "path": "/seer/models/",
            "server": "https://{region}.sentry.io/api/0",
        },
        "execute_sentry_app_installation_external_issue_action": {
            "method": "POST",
            "path": "/sentry-app-installations/{uuid}/external-issue-actions/",
            "params": {
                "uuid": "path uuid",
                "expected_external_issue_url": "query expectedExternalIssueUrl",
            },
            "body": "application/json",
        },
        "get_sentry_app_installation_external_request_options": {
            "method": "GET",
            "path": "/sentry-app-installations/{uuid}/external-requests/",
            "params": {
                "uuid": "path uuid",
                "uri": "query uri",
                "project_id": "query projectId",
                "query": "query query",
                "dependent_data": "query dependentData",
            },
        },
        "get_sentry_app": {
            "method": "GET",
            "path": "/sentry-apps/{sentry_app_id_or_slug}/",
            "params": {"sentry_app_id_or_slug": "path sentry_app_id_or_slug"},
        },
        "update_sentry_app": {
            "method": "PUT",
            "path": "/sentry-apps/{sentry_app_id_or_slug}/",
            "params": {"sentry_app_id_or_slug": "path sentry_app_id_or_slug"},
            "body": "application/json",
        },
        "delete_sentry_app": {
            "method": "DELETE",
            "path": "/sentry-apps/{sentry_app_id_or_slug}/",
            "params": {"sentry_app_id_or_slug": "path sentry_app_id_or_slug"},
        },
        "get_team": {
            "method": "GET",
            "path": "/teams/{organization_id_or_slug}/{team_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
                "expand": "query expand",
                "collapse": "query collapse",
            },
        },
        "update_team": {
            "method": "PUT",
            "path": "/teams/{organization_id_or_slug}/{team_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
            },
            "body": "application/json",
        },
        "delete_team": {
            "method": "DELETE",
            "path": "/teams/{organization_id_or_slug}/{team_id_or_slug}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
            },
        },
        "create_team_external_team": {
            "method": "POST",
            "path": "/teams/{organization_id_or_slug}/{team_id_or_slug}/external-teams/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
            },
            "body": "application/json",
        },
        "update_team_external_team": {
            "method": "PUT",
            "path": "/teams/{organization_id_or_slug}/{team_id_or_slug}/external-teams/{external_team_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
                "external_team_id": "path external_team_id",
            },
            "body": "application/json",
        },
        "delete_team_external_team": {
            "method": "DELETE",
            "path": "/teams/{organization_id_or_slug}/{team_id_or_slug}/external-teams/{external_team_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
                "external_team_id": "path external_team_id",
            },
        },
        "list_team_members": {
            "method": "GET",
            "path": "/teams/{organization_id_or_slug}/{team_id_or_slug}/members/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
                "cursor": "query cursor",
            },
        },
        "list_team_projects": {
            "method": "GET",
            "path": "/teams/{organization_id_or_slug}/{team_id_or_slug}/projects/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
                "cursor": "query cursor",
            },
        },
        "create_team_project": {
            "method": "POST",
            "path": "/teams/{organization_id_or_slug}/{team_id_or_slug}/projects/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "team_id_or_slug": "path team_id_or_slug",
            },
            "body": "application/json",
        },
        "retrieve_user_details": {
            "method": "GET",
            "path": "/users/{user_id}/",
            "params": {"user_id": "path user_id"},
        },
        "list_a_tag_s_values": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/tags/{key}/values/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "key": "path key",
                "cursor": "query cursor",
            },
        },
        "list_a_project_s_service_hooks": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "cursor": "query cursor",
            },
        },
        "register_a_new_service_hook": {
            "method": "POST",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
            },
            "body": "application/json",
        },
        "retrieve_a_service_hook": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/{hook_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "hook_id": "path hook_id",
            },
        },
        "update_a_service_hook": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/{hook_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "hook_id": "path hook_id",
            },
            "body": "application/json",
        },
        "remove_a_service_hook": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/{hook_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "hook_id": "path hook_id",
            },
        },
        "list_a_project_s_issues": {
            "method": "GET",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/issues/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "stats_period": "query statsPeriod",
                "short_id_lookup": "query shortIdLookup",
                "query": "query query",
                "hashes": "query hashes",
                "sort": "query sort",
                "limit": "query limit",
                "cursor": "query cursor",
            },
        },
        "bulk_mutate_a_list_of_issues": {
            "method": "PUT",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/issues/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "id": "query id",
                "query": "query query",
            },
            "body": "application/json",
            "unsafe": True,
        },
        "bulk_remove_a_list_of_issues": {
            "method": "DELETE",
            "path": "/projects/{organization_id_or_slug}/{project_id_or_slug}/issues/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "project_id_or_slug": "path project_id_or_slug",
                "id": "query id",
                "query": "query query",
            },
            "unsafe": True,
        },
        "retrieve_files_changed_in_a_release_s_commits": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/releases/{version}/commitfiles/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "version": "path version",
            },
        },
        "list_an_organization_s_integration_platform_installations": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/sentry-app-installations/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "cursor": "query cursor",
            },
        },
        "create_or_update_an_external_issue": {
            "method": "POST",
            "path": "/sentry-app-installations/{uuid}/external-issues/",
            "params": {"uuid": "path uuid"},
            "body": "application/json",
        },
        "delete_an_external_issue": {
            "method": "DELETE",
            "path": "/sentry-app-installations/{uuid}/external-issues/{external_issue_id}/",
            "params": {"uuid": "path uuid", "external_issue_id": "path external_issue_id"},
        },
        "enable_spike_protection": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/spike-protections/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "disable_spike_protection": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/spike-protections/",
            "params": {"organization_id_or_slug": "path organization_id_or_slug"},
            "body": "application/json",
        },
        "get_organization_issue": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "environment": "query environment",
                "expand": "query expand",
                "collapse": "query collapse",
            },
        },
        "update_organization_issue": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
            },
            "body": "application/json",
        },
        "delete_organization_issue": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
            },
        },
        "get_organization_issue_autofix_state": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/autofix/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "llm_format": "query llmFormat",
            },
        },
        "start_organization_issue_autofix": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/autofix/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
            },
            "body": "application/json",
        },
        "list_organization_issue_events": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/events/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "start": "query start",
                "end": "query end",
                "stats_period": "query statsPeriod",
                "stats_period_start": "query statsPeriodStart",
                "stats_period_end": "query statsPeriodEnd",
                "environment": "query environment",
                "full": "query full",
                "sample": "query sample",
                "query": "query query",
                "per_page": "query per_page",
                "cursor": "query cursor",
            },
        },
        "get_organization_issue_event": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/events/{event_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "event_id": "path event_id",
                "environment": "query environment",
                "start": "query start",
                "end": "query end",
                "stats_period": "query statsPeriod",
                "stats_period_start": "query statsPeriodStart",
                "stats_period_end": "query statsPeriodEnd",
                "collapse": "query collapse",
                "llm_format": "query llmFormat",
            },
        },
        "list_organization_issue_external_issues": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/external-issues/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "cursor": "query cursor",
            },
        },
        "delete_organization_issue_external_issue": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/external-issues/{external_issue_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "external_issue_id": "path external_issue_id",
            },
        },
        "list_organization_issue_hashes": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/hashes/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "full": "query full",
                "cursor": "query cursor",
            },
        },
        "list_organization_issue_integrations": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "cursor": "query cursor",
                "per_page": "query per_page",
            },
        },
        "retrieve_an_integration_s_issue_config_for_an_issue": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "integration_id": "path integration_id",
                "action": "query action",
            },
        },
        "create_an_external_issue_and_link_it_to_an_issue": {
            "method": "POST",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "integration_id": "path integration_id",
            },
            "body": "application/json",
        },
        "link_an_existing_external_issue_to_an_issue": {
            "method": "PUT",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "integration_id": "path integration_id",
            },
            "body": "application/json",
            "unsafe": True,
        },
        "unlink_an_external_issue_from_an_issue": {
            "method": "DELETE",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "integration_id": "path integration_id",
                "external_issue": "query externalIssue",
            },
        },
        "get_organization_issue_tag": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/tags/{key}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "key": "path key",
                "environment": "query environment",
            },
        },
        "list_organization_issue_tag_values": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/issues/{issue_id}/tags/{key}/values/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "issue_id": "path issue_id",
                "key": "path key",
                "sort": "query sort",
                "environment": "query environment",
            },
        },
        "get_organization_shared_issue": {
            "method": "GET",
            "path": "/organizations/{organization_id_or_slug}/shared/issues/{share_id}/",
            "params": {
                "organization_id_or_slug": "path organization_id_or_slug",
                "share_id": "path share_id",
            },
        },
    }

    @capability(read_only=True)
    def retrieve_api_index(self) -> Any:
        """Retrieve the Current Credentials.

        `GET /`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organizations(
        self,
        owner: bool | None = None,
        cursor: str | None = None,
        query: str | None = None,
        sort_by: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List Your Organizations.

        `GET /organizations/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization(self, organization_id_or_slug: str, detailed: str | None = None) -> Any:
        """Retrieve an Organization.

        `GET /organizations/{organization_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization(
        self, organization_id_or_slug: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an Organization.

        `PUT /organizations/{organization_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_ai_conversations(
        self,
        organization_id_or_slug: str,
        project: list[int | str] | None = None,
        environment: list[str] | None = None,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        query: str | None = None,
        sort: str | None = None,
        cursor: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List an Organization's AI Conversations.

        `GET /organizations/{organization_id_or_slug}/agents/conversations/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_organization_ai_conversation(
        self,
        organization_id_or_slug: str,
        conversation_id: str,
        project: list[int | str] | None = None,
        environment: list[str] | None = None,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        cursor: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """Retrieve an Organization's AI Conversation.

        `GET /organizations/{organization_id_or_slug}/agents/conversations/{conversation_id}/`
        """
        raise NotImplementedError

    @capability()
    def assemble_organization_artifact_bundle(
        self, organization_id_or_slug: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Assemble an Artifact Bundle.

        `POST /organizations/{organization_id_or_slug}/artifactbundle/assemble/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def fetch_organization_available_actions(
        self, organization_id_or_slug: str, type: list[str] | None = None
    ) -> Any:
        """List Available Alert Actions.

        `GET /organizations/{organization_id_or_slug}/available-actions/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_chunk_upload_options(self, organization_id_or_slug: str) -> Any:
        """Retrieve Chunk Upload Options.

        `GET /organizations/{organization_id_or_slug}/chunk-upload/`
        """
        raise NotImplementedError

    @capability()
    def upload_organization_chunks(self, organization_id_or_slug: str, body: dict[str, Any]) -> Any:
        """Upload File Chunks.

        `POST /organizations/{organization_id_or_slug}/chunk-upload/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_code_mappings(
        self,
        organization_id_or_slug: str,
        integration_id: str | None = None,
        project: list[str] | None = None,
        cursor: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List an Organization's Code Mappings.

        `GET /organizations/{organization_id_or_slug}/code-mappings/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_code_mapping(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create an Organization Code Mapping.

        `POST /organizations/{organization_id_or_slug}/code-mappings/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_code_mapping(
        self, organization_id_or_slug: str, config_id: int, body: dict[str, Any]
    ) -> Any:
        """Update an Organization Code Mapping.

        `PUT /organizations/{organization_id_or_slug}/code-mappings/{config_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_code_mapping(self, organization_id_or_slug: str, config_id: int) -> Any:
        """Delete an Organization Code Mapping.

        `DELETE /organizations/{organization_id_or_slug}/code-mappings/{config_id}/`
        """
        raise NotImplementedError

    @capability()
    def bulk_upsert_organization_code_mappings(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create or Update Organization Code Mappings in Bulk.

        `POST /organizations/{organization_id_or_slug}/code-mappings/bulk/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_codeowners_associations(
        self,
        organization_id_or_slug: str,
        project: list[str] | None = None,
        provider: str | None = None,
    ) -> Any:
        """List Code Owner Associations.

        `GET /organizations/{organization_id_or_slug}/codeowners-associations/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_config_integrations(
        self, organization_id_or_slug: str, provider_key: str | None = None
    ) -> Any:
        """Get Integration Provider Information.

        `GET /organizations/{organization_id_or_slug}/config/integrations/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_dashboards(
        self,
        organization_id_or_slug: str,
        filter: list[str] | None = None,
        query: str | None = None,
        sort: str | None = None,
        pin: str | None = None,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List an Organization's Custom Dashboards.

        `GET /organizations/{organization_id_or_slug}/dashboards/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_dashboard(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a New Dashboard for an Organization.

        `POST /organizations/{organization_id_or_slug}/dashboards/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_dashboard(self, organization_id_or_slug: str, dashboard_id: int) -> Any:
        """Retrieve an Organization's Custom Dashboard.

        `GET /organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_dashboard(
        self, organization_id_or_slug: str, dashboard_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Edit an Organization's Custom Dashboard.

        `PUT /organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_dashboard(self, organization_id_or_slug: str, dashboard_id: int) -> Any:
        """Delete an Organization's Custom Dashboard.

        `DELETE /organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_dashboard_revisions(
        self,
        organization_id_or_slug: str,
        dashboard_id: int,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List a Custom Dashboard's Revisions.

        `GET /organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/revisions/`
        """
        raise NotImplementedError

    @capability()
    def restore_organization_dashboard_revision(
        self, organization_id_or_slug: str, dashboard_id: int, revision_id: int
    ) -> Any:
        """Restore a Custom Dashboard Revision.

        `POST /organizations/{organization_id_or_slug}/dashboards/{dashboard_id}/revisions/{revision_id}/restore/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_detectors(
        self,
        organization_id_or_slug: str,
        project: list[int | str] | None = None,
        query: str | None = None,
        sort_by: str | None = None,
        id: list[int] | None = None,
        type: list[str] | None = None,
        enabled: bool | None = None,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """Fetch an Organization's Monitors.

        `GET /organizations/{organization_id_or_slug}/detectors/`
        """
        raise NotImplementedError

    @capability()
    def update_organization_detectors(
        self,
        organization_id_or_slug: str,
        body: dict[str, Any],
        project: list[int | str] | None = None,
        query: str | None = None,
        id: list[int] | None = None,
    ) -> Any:
        """Mutate an Organization's Monitors.

        `PUT /organizations/{organization_id_or_slug}/detectors/`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def delete_organization_detectors(
        self,
        organization_id_or_slug: str,
        project: list[int | str] | None = None,
        query: str | None = None,
        sort_by: str | None = None,
        id: list[int] | None = None,
    ) -> Any:
        """Bulk Delete Monitors.

        `DELETE /organizations/{organization_id_or_slug}/detectors/`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_detector(self, organization_id_or_slug: str, detector_id: int) -> Any:
        """Fetch a Monitor.

        `GET /organizations/{organization_id_or_slug}/detectors/{detector_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_detector(
        self, organization_id_or_slug: str, detector_id: int, body: dict[str, Any] | None = None
    ) -> Any:
        """Update a Monitor by ID.

        `PUT /organizations/{organization_id_or_slug}/detectors/{detector_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_detector(self, organization_id_or_slug: str, detector_id: int) -> Any:
        """Delete a Monitor.

        `DELETE /organizations/{organization_id_or_slug}/detectors/{detector_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_discover_saved_queries(
        self,
        organization_id_or_slug: str,
        per_page: int | None = None,
        cursor: str | None = None,
        query: str | None = None,
        sort_by: str | None = None,
    ) -> Any:
        """List an Organization's Discover Saved Queries.

        `GET /organizations/{organization_id_or_slug}/discover/saved/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_discover_saved_query(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a New Saved Query.

        `POST /organizations/{organization_id_or_slug}/discover/saved/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_discover_saved_query(
        self, organization_id_or_slug: str, query_id: int
    ) -> Any:
        """Retrieve an Organization's Discover Saved Query.

        `GET /organizations/{organization_id_or_slug}/discover/saved/{query_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_discover_saved_query(
        self, organization_id_or_slug: str, query_id: int, body: dict[str, Any]
    ) -> Any:
        """Edit an Organization's Discover Saved Query.

        `PUT /organizations/{organization_id_or_slug}/discover/saved/{query_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_discover_saved_query(
        self, organization_id_or_slug: str, query_id: int
    ) -> Any:
        """Delete an Organization's Discover Saved Query.

        `DELETE /organizations/{organization_id_or_slug}/discover/saved/{query_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def resolve_organization_dsn(self, organization_id_or_slug: str, dsn: str) -> Any:
        """Resolve a DSN to Its Project.

        `GET /organizations/{organization_id_or_slug}/dsn-lookup/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_environments(
        self, organization_id_or_slug: str, visibility: str | None = None
    ) -> Any:
        """List an Organization's Environments.

        `GET /organizations/{organization_id_or_slug}/environments/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def resolve_organization_event_id(self, organization_id_or_slug: str, event_id: str) -> Any:
        """Resolve an Event ID.

        `GET /organizations/{organization_id_or_slug}/eventids/{event_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_events(
        self,
        organization_id_or_slug: str,
        field: list[str],
        dataset: str,
        end: str | None = None,
        environment: list[str] | None = None,
        referrer: str | None = None,
        project: list[int | str] | None = None,
        start: str | None = None,
        stats_period: str | None = None,
        per_page: int | None = None,
        query: str | None = None,
        sort: str | None = None,
        allow_aggregate_conditions: bool | None = None,
        cursor: str | None = None,
    ) -> Any:
        """Query Explore Events in Table Format.

        `GET /organizations/{organization_id_or_slug}/events/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_events_dropped(
        self,
        organization_id_or_slug: str,
        dataset: str,
        end: str | None = None,
        environment: list[str] | None = None,
        project: list[int | str] | None = None,
        start: str | None = None,
        stats_period: str | None = None,
        interval: int | str | None = None,
        outcome: str | None = None,
        reason: str | None = None,
    ) -> Any:
        """Query Dropped and Accepted Events/Stats by Outcome and Reason.

        `GET /organizations/{organization_id_or_slug}/events-dropped/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_events_timeseries(
        self,
        organization_id_or_slug: str,
        dataset: str,
        end: str | None = None,
        environment: list[str] | None = None,
        project: list[int | str] | None = None,
        start: str | None = None,
        stats_period: str | None = None,
        top_events: int | None = None,
        comparison_delta: int | None = None,
        interval: int | str | None = None,
        sort: str | None = None,
        group_by: list[str] | None = None,
        y_axis: list[str] | None = None,
        transformations_0: list[str] | None = None,
        query: str | None = None,
        disable_aggregate_extrapolation: str | None = None,
        prevent_metric_aggregates: str | None = None,
        exclude_other: str | None = None,
    ) -> Any:
        """Query Explore Events in Timeseries Format.

        `GET /organizations/{organization_id_or_slug}/events-timeseries/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_external_user(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create an External User.

        `POST /organizations/{organization_id_or_slug}/external-users/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_external_user(
        self, organization_id_or_slug: str, external_user_id: int, body: dict[str, Any]
    ) -> Any:
        """Update an External User.

        `PUT /organizations/{organization_id_or_slug}/external-users/{external_user_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_external_user(
        self, organization_id_or_slug: str, external_user_id: int
    ) -> Any:
        """Delete an External User.

        `DELETE /organizations/{organization_id_or_slug}/external-users/{external_user_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_flag_logs(
        self,
        organization_id_or_slug: str,
        start: str | None = None,
        end: str | None = None,
        stats_period: str | None = None,
        stats_period_start: str | None = None,
        stats_period_end: str | None = None,
        flag: list[str] | None = None,
        provider: list[str] | None = None,
        sort: str | None = None,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List an Organization's Flag Logs.

        `GET /organizations/{organization_id_or_slug}/flags/logs/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_organization_flag_log(self, organization_id_or_slug: str, flag_log_id: int) -> Any:
        """Retrieve an Organization's Flag Log.

        `GET /organizations/{organization_id_or_slug}/flags/logs/{flag_log_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_forwarding(self, organization_id_or_slug: str) -> Any:
        """Retrieve Data Forwarders for an Organization.

        `GET /organizations/{organization_id_or_slug}/forwarding/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_forwarding(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a Data Forwarder for an Organization.

        `POST /organizations/{organization_id_or_slug}/forwarding/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_forwarding(
        self, organization_id_or_slug: str, data_forwarder_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a Data Forwarder for an Organization.

        `PUT /organizations/{organization_id_or_slug}/forwarding/{data_forwarder_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_forwarding(
        self, organization_id_or_slug: str, data_forwarder_id: int
    ) -> Any:
        """Delete a Data Forwarder for an Organization.

        `DELETE /organizations/{organization_id_or_slug}/forwarding/{data_forwarder_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_issue_views(
        self,
        organization_id_or_slug: str,
        created_by: str | None = None,
        sort: list[str] | None = None,
        query: str | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List Issue Views.

        `GET /organizations/{organization_id_or_slug}/group-search-views/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_issue_view(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create an Issue View.

        `POST /organizations/{organization_id_or_slug}/group-search-views/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_integrations(
        self,
        organization_id_or_slug: str,
        provider_key: str | None = None,
        features: list[str] | None = None,
        include_config: bool | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List an Organization's Available Integrations.

        `GET /organizations/{organization_id_or_slug}/integrations/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_integration(
        self, organization_id_or_slug: str, integration_id: str
    ) -> Any:
        """Retrieve an Integration for an Organization.

        `GET /organizations/{organization_id_or_slug}/integrations/{integration_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_integration(
        self, organization_id_or_slug: str, integration_id: str
    ) -> Any:
        """Delete an Integration for an Organization.

        `DELETE /organizations/{organization_id_or_slug}/integrations/{integration_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def validate_organization_integration_channel(
        self, organization_id_or_slug: str, integration_id: str, channel: str
    ) -> Any:
        """Validate a Messaging Channel for an Integration.

        `GET /organizations/{organization_id_or_slug}/integrations/{integration_id}/channel-validate/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_integration_channels(
        self, organization_id_or_slug: str, integration_id: str
    ) -> Any:
        """List Messaging Channels for an Integration.

        `GET /organizations/{organization_id_or_slug}/integrations/{integration_id}/channels/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_integration_repositories(
        self,
        organization_id_or_slug: str,
        integration_id: str,
        search: str | None = None,
        installable_only: bool | None = None,
        accessible_only: bool | None = None,
    ) -> Any:
        """List Repositories Available to an Integration.

        `GET /organizations/{organization_id_or_slug}/integrations/{integration_id}/repos/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_issues(
        self,
        organization_id_or_slug: str,
        environment: list[str] | None = None,
        project: list[int | str] | None = None,
        stats_period: str | None = None,
        stats_period_start: str | None = None,
        stats_period_end: str | None = None,
        start: str | None = None,
        end: str | None = None,
        group_stats_period: str | None = None,
        short_id_lookup: str | None = None,
        query: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
        expand: list[str] | None = None,
        collapse: list[str] | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List an Organization's Issues.

        `GET /organizations/{organization_id_or_slug}/issues/`
        """
        raise NotImplementedError

    @capability()
    def update_organization_issues(
        self,
        organization_id_or_slug: str,
        environment: list[str] | None = None,
        project: list[int | str] | None = None,
        id: list[int] | None = None,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        query: str | None = None,
        sort: str | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Bulk Mutate an Organization's Issues.

        `PUT /organizations/{organization_id_or_slug}/issues/`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def delete_organization_issues(
        self,
        organization_id_or_slug: str,
        environment: list[str] | None = None,
        project: list[int | str] | None = None,
        id: list[int] | None = None,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        query: str | None = None,
        sort: str | None = None,
    ) -> Any:
        """Bulk Remove an Organization's Issues.

        `DELETE /organizations/{organization_id_or_slug}/issues/`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_members(
        self, organization_id_or_slug: str, query: str | None = None, cursor: str | None = None
    ) -> Any:
        """List an Organization's Members.

        `GET /organizations/{organization_id_or_slug}/members/`
        """
        raise NotImplementedError

    @capability()
    def add_organization_member(self, organization_id_or_slug: str, body: dict[str, Any]) -> Any:
        """Add a Member to an Organization.

        `POST /organizations/{organization_id_or_slug}/members/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_member(self, organization_id_or_slug: str, member_id: str) -> Any:
        """Retrieve an Organization Member.

        `GET /organizations/{organization_id_or_slug}/members/{member_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_member(
        self, organization_id_or_slug: str, member_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an Organization Member's Roles.

        `PUT /organizations/{organization_id_or_slug}/members/{member_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_member(self, organization_id_or_slug: str, member_id: str) -> Any:
        """Delete an Organization Member.

        `DELETE /organizations/{organization_id_or_slug}/members/{member_id}/`
        """
        raise NotImplementedError

    @capability()
    def add_organization_member_team(
        self, organization_id_or_slug: str, member_id: str, team_id_or_slug: str
    ) -> Any:
        """Add an Organization Member to a Team.

        `POST /organizations/{organization_id_or_slug}/members/{member_id}/teams/{team_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_member_team(
        self,
        organization_id_or_slug: str,
        member_id: str,
        team_id_or_slug: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Update an Organization Member's Team Role.

        `PUT /organizations/{organization_id_or_slug}/members/{member_id}/teams/{team_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_member_team(
        self, organization_id_or_slug: str, member_id: str, team_id_or_slug: str
    ) -> Any:
        """Delete an Organization Member from a Team.

        `DELETE /organizations/{organization_id_or_slug}/members/{member_id}/teams/{team_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_monitors(
        self,
        organization_id_or_slug: str,
        project: list[int | str] | None = None,
        environment: list[str] | None = None,
        owner: str | None = None,
        cursor: str | None = None,
    ) -> Any:
        """Retrieve Monitors for an Organization.

        `GET /organizations/{organization_id_or_slug}/monitors/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_monitor(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a Monitor.

        `POST /organizations/{organization_id_or_slug}/monitors/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_monitor(
        self,
        organization_id_or_slug: str,
        monitor_id_or_slug: str,
        environment: list[str] | None = None,
    ) -> Any:
        """Retrieve a Monitor.

        `GET /organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_monitor(
        self, organization_id_or_slug: str, monitor_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Update a Monitor.

        `PUT /organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_monitor(
        self,
        organization_id_or_slug: str,
        monitor_id_or_slug: str,
        environment: list[str] | None = None,
    ) -> Any:
        """Delete a Monitor or Monitor Environments.

        `DELETE /organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_monitor_checkins(
        self, organization_id_or_slug: str, monitor_id_or_slug: str, cursor: str | None = None
    ) -> Any:
        """Retrieve Check-Ins for a Monitor.

        `GET /organizations/{organization_id_or_slug}/monitors/{monitor_id_or_slug}/checkins/`
        """
        raise NotImplementedError

    @capability()
    def create_a_notebook(self, organization_id_or_slug: str, body: dict[str, Any]) -> Any:
        """Create a notebook.

        `POST /organizations/{organization_id_or_slug}/notebooks/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_a_notebook(self, organization_id_or_slug: str, notebook_id: str) -> Any:
        """Retrieve a notebook.

        `GET /organizations/{organization_id_or_slug}/notebooks/{notebook_id}/`
        """
        raise NotImplementedError

    @capability()
    def create_a_notebook_block(
        self, organization_id_or_slug: str, notebook_id: str, body: dict[str, Any]
    ) -> Any:
        """Create a notebook block.

        `POST /organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_a_notebook_block(
        self, organization_id_or_slug: str, notebook_id: str, block_id: str, body: dict[str, Any]
    ) -> Any:
        """Update a notebook block.

        `PUT /organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/{block_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_a_notebook_block(
        self, organization_id_or_slug: str, notebook_id: str, block_id: str, body: dict[str, Any]
    ) -> Any:
        """Delete a notebook block.

        `DELETE /organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/{block_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def reorder_notebook_blocks(
        self, organization_id_or_slug: str, notebook_id: str, body: dict[str, Any]
    ) -> Any:
        """Reorder notebook blocks.

        `PUT /organizations/{organization_id_or_slug}/notebooks/{notebook_id}/blocks/order/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_notifications_actions(
        self,
        organization_id_or_slug: str,
        project: list[int | str] | None = None,
        project_id_or_slug: list[str] | None = None,
        trigger_type: str | None = None,
    ) -> Any:
        """List Spike Protection Notifications.

        `GET /organizations/{organization_id_or_slug}/notifications/actions/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_notifications_action(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a Spike Protection Notification Action.

        `POST /organizations/{organization_id_or_slug}/notifications/actions/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_notifications_action(
        self, organization_id_or_slug: str, action_id: int
    ) -> Any:
        """Retrieve a Spike Protection Notification Action.

        `GET /organizations/{organization_id_or_slug}/notifications/actions/{action_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_notifications_action(
        self, organization_id_or_slug: str, action_id: int, body: dict[str, Any]
    ) -> Any:
        """Update a Spike Protection Notification Action.

        `PUT /organizations/{organization_id_or_slug}/notifications/actions/{action_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_notifications_action(
        self, organization_id_or_slug: str, action_id: int
    ) -> Any:
        """Delete a Spike Protection Notification Action.

        `DELETE /organizations/{organization_id_or_slug}/notifications/actions/{action_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_auth_tokens(self, organization_id_or_slug: str) -> Any:
        """List an Organization's Org Auth Tokens.

        `GET /organizations/{organization_id_or_slug}/org-auth-tokens/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_auth_token(
        self, organization_id_or_slug: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create an Org Auth Token.

        `POST /organizations/{organization_id_or_slug}/org-auth-tokens/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_auth_token(self, organization_id_or_slug: str, token_id: int) -> Any:
        """Revoke an Org Auth Token.

        `DELETE /organizations/{organization_id_or_slug}/org-auth-tokens/{token_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_preprod_artifact_install_details(
        self, organization_id_or_slug: str, artifact_id: str
    ) -> Any:
        """Retrieve install info for a given artifact.

        `GET /organizations/{organization_id_or_slug}/preprodartifacts/{artifact_id}/install-details/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_preprod_artifact_size_analysis(
        self, organization_id_or_slug: str, artifact_id: str, base_artifact_id: str | None = None
    ) -> Any:
        """Retrieve Size Analysis results for a given artifact.

        `GET /organizations/{organization_id_or_slug}/preprodartifacts/{artifact_id}/size-analysis/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_preprod_artifact_snapshot(
        self, organization_id_or_slug: str, snapshot_id: str, compact_metadata: str | None = None
    ) -> Any:
        """Retrieve Snapshot details.

        `GET /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_preprod_artifact_snapshot(
        self, organization_id_or_slug: str, snapshot_id: str
    ) -> Any:
        """Delete a Snapshot.

        `DELETE /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_preprod_snapshot_archive_status(
        self, organization_id_or_slug: str, snapshot_id: str
    ) -> Any:
        """Retrieve a Snapshot Archive's Status.

        `GET /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/archive/`
        """
        raise NotImplementedError

    @capability()
    def start_organization_preprod_snapshot_archive(
        self, organization_id_or_slug: str, snapshot_id: str
    ) -> Any:
        """Build a Snapshot Archive.

        `POST /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/archive/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_preprod_artifact_snapshot_image(
        self, organization_id_or_slug: str, snapshot_id: str, image_identifier: str
    ) -> Any:
        """Retrieve Snapshot image detail.

        `GET /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/{snapshot_id}/images/{image_identifier}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_preprod_artifact_snapshot_latest_base(
        self,
        organization_id_or_slug: str,
        app_id: str,
        branch: str | None = None,
        project: int | str | None = None,
        compact_metadata: str | None = None,
    ) -> Any:
        """Retrieve latest base Snapshot.

        `GET /organizations/{organization_id_or_slug}/preprodartifacts/snapshots/latest-base/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_profiling_chunks(
        self,
        organization_id_or_slug: str,
        project: str,
        profiler_id: str,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
    ) -> Any:
        """Retrieve Profile Chunks for an Organization.

        `GET /organizations/{organization_id_or_slug}/profiling/chunks/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_profiling_flamegraph(
        self,
        organization_id_or_slug: str,
        project: list[int | str] | None = None,
        environment: list[str] | None = None,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        fingerprint: int | None = None,
        data_source: str | None = None,
        query: str | None = None,
        expand: list[str] | None = None,
    ) -> Any:
        """Retrieve a Flamegraph for an Organization.

        `GET /organizations/{organization_id_or_slug}/profiling/flamegraph/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_project_keys(
        self,
        organization_id_or_slug: str,
        cursor: str | None = None,
        team: str | None = None,
        status: str | None = None,
    ) -> Any:
        """List an Organization's Client Keys.

        `GET /organizations/{organization_id_or_slug}/project-keys/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_projects(
        self,
        organization_id_or_slug: str,
        cursor: str | None = None,
        per_page: int | None = None,
        query: str | None = None,
    ) -> Any:
        """List an Organization's Projects.

        `GET /organizations/{organization_id_or_slug}/projects/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_project(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a Project for an Organization.

        `POST /organizations/{organization_id_or_slug}/projects/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_project_detector(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a Monitor for a Project.

        `POST /organizations/{organization_id_or_slug}/projects/{project_id_or_slug}/detectors/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_relay_usage(self, organization_id_or_slug: str) -> Any:
        """List an Organization's trusted Relays.

        `GET /organizations/{organization_id_or_slug}/relay_usage/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_release_threshold_statuses(
        self,
        organization_id_or_slug: str,
        start: str,
        end: str,
        environment: list[str] | None = None,
        project_slug: list[str] | None = None,
        release: list[str] | None = None,
        project: list[int | str] | None = None,
    ) -> Any:
        """Retrieve Statuses of Release Thresholds (Alpha).

        `GET /organizations/{organization_id_or_slug}/release-threshold-statuses/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_releases(
        self,
        organization_id_or_slug: str,
        project: list[int | str] | None = None,
        environment: list[str] | None = None,
        query: str | None = None,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List an Organization's Releases.

        `GET /organizations/{organization_id_or_slug}/releases/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_release(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a New Release for an Organization.

        `POST /organizations/{organization_id_or_slug}/releases/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_release(
        self,
        organization_id_or_slug: str,
        version: str,
        project_id: str | None = None,
        project: int | str | None = None,
        health: bool | None = None,
        adoption_stages: bool | None = None,
        summary_stats_period: str | None = None,
        health_stats_period: str | None = None,
        sort: str | None = None,
        status: str | None = None,
        query: str | None = None,
    ) -> Any:
        """Retrieve an Organization's Release.

        `GET /organizations/{organization_id_or_slug}/releases/{version}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_release(
        self, organization_id_or_slug: str, version: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an Organization's Release.

        `PUT /organizations/{organization_id_or_slug}/releases/{version}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_release(self, organization_id_or_slug: str, version: str) -> Any:
        """Delete an Organization's Release.

        `DELETE /organizations/{organization_id_or_slug}/releases/{version}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_release_commits(
        self, organization_id_or_slug: str, version: str, cursor: str | None = None
    ) -> Any:
        """List an Organization Release's Commits.

        `GET /organizations/{organization_id_or_slug}/releases/{version}/commits/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_release_deploys(
        self, organization_id_or_slug: str, version: str, cursor: str | None = None
    ) -> Any:
        """List a Release's Deploys.

        `GET /organizations/{organization_id_or_slug}/releases/{version}/deploys/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_release_deploy(
        self, organization_id_or_slug: str, version: str, body: dict[str, Any]
    ) -> Any:
        """Create a Deploy.

        `POST /organizations/{organization_id_or_slug}/releases/{version}/deploys/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_release_files(
        self,
        organization_id_or_slug: str,
        version: str,
        query: list[str] | None = None,
        checksum: list[str] | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List an Organization's Release Files.

        `GET /organizations/{organization_id_or_slug}/releases/{version}/files/`
        """
        raise NotImplementedError

    @capability()
    def upload_organization_release_file(
        self, organization_id_or_slug: str, version: str, body: dict[str, Any]
    ) -> Any:
        """Upload a New Organization Release File.

        `POST /organizations/{organization_id_or_slug}/releases/{version}/files/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_release_file(
        self, organization_id_or_slug: str, version: str, file_id: str, download: str | None = None
    ) -> Any:
        """Retrieve an Organization Release's File.

        `GET /organizations/{organization_id_or_slug}/releases/{version}/files/{file_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_release_file(
        self, organization_id_or_slug: str, version: str, file_id: str, body: dict[str, Any]
    ) -> Any:
        """Update an Organization Release File.

        `PUT /organizations/{organization_id_or_slug}/releases/{version}/files/{file_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_release_file(
        self, organization_id_or_slug: str, version: str, file_id: str
    ) -> Any:
        """Delete an Organization Release's File.

        `DELETE /organizations/{organization_id_or_slug}/releases/{version}/files/{file_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_previous_release_with_commits(
        self, organization_id_or_slug: str, version: str, project: list[int | str] | None = None
    ) -> Any:
        """Retrieve an Organization's Previous Release with Commits.

        `GET /organizations/{organization_id_or_slug}/releases/{version}/previous-with-commits/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_replay_count(
        self,
        organization_id_or_slug: str,
        query: str,
        data_source: str,
        environment: list[str] | None = None,
        start: str | None = None,
        end: str | None = None,
        stats_period: str | None = None,
        project: list[int | str] | None = None,
        project_id_or_slug: list[str] | None = None,
        return_ids: bool | None = None,
    ) -> Any:
        """Retrieve a Count of Replays for a Given Issue or Transaction.

        `GET /organizations/{organization_id_or_slug}/replay-count/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_replay_selectors(
        self,
        organization_id_or_slug: str,
        environment: list[str] | None = None,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        project: list[int | str] | None = None,
        project_slug: list[str] | None = None,
        sort: str | None = None,
        sort_by: str | None = None,
        order_by: str | None = None,
        cursor: str | None = None,
        per_page: int | None = None,
        query: str | None = None,
    ) -> Any:
        """List an Organization's Selectors.

        `GET /organizations/{organization_id_or_slug}/replay-selectors/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_replays(
        self,
        organization_id_or_slug: str,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        field: list[str] | None = None,
        project: list[int | str] | None = None,
        project_slug: list[str] | None = None,
        environment: list[str] | None = None,
        sort: str | None = None,
        sort_by: str | None = None,
        order_by: str | None = None,
        query: str | None = None,
        query_referrer: str | None = None,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List an Organization's Replays.

        `GET /organizations/{organization_id_or_slug}/replays/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_replay(
        self,
        organization_id_or_slug: str,
        replay_id: str,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        field: list[str] | None = None,
        project: list[int | str] | None = None,
        project_slug: list[str] | None = None,
        environment: list[str] | None = None,
        sort: str | None = None,
        sort_by: str | None = None,
        order_by: str | None = None,
        query: str | None = None,
        query_referrer: str | None = None,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """Retrieve a Replay Instance.

        `GET /organizations/{organization_id_or_slug}/replays/{replay_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_repos(
        self,
        organization_id_or_slug: str,
        query: str | None = None,
        status: str | None = None,
        integration_id: str | None = None,
        expand: list[str] | None = None,
        cursor: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List an Organization's Repositories.

        `GET /organizations/{organization_id_or_slug}/repos/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_repo_commits(
        self, organization_id_or_slug: str, repo_id: str, cursor: str | None = None
    ) -> Any:
        """List a Repository's Commits.

        `GET /organizations/{organization_id_or_slug}/repos/{repo_id}/commits/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_repository_settings(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Update Settings for Organization Repositories.

        `PUT /organizations/{organization_id_or_slug}/repos/settings/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_scim_v2_groups(
        self,
        organization_id_or_slug: str,
        start_index: int | None = None,
        count: int | None = None,
        filter: str | None = None,
        excluded_attributes: list[str] | None = None,
    ) -> Any:
        """List an Organization's Paginated Teams.

        `GET /organizations/{organization_id_or_slug}/scim/v2/Groups`
        """
        raise NotImplementedError

    @capability()
    def provision_organization_scim_v2_group(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Provision a New Team.

        `POST /organizations/{organization_id_or_slug}/scim/v2/Groups`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_scim_v2_group(
        self, organization_id_or_slug: str, team_id_or_slug: str
    ) -> Any:
        """Query an Individual Team.

        `GET /organizations/{organization_id_or_slug}/scim/v2/Groups/{team_id_or_slug}`
        """
        raise NotImplementedError

    @capability()
    def update_organization_scim_v2_group(
        self, organization_id_or_slug: str, team_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Update a Team's Attributes.

        `PATCH /organizations/{organization_id_or_slug}/scim/v2/Groups/{team_id_or_slug}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_scim_v2_group(
        self, organization_id_or_slug: str, team_id_or_slug: str
    ) -> Any:
        """Delete an Individual Team.

        `DELETE /organizations/{organization_id_or_slug}/scim/v2/Groups/{team_id_or_slug}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_scim_v2_resource_types(self, organization_id_or_slug: str) -> Any:
        """List the SCIM Resource Types.

        `GET /organizations/{organization_id_or_slug}/scim/v2/ResourceTypes`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_scim_v2_resource_type(
        self, organization_id_or_slug: str, resource_type_name: str
    ) -> Any:
        """Query an Individual SCIM Resource Type.

        `GET /organizations/{organization_id_or_slug}/scim/v2/ResourceTypes/{resource_type_name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_scim_v2_schema(self, organization_id_or_slug: str, schema_uri: str) -> Any:
        """Query an Individual SCIM Schema.

        `GET /organizations/{organization_id_or_slug}/scim/v2/Schemas/{schema_uri}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_scim_v2_service_provider_config(self, organization_id_or_slug: str) -> Any:
        """Retrieve the SCIM Service Provider Configuration.

        `GET /organizations/{organization_id_or_slug}/scim/v2/ServiceProviderConfig`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_scim_v2_users(
        self,
        organization_id_or_slug: str,
        start_index: int | None = None,
        count: int | None = None,
        filter: str | None = None,
        excluded_attributes: list[str] | None = None,
    ) -> Any:
        """List an Organization's SCIM Members.

        `GET /organizations/{organization_id_or_slug}/scim/v2/Users`
        """
        raise NotImplementedError

    @capability()
    def provision_organization_scim_v2_user(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Provision a New Organization Member.

        `POST /organizations/{organization_id_or_slug}/scim/v2/Users`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_scim_v2_user(self, organization_id_or_slug: str, member_id: str) -> Any:
        """Query an Individual Organization Member.

        `GET /organizations/{organization_id_or_slug}/scim/v2/Users/{member_id}`
        """
        raise NotImplementedError

    @capability()
    def update_organization_scim_v2_user(
        self, organization_id_or_slug: str, member_id: str, body: dict[str, Any]
    ) -> Any:
        """Update an Organization Member's Attributes.

        `PATCH /organizations/{organization_id_or_slug}/scim/v2/Users/{member_id}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_scim_v2_user(self, organization_id_or_slug: str, member_id: str) -> Any:
        """Delete an Organization Member via SCIM.

        `DELETE /organizations/{organization_id_or_slug}/scim/v2/Users/{member_id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_sentry_app_components(
        self, organization_id_or_slug: str, cursor: str | None = None, filter: str | None = None
    ) -> Any:
        """List an Organization's Installed Sentry App Components.

        `GET /organizations/{organization_id_or_slug}/sentry-app-components/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_sentry_apps(self, organization_id_or_slug: str) -> Any:
        """Retrieve the custom integrations created by an organization.

        `GET /organizations/{organization_id_or_slug}/sentry-apps/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_sessions(
        self,
        organization_id_or_slug: str,
        field: list[str],
        start: str | None = None,
        end: str | None = None,
        environment: list[str] | None = None,
        stats_period: str | None = None,
        project: list[int | str] | None = None,
        per_page: int | None = None,
        interval: str | None = None,
        group_by: list[str] | None = None,
        order_by: str | None = None,
        include_totals: int | None = None,
        include_series: int | None = None,
        query: str | None = None,
    ) -> Any:
        """Retrieve Release Health Session Statistics.

        `GET /organizations/{organization_id_or_slug}/sessions/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def resolve_organization_short_id(
        self, organization_id_or_slug: str, issue_id: str, collapse: list[str] | None = None
    ) -> Any:
        """Resolve a Short ID.

        `GET /organizations/{organization_id_or_slug}/shortids/{issue_id}/`
        """
        raise NotImplementedError

    @capability()
    def star_organization_service_span(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Star a Service Span.

        `POST /organizations/{organization_id_or_slug}/starred-service-spans/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def unstar_organization_service_span(
        self, organization_id_or_slug: str, service_span: str, project_id: int
    ) -> Any:
        """Unstar a Service Span.

        `DELETE /organizations/{organization_id_or_slug}/starred-service-spans/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_stats_summary(
        self,
        organization_id_or_slug: str,
        field: str,
        stats_period: str | None = None,
        interval: str | None = None,
        start: str | None = None,
        end: str | None = None,
        project: list[Any] | None = None,
        category: str | None = None,
        outcome: str | None = None,
        reason: str | None = None,
        download: bool | None = None,
    ) -> Any:
        """Retrieve an Organization's Events Count by Project.

        `GET /organizations/{organization_id_or_slug}/stats-summary/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_stats_v2(
        self,
        organization_id_or_slug: str,
        group_by: list[str],
        field: str,
        stats_period: str | None = None,
        interval: str | None = None,
        start: str | None = None,
        end: str | None = None,
        project: list[Any] | None = None,
        category: str | None = None,
        outcome: str | None = None,
        reason: str | None = None,
    ) -> Any:
        """Retrieve Event Counts for an Organization (v2).

        `GET /organizations/{organization_id_or_slug}/stats_v2/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_tags(
        self,
        organization_id_or_slug: str,
        project: list[int | str] | None = None,
        environment: list[str] | None = None,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        dataset: str | None = None,
        use_cache: str | None = None,
        use_flags_backend: str | None = None,
    ) -> Any:
        """List an Organization's Tags.

        `GET /organizations/{organization_id_or_slug}/tags/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_teams(
        self,
        organization_id_or_slug: str,
        detailed: str | None = None,
        cursor: str | None = None,
        per_page: int | None = None,
        query: str | None = None,
    ) -> Any:
        """List an Organization's Teams.

        `GET /organizations/{organization_id_or_slug}/teams/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_team(
        self, organization_id_or_slug: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Create a New Team.

        `POST /organizations/{organization_id_or_slug}/teams/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_trace_item_attributes(
        self,
        organization_id_or_slug: str,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        environment: list[str] | None = None,
        project: list[int | str] | None = None,
        dataset: str | None = None,
        item_type: str | None = None,
        attribute_type: list[str] | None = None,
        substring_match: str | None = None,
        query: str | None = None,
        expand: list[str] | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List Trace Item Attributes.

        `GET /organizations/{organization_id_or_slug}/trace-items/attributes/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_trace_metrics(
        self,
        organization_id_or_slug: str,
        project: list[int | str] | None = None,
        environment: list[str] | None = None,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        query: str | None = None,
        sort: str | None = None,
        expand: list[str] | None = None,
        context_only: bool | None = None,
    ) -> Any:
        """List an Organization's Trace Metrics.

        `GET /organizations/{organization_id_or_slug}/trace-items/metrics/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_trace_item_statistics(
        self,
        organization_id_or_slug: str,
        stats_type: list[str],
        project: list[int | str] | None = None,
        environment: list[str] | None = None,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        query: str | None = None,
        substring_match: str | None = None,
        trace_items_limit: int | None = None,
        item_type: str | None = None,
        cursor: str | None = None,
    ) -> Any:
        """Retrieve trace item statistics.

        `GET /organizations/{organization_id_or_slug}/trace-items/stats/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_trace_logs(
        self,
        organization_id_or_slug: str,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        trace_id: list[str] | None = None,
        replay_id: str | None = None,
        query: str | None = None,
        sort: list[str] | None = None,
        timestamp: str | None = None,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List Logs for Traces or a Replay.

        `GET /organizations/{organization_id_or_slug}/trace-logs/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_trace_meta(
        self,
        organization_id_or_slug: str,
        trace_id: str,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        timestamp: str | None = None,
        include_uptime: str | None = None,
    ) -> Any:
        """Retrieve Trace Metadata.

        `GET /organizations/{organization_id_or_slug}/trace-meta/{trace_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_trace(
        self,
        organization_id_or_slug: str,
        trace_id: str,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
        referrer: str | None = None,
        timestamp: str | None = None,
        error_id: str | None = None,
        additional_attributes: list[str] | None = None,
        include_uptime: str | None = None,
    ) -> Any:
        """Retrieve a Trace.

        `GET /organizations/{organization_id_or_slug}/trace/{trace_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_user_teams(self, organization_id_or_slug: str) -> Any:
        """List a User's Teams for an Organization.

        `GET /organizations/{organization_id_or_slug}/user-teams/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_workflows(
        self,
        organization_id_or_slug: str,
        sort_by: str | None = None,
        query: str | None = None,
        id: list[int] | None = None,
        detector: list[int] | None = None,
        type: list[str] | None = None,
        project: list[int | str] | None = None,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """Fetch Alerts.

        `GET /organizations/{organization_id_or_slug}/workflows/`
        """
        raise NotImplementedError

    @capability()
    def create_organization_workflow(
        self, organization_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create an Alert for an Organization.

        `POST /organizations/{organization_id_or_slug}/workflows/`
        """
        raise NotImplementedError

    @capability()
    def update_organization_workflows(
        self,
        organization_id_or_slug: str,
        body: dict[str, Any],
        query: str | None = None,
        id: list[int] | None = None,
        project: list[int | str] | None = None,
    ) -> Any:
        """Mutate an Organization's Alerts.

        `PUT /organizations/{organization_id_or_slug}/workflows/`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def delete_organization_workflows(
        self,
        organization_id_or_slug: str,
        query: str | None = None,
        id: list[int] | None = None,
        project: list[int | str] | None = None,
    ) -> Any:
        """Bulk Delete Alerts.

        `DELETE /organizations/{organization_id_or_slug}/workflows/`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_workflow(self, organization_id_or_slug: str, workflow_id: int) -> Any:
        """Fetch an Alert.

        `GET /organizations/{organization_id_or_slug}/workflows/{workflow_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_workflow(
        self, organization_id_or_slug: str, workflow_id: int, body: dict[str, Any]
    ) -> Any:
        """Update an Alert by ID.

        `PUT /organizations/{organization_id_or_slug}/workflows/{workflow_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_workflow(self, organization_id_or_slug: str, workflow_id: int) -> Any:
        """Delete an Alert.

        `DELETE /organizations/{organization_id_or_slug}/workflows/{workflow_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project(self, organization_id_or_slug: str, project_id_or_slug: str) -> Any:
        """Retrieve a Project.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Update a Project.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project(self, organization_id_or_slug: str, project_id_or_slug: str) -> Any:
        """Delete a Project.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_stack_code_mapping_prefixes(
        self, organization_id_or_slug: str, project_id_or_slug: str
    ) -> Any:
        """List Stack Trace Directory Prefixes for Code Mapping Autocomplete.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/code-mapping-prefixes/stack/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_code_owners(
        self, organization_id_or_slug: str, project_id_or_slug: str, expand: list[str] | None = None
    ) -> Any:
        """List a Project's CODEOWNERS Configurations.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/`
        """
        raise NotImplementedError

    @capability()
    def create_project_code_owners(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a CODEOWNERS Configuration for a Project.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_project_code_owners(
        self, organization_id_or_slug: str, project_id_or_slug: str, codeowners_id: str
    ) -> Any:
        """Retrieve a Project's CODEOWNERS Configuration.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/{codeowners_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_code_owners(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        codeowners_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Update a Project's CODEOWNERS Configuration.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/{codeowners_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_code_owners(
        self, organization_id_or_slug: str, project_id_or_slug: str, codeowners_id: str
    ) -> Any:
        """Delete a Project's CODEOWNERS Configuration.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/codeowners/{codeowners_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_a_project_s_custom_inbound_filters(
        self, organization_id_or_slug: str, project_id_or_slug: str
    ) -> Any:
        """List a project s custom inbound filters.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/`
        """
        raise NotImplementedError

    @capability()
    def create_a_custom_inbound_filter(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a custom inbound filter.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_a_custom_inbound_filter(
        self, organization_id_or_slug: str, project_id_or_slug: str, filter_id: str
    ) -> Any:
        """Retrieve a custom inbound filter.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/{filter_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_a_custom_inbound_filter(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        filter_id: str,
        body: dict[str, Any],
    ) -> Any:
        """Update a custom inbound filter.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/{filter_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_a_custom_inbound_filter(
        self, organization_id_or_slug: str, project_id_or_slug: str, filter_id: str
    ) -> Any:
        """Delete a custom inbound filter.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/custom-inbound-filters/{filter_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_environments(
        self, organization_id_or_slug: str, project_id_or_slug: str, visibility: str | None = None
    ) -> Any:
        """List a Project's Environments.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/environments/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def bulk_update_project_environments(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Bulk update project environments.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/environments/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_environment(
        self, organization_id_or_slug: str, project_id_or_slug: str, environment: str
    ) -> Any:
        """Retrieve a Project Environment.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/environments/{environment}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_environment(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        environment: str,
        body: dict[str, Any],
    ) -> Any:
        """Update a Project Environment.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/environments/{environment}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_events(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        stats_period: str | None = None,
        stats_period_start: str | None = None,
        stats_period_end: str | None = None,
        start: str | None = None,
        end: str | None = None,
        cursor: str | None = None,
        full: bool | None = None,
        sample: bool | None = None,
    ) -> Any:
        """List a Project's Error Events.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/events/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_event(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        event_id: str,
        environment: list[str] | None = None,
        start: str | None = None,
        end: str | None = None,
        stats_period: str | None = None,
        stats_period_start: str | None = None,
        stats_period_end: str | None = None,
        collapse: list[str] | None = None,
    ) -> Any:
        """Retrieve an Event for a Project.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_event_attachments(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        event_id: str,
        query: str | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List an Event's Attachments.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/attachments/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_event_attachment(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        event_id: str,
        attachment_id: str,
        download: str | None = None,
    ) -> Any:
        """Retrieve an Event Attachment.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/attachments/{attachment_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_event_source_map_debug(
        self, organization_id_or_slug: str, project_id_or_slug: str, event_id: str
    ) -> Any:
        """Get Debug Information Related to Source Maps for a Given Event.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/events/{event_id}/source-map-debug/`
        """
        raise NotImplementedError

    @capability()
    def assemble_project_debug_files(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Assemble Debug Information Files.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/files/difs/assemble/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_debug_files(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        query: str | None = None,
        debug_id: str | None = None,
        code_id: str | None = None,
        file_formats: list[str] | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List a Project's Debug Information Files.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/files/dsyms/`
        """
        raise NotImplementedError

    @capability()
    def assemble_project_preprod_artifact(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Assemble a Mobile Build.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/files/preprodartifacts/assemble/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_filters(self, organization_id_or_slug: str, project_id_or_slug: str) -> Any:
        """List a Project's Data Filters.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/filters/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_filter(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        filter_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Update an Inbound Data Filter.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/filters/{filter_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_keys(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        cursor: str | None = None,
        status: str | None = None,
    ) -> Any:
        """List a Project's Client Keys.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/keys/`
        """
        raise NotImplementedError

    @capability()
    def create_project_key(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Create a New Client Key.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/keys/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_key(
        self, organization_id_or_slug: str, project_id_or_slug: str, key_id: str
    ) -> Any:
        """Retrieve a Client Key.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/keys/{key_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_key(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        key_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Update a Client Key.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/keys/{key_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_key(
        self, organization_id_or_slug: str, project_id_or_slug: str, key_id: str
    ) -> Any:
        """Delete a Client Key.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/keys/{key_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_members(self, organization_id_or_slug: str, project_id_or_slug: str) -> Any:
        """List a Project's Organization Members.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/members/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_monitor(
        self, organization_id_or_slug: str, project_id_or_slug: str, monitor_id_or_slug: str
    ) -> Any:
        """Retrieve a Monitor for a Project.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_monitor(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        monitor_id_or_slug: str,
        body: dict[str, Any],
    ) -> Any:
        """Update a Monitor for a Project.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_monitor(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        monitor_id_or_slug: str,
        environment: list[str] | None = None,
    ) -> Any:
        """Delete a Monitor or Monitor Environments for a Project.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_monitor_checkins(
        self, organization_id_or_slug: str, project_id_or_slug: str, monitor_id_or_slug: str
    ) -> Any:
        """Retrieve Check-Ins for a Monitor by Project.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/monitors/{monitor_id_or_slug}/checkins/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_ownership(self, organization_id_or_slug: str, project_id_or_slug: str) -> Any:
        """Retrieve Ownership Configuration for a Project.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/ownership/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_ownership(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Update Ownership Configuration for a Project.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/ownership/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_preprod_size_analysis_status_check_rules(
        self, organization_id_or_slug: str, project_id_or_slug: str
    ) -> Any:
        """Retrieve Size Analysis status check rules for a project.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/size-analysis/status-check-rules/`
        """
        raise NotImplementedError

    @capability()
    def create_project_preprod_size_analysis_skipped_status_check(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a skipped Size Analysis status check.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/size-analysis/status-checks/skip/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_preprod_snapshot_status_check_rules(
        self, organization_id_or_slug: str, project_id_or_slug: str
    ) -> Any:
        """Retrieve Snapshot status check rules for a project.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/snapshots/status-check-rules/`
        """
        raise NotImplementedError

    @capability()
    def create_project_preprod_snapshot_skipped_status_check(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a skipped Snapshot status check.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/preprod/snapshots/status-checks/skip/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_installable_build_latest(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        app_id: str,
        platform: str,
        build_version: str | None = None,
        build_number: int | str | None = None,
        main_binary_identifier: str | None = None,
        build_configuration: str | None = None,
        codesigning_type: str | None = None,
        install_groups: list[str] | None = None,
    ) -> Any:
        """Get the latest installable build for a project.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/preprodartifacts/build-distribution/latest/`
        """
        raise NotImplementedError

    @capability()
    def upload_project_preprod_artifact_snapshot(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Upload a Snapshot.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/preprodartifacts/snapshots/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_profiling_profile(
        self, organization_id_or_slug: str, project_id_or_slug: str, profile_id: str
    ) -> Any:
        """Retrieve a Profile.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/profiling/profiles/{profile_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_releases(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        environment: list[str] | None = None,
        query: str | None = None,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List a Project's Releases.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_release_commits(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        version: str,
        cursor: str | None = None,
    ) -> Any:
        """List a Project Release's Commits.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/commits/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_release_files(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        version: str,
        query: list[str] | None = None,
        checksum: list[str] | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List a Project's Release Files.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/`
        """
        raise NotImplementedError

    @capability()
    def upload_project_release_file(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        version: str,
        body: dict[str, Any],
    ) -> Any:
        """Upload a New Project Release File.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_release_file(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        version: str,
        file_id: str,
        download: str | None = None,
    ) -> Any:
        """Retrieve a Project Release's File.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/{file_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_release_file(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        version: str,
        file_id: str,
        body: dict[str, Any],
    ) -> Any:
        """Update a Project Release File.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/{file_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_release_file(
        self, organization_id_or_slug: str, project_id_or_slug: str, version: str, file_id: str
    ) -> Any:
        """Delete a Project Release's File.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/{version}/files/{file_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_release_setup_completion(
        self, organization_id_or_slug: str, project_id_or_slug: str
    ) -> Any:
        """Retrieve a Project's Release Setup Progress.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/releases/completion/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_replay(
        self, organization_id_or_slug: str, project_id_or_slug: str, replay_id: str
    ) -> Any:
        """Delete a Replay Instance.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_replay_clicks(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        replay_id: str,
        cursor: str | None = None,
        environment: list[str] | None = None,
        per_page: int | None = None,
        query: str | None = None,
    ) -> Any:
        """List Clicked Nodes.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/clicks/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_replay_recording_segments(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        replay_id: str,
        cursor: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List Recording Segments.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/recording-segments/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_replay_recording_segment(
        self, organization_id_or_slug: str, project_id_or_slug: str, replay_id: str, segment_id: int
    ) -> Any:
        """Retrieve a Recording Segment.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/recording-segments/{segment_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_replay_viewed_by(
        self, organization_id_or_slug: str, project_id_or_slug: str, replay_id: str
    ) -> Any:
        """List Users Who Have Viewed a Replay.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/{replay_id}/viewed-by/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_replay_deletion_jobs(
        self, organization_id_or_slug: str, project_id_or_slug: str
    ) -> Any:
        """List Replay Batch-Deletion Jobs.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/jobs/delete/`
        """
        raise NotImplementedError

    @capability()
    def create_project_replay_deletion_job(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create Replay Batch Deletion Job.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/jobs/delete/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_replay_deletion_job(
        self, organization_id_or_slug: str, project_id_or_slug: str, job_id: int
    ) -> Any:
        """Retrieve a Replay Batch-Deletion Job.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/replays/jobs/delete/{job_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_repositories(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        include_mapping_count: str | None = None,
    ) -> Any:
        """List Repositories Linked to a Project.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/repo/`
        """
        raise NotImplementedError

    @capability()
    def link_project_repository(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Link a Repository to a Project.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/repo/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_seer_repositories(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        query: str | None = None,
        sort_by: str | None = None,
        cursor: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List Repositories Configured for Seer.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/seer/repos/`
        """
        raise NotImplementedError

    @capability()
    def add_project_seer_repositories(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Add Repositories to Seer for a Project.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/seer/repos/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def replace_project_seer_repositories(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Replace Repositories Configured for Seer.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/seer/repos/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_project_stacktrace_link(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        file: str,
        platform: str | None = None,
        abs_path: str | None = None,
        commit_id: str | None = None,
        sdk_name: str | None = None,
        module: str | None = None,
        package: str | None = None,
        line_no: str | None = None,
        group_id: str | None = None,
    ) -> Any:
        """Get a Source Code Link for a Stack Trace Frame.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/stacktrace-link/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_stats(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        stat: str | None = None,
        since: float | None = None,
        until: float | None = None,
        resolution: str | None = None,
    ) -> Any:
        """Retrieve Event Counts for a Project.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/stats/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_symbol_sources(
        self, organization_id_or_slug: str, project_id_or_slug: str, id: str | None = None
    ) -> Any:
        """Retrieve a Project's Symbol Sources.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/`
        """
        raise NotImplementedError

    @capability()
    def add_project_symbol_source(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Add a Symbol Source to a Project.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_project_symbol_source(
        self, organization_id_or_slug: str, project_id_or_slug: str, id: str, body: dict[str, Any]
    ) -> Any:
        """Update a Project's Symbol Source.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_symbol_source(
        self, organization_id_or_slug: str, project_id_or_slug: str, id: str
    ) -> Any:
        """Delete a Symbol Source from a Project.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/symbol-sources/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_teams(
        self, organization_id_or_slug: str, project_id_or_slug: str, cursor: str | None = None
    ) -> Any:
        """List a Project's Teams.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/teams/`
        """
        raise NotImplementedError

    @capability()
    def add_project_team(
        self, organization_id_or_slug: str, project_id_or_slug: str, team_id_or_slug: str
    ) -> Any:
        """Add a Team to a Project.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/teams/{team_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_project_team(
        self, organization_id_or_slug: str, project_id_or_slug: str, team_id_or_slug: str
    ) -> Any:
        """Delete a Team from a Project.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/teams/{team_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_project_trace_item(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        item_id: str,
        trace_id: str,
        item_type: str,
        routing_hint: str | None = None,
        timestamp: str | None = None,
        stats_period: str | None = None,
        start: str | None = None,
        end: str | None = None,
    ) -> Any:
        """Retrieve a Trace Item.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/trace-items/{item_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_a_project_s_user_feedback(
        self, organization_id_or_slug: str, project_id_or_slug: str, cursor: str | None = None
    ) -> Any:
        """List a project s user feedback.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/user-feedback/`
        """
        raise NotImplementedError

    @capability()
    def submit_user_feedback(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Submit user feedback. Deprecated.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/user-feedback/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_project_users(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        query: str | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List a Project's Users.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/users/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_seer_models(self) -> Any:
        """List Seer AI Models.

        `GET /seer/models/`
        """
        raise NotImplementedError

    @capability()
    def execute_sentry_app_installation_external_issue_action(
        self, uuid: str, body: dict[str, Any], expected_external_issue_url: str | None = None
    ) -> Any:
        """Create or Link an External Issue Through a Sentry App.

        `POST /sentry-app-installations/{uuid}/external-issue-actions/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sentry_app_installation_external_request_options(
        self,
        uuid: str,
        uri: str,
        project_id: int | None = None,
        query: str | None = None,
        dependent_data: str | None = None,
    ) -> Any:
        """Retrieve a Sentry App's Select Field Options.

        `GET /sentry-app-installations/{uuid}/external-requests/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_sentry_app(self, sentry_app_id_or_slug: str) -> Any:
        """Retrieve a custom integration by ID or slug.

        `GET /sentry-apps/{sentry_app_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_sentry_app(self, sentry_app_id_or_slug: str, body: dict[str, Any]) -> Any:
        """Update an existing custom integration.

        `PUT /sentry-apps/{sentry_app_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_sentry_app(self, sentry_app_id_or_slug: str) -> Any:
        """Delete a custom integration.

        `DELETE /sentry-apps/{sentry_app_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_team(
        self,
        organization_id_or_slug: str,
        team_id_or_slug: str,
        expand: str | None = None,
        collapse: str | None = None,
    ) -> Any:
        """Retrieve a Team.

        `GET /teams/{organization_id_or_slug}/{team_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_team(
        self, organization_id_or_slug: str, team_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Update a Team.

        `PUT /teams/{organization_id_or_slug}/{team_id_or_slug}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_team(self, organization_id_or_slug: str, team_id_or_slug: str) -> Any:
        """Delete a Team.

        `DELETE /teams/{organization_id_or_slug}/{team_id_or_slug}/`
        """
        raise NotImplementedError

    @capability()
    def create_team_external_team(
        self, organization_id_or_slug: str, team_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create an External Team.

        `POST /teams/{organization_id_or_slug}/{team_id_or_slug}/external-teams/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_team_external_team(
        self,
        organization_id_or_slug: str,
        team_id_or_slug: str,
        external_team_id: int,
        body: dict[str, Any],
    ) -> Any:
        """Update an External Team.

        `PUT /teams/{organization_id_or_slug}/{team_id_or_slug}/external-teams/{external_team_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_team_external_team(
        self, organization_id_or_slug: str, team_id_or_slug: str, external_team_id: int
    ) -> Any:
        """Delete an External Team.

        `DELETE /teams/{organization_id_or_slug}/{team_id_or_slug}/external-teams/{external_team_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_team_members(
        self, organization_id_or_slug: str, team_id_or_slug: str, cursor: str | None = None
    ) -> Any:
        """List a Team's Members.

        `GET /teams/{organization_id_or_slug}/{team_id_or_slug}/members/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_team_projects(
        self, organization_id_or_slug: str, team_id_or_slug: str, cursor: str | None = None
    ) -> Any:
        """List a Team's Projects.

        `GET /teams/{organization_id_or_slug}/{team_id_or_slug}/projects/`
        """
        raise NotImplementedError

    @capability()
    def create_team_project(
        self, organization_id_or_slug: str, team_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Create a New Project.

        `POST /teams/{organization_id_or_slug}/{team_id_or_slug}/projects/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_user_details(self, user_id: str) -> Any:
        """Retrieve a User's Details.

        `GET /users/{user_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_a_tag_s_values(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        key: str,
        cursor: str | None = None,
    ) -> Any:
        """List a tag s values.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/tags/{key}/values/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_a_project_s_service_hooks(
        self, organization_id_or_slug: str, project_id_or_slug: str, cursor: str | None = None
    ) -> Any:
        """List a project s service hooks.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/`
        """
        raise NotImplementedError

    @capability()
    def register_a_new_service_hook(
        self, organization_id_or_slug: str, project_id_or_slug: str, body: dict[str, Any]
    ) -> Any:
        """Register a new service hook.

        `POST /projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_a_service_hook(
        self, organization_id_or_slug: str, project_id_or_slug: str, hook_id: str
    ) -> Any:
        """Retrieve a service hook.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/{hook_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_a_service_hook(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        hook_id: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Update a service hook.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/{hook_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def remove_a_service_hook(
        self, organization_id_or_slug: str, project_id_or_slug: str, hook_id: str
    ) -> Any:
        """Remove a service hook.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/hooks/{hook_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_a_project_s_issues(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        stats_period: str | None = None,
        short_id_lookup: str | None = None,
        query: str | None = None,
        hashes: str | None = None,
        sort: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List a project s issues. Deprecated.

        `GET /projects/{organization_id_or_slug}/{project_id_or_slug}/issues/`
        """
        raise NotImplementedError

    @capability()
    def bulk_mutate_a_list_of_issues(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        body: dict[str, Any],
        id: int | None = None,
        query: str | None = None,
    ) -> Any:
        """Bulk mutate a list of issues.

        `PUT /projects/{organization_id_or_slug}/{project_id_or_slug}/issues/`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def bulk_remove_a_list_of_issues(
        self,
        organization_id_or_slug: str,
        project_id_or_slug: str,
        id: int | None = None,
        query: str | None = None,
    ) -> Any:
        """Bulk remove a list of issues.

        `DELETE /projects/{organization_id_or_slug}/{project_id_or_slug}/issues/`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_files_changed_in_a_release_s_commits(
        self, organization_id_or_slug: str, version: str
    ) -> Any:
        """Retrieve files changed in a release s commits.

        `GET /organizations/{organization_id_or_slug}/releases/{version}/commitfiles/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_an_organization_s_integration_platform_installations(
        self, organization_id_or_slug: str, cursor: str | None = None
    ) -> Any:
        """List an organization s integration platform installations.

        `GET /organizations/{organization_id_or_slug}/sentry-app-installations/`
        """
        raise NotImplementedError

    @capability()
    def create_or_update_an_external_issue(self, uuid: str, body: dict[str, Any]) -> Any:
        """Create or update an external issue.

        `POST /sentry-app-installations/{uuid}/external-issues/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_an_external_issue(self, uuid: str, external_issue_id: str) -> Any:
        """Delete an external issue.

        `DELETE /sentry-app-installations/{uuid}/external-issues/{external_issue_id}/`
        """
        raise NotImplementedError

    @capability()
    def enable_spike_protection(self, organization_id_or_slug: str, body: dict[str, Any]) -> Any:
        """Enable spike protection.

        `POST /organizations/{organization_id_or_slug}/spike-protections/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def disable_spike_protection(self, organization_id_or_slug: str, body: dict[str, Any]) -> Any:
        """Disable spike protection.

        `DELETE /organizations/{organization_id_or_slug}/spike-protections/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_issue(
        self,
        organization_id_or_slug: str,
        issue_id: str,
        environment: list[str] | None = None,
        expand: list[str] | None = None,
        collapse: list[str] | None = None,
    ) -> Any:
        """Retrieve an Issue.

        `GET /organizations/{organization_id_or_slug}/issues/{issue_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def update_organization_issue(
        self, organization_id_or_slug: str, issue_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Update an Issue.

        `PUT /organizations/{organization_id_or_slug}/issues/{issue_id}/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_issue(self, organization_id_or_slug: str, issue_id: str) -> Any:
        """Remove an Issue.

        `DELETE /organizations/{organization_id_or_slug}/issues/{issue_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_issue_autofix_state(
        self, organization_id_or_slug: str, issue_id: str, llm_format: str | None = None
    ) -> Any:
        """Retrieve Seer Issue Fix State.

        `GET /organizations/{organization_id_or_slug}/issues/{issue_id}/autofix/`
        """
        raise NotImplementedError

    @capability()
    def start_organization_issue_autofix(
        self, organization_id_or_slug: str, issue_id: str, body: dict[str, Any] | None = None
    ) -> Any:
        """Start Seer Issue Fix.

        `POST /organizations/{organization_id_or_slug}/issues/{issue_id}/autofix/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_issue_events(
        self,
        organization_id_or_slug: str,
        issue_id: str,
        start: str | None = None,
        end: str | None = None,
        stats_period: str | None = None,
        stats_period_start: str | None = None,
        stats_period_end: str | None = None,
        environment: list[str] | None = None,
        full: bool | None = None,
        sample: bool | None = None,
        query: str | None = None,
        per_page: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List an Issue's Events.

        `GET /organizations/{organization_id_or_slug}/issues/{issue_id}/events/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_issue_event(
        self,
        organization_id_or_slug: str,
        issue_id: str,
        event_id: str,
        environment: list[str] | None = None,
        start: str | None = None,
        end: str | None = None,
        stats_period: str | None = None,
        stats_period_start: str | None = None,
        stats_period_end: str | None = None,
        collapse: list[str] | None = None,
        llm_format: str | None = None,
    ) -> Any:
        """Retrieve an Issue Event.

        `GET /organizations/{organization_id_or_slug}/issues/{issue_id}/events/{event_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_issue_external_issues(
        self, organization_id_or_slug: str, issue_id: str, cursor: str | None = None
    ) -> Any:
        """Retrieve custom integration issue links for the given Sentry issue.

        `GET /organizations/{organization_id_or_slug}/issues/{issue_id}/external-issues/`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_organization_issue_external_issue(
        self, organization_id_or_slug: str, issue_id: str, external_issue_id: str
    ) -> Any:
        """Unlink a Custom Integration's External Issue.

        `DELETE /organizations/{organization_id_or_slug}/issues/{issue_id}/external-issues/{external_issue_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_issue_hashes(
        self,
        organization_id_or_slug: str,
        issue_id: str,
        full: bool | None = None,
        cursor: str | None = None,
    ) -> Any:
        """List an Issue's Hashes.

        `GET /organizations/{organization_id_or_slug}/issues/{issue_id}/hashes/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_issue_integrations(
        self,
        organization_id_or_slug: str,
        issue_id: str,
        cursor: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """List an Issue's Tracker Integrations and Links.

        `GET /organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def retrieve_an_integration_s_issue_config_for_an_issue(
        self, organization_id_or_slug: str, issue_id: str, integration_id: str, action: str
    ) -> Any:
        """Retrieve an integration s issue config for an issue.

        `GET /organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/`
        """
        raise NotImplementedError

    @capability()
    def create_an_external_issue_and_link_it_to_an_issue(
        self, organization_id_or_slug: str, issue_id: str, integration_id: str, body: dict[str, Any]
    ) -> Any:
        """Create an external issue and link it to an issue.

        `POST /organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/`
        """
        raise NotImplementedError

    @capability()
    def link_an_existing_external_issue_to_an_issue(
        self, organization_id_or_slug: str, issue_id: str, integration_id: str, body: dict[str, Any]
    ) -> Any:
        """Link an existing external issue to an issue.

        `PUT /organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def unlink_an_external_issue_from_an_issue(
        self, organization_id_or_slug: str, issue_id: str, integration_id: str, external_issue: int
    ) -> Any:
        """Unlink an external issue from an issue.

        `DELETE /organizations/{organization_id_or_slug}/issues/{issue_id}/integrations/{integration_id}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_issue_tag(
        self,
        organization_id_or_slug: str,
        issue_id: str,
        key: str,
        environment: list[str] | None = None,
    ) -> Any:
        """Retrieve Tag Details.

        `GET /organizations/{organization_id_or_slug}/issues/{issue_id}/tags/{key}/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def list_organization_issue_tag_values(
        self,
        organization_id_or_slug: str,
        issue_id: str,
        key: str,
        sort: str | None = None,
        environment: list[str] | None = None,
    ) -> Any:
        """List a Tag's Values for an Issue.

        `GET /organizations/{organization_id_or_slug}/issues/{issue_id}/tags/{key}/values/`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_organization_shared_issue(self, organization_id_or_slug: str, share_id: str) -> Any:
        """Retrieve a Shared Issue.

        `GET /organizations/{organization_id_or_slug}/shared/issues/{share_id}/`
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
