"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class ArgoWorkflows(Driver):
    """Argo Workflows API, version VERSION.

    67 operations, by tag, and a raw call for each method:

    - ArchivedWorkflowService: archived_workflow_service_list_archived_workflows,
      archived_workflow_service_list_archived_workflow_label_keys,
      archived_workflow_service_list_archived_workflow_label_values,
      archived_workflow_service_get_archived_workflow,
      archived_workflow_service_delete_archived_workflow,
      archived_workflow_service_resubmit_archived_workflow,
      archived_workflow_service_retry_archived_workflow
    - ClusterWorkflowTemplateService:
      cluster_workflow_template_service_list_cluster_workflow_templates,
      cluster_workflow_template_service_create_cluster_workflow_template,
      cluster_workflow_template_service_lint_cluster_workflow_template,
      cluster_workflow_template_service_get_cluster_workflow_template,
      cluster_workflow_template_service_update_cluster_workflow_template,
      cluster_workflow_template_service_delete_cluster_workflow_template
    - CronWorkflowService: cron_workflow_service_list_cron_workflows,
      cron_workflow_service_create_cron_workflow, cron_workflow_service_lint_cron_workflow,
      cron_workflow_service_get_cron_workflow, cron_workflow_service_update_cron_workflow,
      cron_workflow_service_delete_cron_workflow,
      cron_workflow_service_resume_cron_workflow,
      cron_workflow_service_suspend_cron_workflow
    - EventSourceService: event_source_service_list_event_sources,
      event_source_service_create_event_source, event_source_service_get_event_source,
      event_source_service_update_event_source, event_source_service_delete_event_source
    - EventService: event_service_receive_event, event_service_list_workflow_event_bindings
    - InfoService: info_service_get_info, info_service_collect_event,
      info_service_get_user_info, info_service_get_version
    - SensorService: sensor_service_list_sensors, sensor_service_create_sensor,
      sensor_service_get_sensor, sensor_service_update_sensor, sensor_service_delete_sensor
    - SyncService: sync_service_create_sync_limit, sync_service_get_sync_limit,
      sync_service_update_sync_limit, sync_service_delete_sync_limit
    - WorkflowTemplateService: workflow_template_service_list_workflow_templates,
      workflow_template_service_create_workflow_template,
      workflow_template_service_lint_workflow_template,
      workflow_template_service_get_workflow_template,
      workflow_template_service_update_workflow_template,
      workflow_template_service_delete_workflow_template
    - WorkflowService: workflow_service_list_workflows, workflow_service_create_workflow,
      workflow_service_lint_workflow, workflow_service_submit_workflow,
      workflow_service_get_workflow, workflow_service_delete_workflow,
      workflow_service_workflow_logs, workflow_service_resubmit_workflow,
      workflow_service_resume_workflow, workflow_service_retry_workflow,
      workflow_service_set_workflow, workflow_service_stop_workflow,
      workflow_service_suspend_workflow, workflow_service_terminate_workflow,
      workflow_service_pod_logs
    - ArtifactService: artifact_service_get_artifact_file,
      artifact_service_get_output_artifact_by_uid, artifact_service_get_output_artifact,
      artifact_service_get_input_artifact_by_uid, artifact_service_get_input_artifact
    """

    server: ClassVar[str] = "https://localhost:2746"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "archived_workflow_service_list_archived_workflows": {
            "method": "GET",
            "path": "/api/v1/archived-workflows",
            "params": {
                "list_options_label_selector": "query listOptions.labelSelector",
                "list_options_field_selector": "query listOptions.fieldSelector",
                "list_options_watch": "query listOptions.watch",
                "list_options_allow_watch_bookmarks": "query listOptions.allowWatchBookmarks",
                "list_options_resource_version": "query listOptions.resourceVersion",
                "list_options_resource_version_match": "query listOptions.resourceVersionMatch",
                "list_options_timeout_seconds": "query listOptions.timeoutSeconds",
                "list_options_limit": "query listOptions.limit",
                "list_options_continue": "query listOptions.continue",
                "list_options_send_initial_events": "query listOptions.sendInitialEvents",
                "name_prefix": "query namePrefix",
                "namespace": "query namespace",
                "name_filter": "query nameFilter",
            },
        },
        "archived_workflow_service_list_archived_workflow_label_keys": {
            "method": "GET",
            "path": "/api/v1/archived-workflows-label-keys",
            "params": {"namespace": "query namespace"},
        },
        "archived_workflow_service_list_archived_workflow_label_values": {
            "method": "GET",
            "path": "/api/v1/archived-workflows-label-values",
            "params": {
                "list_options_label_selector": "query listOptions.labelSelector",
                "list_options_field_selector": "query listOptions.fieldSelector",
                "list_options_watch": "query listOptions.watch",
                "list_options_allow_watch_bookmarks": "query listOptions.allowWatchBookmarks",
                "list_options_resource_version": "query listOptions.resourceVersion",
                "list_options_resource_version_match": "query listOptions.resourceVersionMatch",
                "list_options_timeout_seconds": "query listOptions.timeoutSeconds",
                "list_options_limit": "query listOptions.limit",
                "list_options_continue": "query listOptions.continue",
                "list_options_send_initial_events": "query listOptions.sendInitialEvents",
                "namespace": "query namespace",
            },
        },
        "archived_workflow_service_get_archived_workflow": {
            "method": "GET",
            "path": "/api/v1/archived-workflows/{uid}",
            "params": {"uid": "path uid", "namespace": "query namespace", "name": "query name"},
        },
        "archived_workflow_service_delete_archived_workflow": {
            "method": "DELETE",
            "path": "/api/v1/archived-workflows/{uid}",
            "params": {"uid": "path uid", "namespace": "query namespace", "name": "query name"},
        },
        "archived_workflow_service_resubmit_archived_workflow": {
            "method": "PUT",
            "path": "/api/v1/archived-workflows/{uid}/resubmit",
            "params": {"uid": "path uid"},
            "body": "application/json",
            "unsafe": True,
        },
        "archived_workflow_service_retry_archived_workflow": {
            "method": "PUT",
            "path": "/api/v1/archived-workflows/{uid}/retry",
            "params": {"uid": "path uid"},
            "body": "application/json",
            "unsafe": True,
        },
        "cluster_workflow_template_service_list_cluster_workflow_templates": {
            "method": "GET",
            "path": "/api/v1/cluster-workflow-templates",
            "params": {
                "list_options_label_selector": "query listOptions.labelSelector",
                "list_options_field_selector": "query listOptions.fieldSelector",
                "list_options_watch": "query listOptions.watch",
                "list_options_allow_watch_bookmarks": "query listOptions.allowWatchBookmarks",
                "list_options_resource_version": "query listOptions.resourceVersion",
                "list_options_resource_version_match": "query listOptions.resourceVersionMatch",
                "list_options_timeout_seconds": "query listOptions.timeoutSeconds",
                "list_options_limit": "query listOptions.limit",
                "list_options_continue": "query listOptions.continue",
                "list_options_send_initial_events": "query listOptions.sendInitialEvents",
            },
        },
        "cluster_workflow_template_service_create_cluster_workflow_template": {
            "method": "POST",
            "path": "/api/v1/cluster-workflow-templates",
            "body": "application/json",
        },
        "cluster_workflow_template_service_lint_cluster_workflow_template": {
            "method": "POST",
            "path": "/api/v1/cluster-workflow-templates/lint",
            "body": "application/json",
        },
        "cluster_workflow_template_service_get_cluster_workflow_template": {
            "method": "GET",
            "path": "/api/v1/cluster-workflow-templates/{name}",
            "params": {
                "name": "path name",
                "get_options_resource_version": "query getOptions.resourceVersion",
            },
        },
        "cluster_workflow_template_service_update_cluster_workflow_template": {
            "method": "PUT",
            "path": "/api/v1/cluster-workflow-templates/{name}",
            "params": {"name": "path name"},
            "body": "application/json",
        },
        "cluster_workflow_template_service_delete_cluster_workflow_template": {
            "method": "DELETE",
            "path": "/api/v1/cluster-workflow-templates/{name}",
            "params": {
                "name": "path name",
                "delete_options_grace_period_seconds": "query deleteOptions.gracePeriodSeconds",
                "delete_options_preconditions_uid": "query deleteOptions.preconditions.uid",
                "delete_options_preconditions_resource_version": "query deleteOptions.preconditions.resourceVersion",
                "delete_options_orphan_dependents": "query deleteOptions.orphanDependents",
                "delete_options_propagation_policy": "query deleteOptions.propagationPolicy",
                "delete_options_dry_run": "query deleteOptions.dryRun",
                "delete_options_ignore_store_read_error_with_cluster_breaking_potential": "query deleteOptions.ignoreStoreReadErrorWithClusterBreakingPotential",
            },
        },
        "cron_workflow_service_list_cron_workflows": {
            "method": "GET",
            "path": "/api/v1/cron-workflows/{namespace}",
            "params": {
                "namespace": "path namespace",
                "list_options_label_selector": "query listOptions.labelSelector",
                "list_options_field_selector": "query listOptions.fieldSelector",
                "list_options_watch": "query listOptions.watch",
                "list_options_allow_watch_bookmarks": "query listOptions.allowWatchBookmarks",
                "list_options_resource_version": "query listOptions.resourceVersion",
                "list_options_resource_version_match": "query listOptions.resourceVersionMatch",
                "list_options_timeout_seconds": "query listOptions.timeoutSeconds",
                "list_options_limit": "query listOptions.limit",
                "list_options_continue": "query listOptions.continue",
                "list_options_send_initial_events": "query listOptions.sendInitialEvents",
            },
        },
        "cron_workflow_service_create_cron_workflow": {
            "method": "POST",
            "path": "/api/v1/cron-workflows/{namespace}",
            "params": {"namespace": "path namespace"},
            "body": "application/json",
        },
        "cron_workflow_service_lint_cron_workflow": {
            "method": "POST",
            "path": "/api/v1/cron-workflows/{namespace}/lint",
            "params": {"namespace": "path namespace"},
            "body": "application/json",
        },
        "cron_workflow_service_get_cron_workflow": {
            "method": "GET",
            "path": "/api/v1/cron-workflows/{namespace}/{name}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "get_options_resource_version": "query getOptions.resourceVersion",
            },
        },
        "cron_workflow_service_update_cron_workflow": {
            "method": "PUT",
            "path": "/api/v1/cron-workflows/{namespace}/{name}",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
        },
        "cron_workflow_service_delete_cron_workflow": {
            "method": "DELETE",
            "path": "/api/v1/cron-workflows/{namespace}/{name}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "delete_options_grace_period_seconds": "query deleteOptions.gracePeriodSeconds",
                "delete_options_preconditions_uid": "query deleteOptions.preconditions.uid",
                "delete_options_preconditions_resource_version": "query deleteOptions.preconditions.resourceVersion",
                "delete_options_orphan_dependents": "query deleteOptions.orphanDependents",
                "delete_options_propagation_policy": "query deleteOptions.propagationPolicy",
                "delete_options_dry_run": "query deleteOptions.dryRun",
                "delete_options_ignore_store_read_error_with_cluster_breaking_potential": "query deleteOptions.ignoreStoreReadErrorWithClusterBreakingPotential",
            },
        },
        "cron_workflow_service_resume_cron_workflow": {
            "method": "PUT",
            "path": "/api/v1/cron-workflows/{namespace}/{name}/resume",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
            "unsafe": True,
        },
        "cron_workflow_service_suspend_cron_workflow": {
            "method": "PUT",
            "path": "/api/v1/cron-workflows/{namespace}/{name}/suspend",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
            "unsafe": True,
        },
        "event_source_service_list_event_sources": {
            "method": "GET",
            "path": "/api/v1/event-sources/{namespace}",
            "params": {
                "namespace": "path namespace",
                "list_options_label_selector": "query listOptions.labelSelector",
                "list_options_field_selector": "query listOptions.fieldSelector",
                "list_options_watch": "query listOptions.watch",
                "list_options_allow_watch_bookmarks": "query listOptions.allowWatchBookmarks",
                "list_options_resource_version": "query listOptions.resourceVersion",
                "list_options_resource_version_match": "query listOptions.resourceVersionMatch",
                "list_options_timeout_seconds": "query listOptions.timeoutSeconds",
                "list_options_limit": "query listOptions.limit",
                "list_options_continue": "query listOptions.continue",
                "list_options_send_initial_events": "query listOptions.sendInitialEvents",
            },
        },
        "event_source_service_create_event_source": {
            "method": "POST",
            "path": "/api/v1/event-sources/{namespace}",
            "params": {"namespace": "path namespace"},
            "body": "application/json",
        },
        "event_source_service_get_event_source": {
            "method": "GET",
            "path": "/api/v1/event-sources/{namespace}/{name}",
            "params": {"namespace": "path namespace", "name": "path name"},
        },
        "event_source_service_update_event_source": {
            "method": "PUT",
            "path": "/api/v1/event-sources/{namespace}/{name}",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
        },
        "event_source_service_delete_event_source": {
            "method": "DELETE",
            "path": "/api/v1/event-sources/{namespace}/{name}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "delete_options_grace_period_seconds": "query deleteOptions.gracePeriodSeconds",
                "delete_options_preconditions_uid": "query deleteOptions.preconditions.uid",
                "delete_options_preconditions_resource_version": "query deleteOptions.preconditions.resourceVersion",
                "delete_options_orphan_dependents": "query deleteOptions.orphanDependents",
                "delete_options_propagation_policy": "query deleteOptions.propagationPolicy",
                "delete_options_dry_run": "query deleteOptions.dryRun",
                "delete_options_ignore_store_read_error_with_cluster_breaking_potential": "query deleteOptions.ignoreStoreReadErrorWithClusterBreakingPotential",
            },
        },
        "event_service_receive_event": {
            "method": "POST",
            "path": "/api/v1/events/{namespace}/{discriminator}",
            "params": {"namespace": "path namespace", "discriminator": "path discriminator"},
            "body": "application/json",
        },
        "info_service_get_info": {"method": "GET", "path": "/api/v1/info"},
        "sensor_service_list_sensors": {
            "method": "GET",
            "path": "/api/v1/sensors/{namespace}",
            "params": {
                "namespace": "path namespace",
                "list_options_label_selector": "query listOptions.labelSelector",
                "list_options_field_selector": "query listOptions.fieldSelector",
                "list_options_watch": "query listOptions.watch",
                "list_options_allow_watch_bookmarks": "query listOptions.allowWatchBookmarks",
                "list_options_resource_version": "query listOptions.resourceVersion",
                "list_options_resource_version_match": "query listOptions.resourceVersionMatch",
                "list_options_timeout_seconds": "query listOptions.timeoutSeconds",
                "list_options_limit": "query listOptions.limit",
                "list_options_continue": "query listOptions.continue",
                "list_options_send_initial_events": "query listOptions.sendInitialEvents",
            },
        },
        "sensor_service_create_sensor": {
            "method": "POST",
            "path": "/api/v1/sensors/{namespace}",
            "params": {"namespace": "path namespace"},
            "body": "application/json",
        },
        "sensor_service_get_sensor": {
            "method": "GET",
            "path": "/api/v1/sensors/{namespace}/{name}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "get_options_resource_version": "query getOptions.resourceVersion",
            },
        },
        "sensor_service_update_sensor": {
            "method": "PUT",
            "path": "/api/v1/sensors/{namespace}/{name}",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
        },
        "sensor_service_delete_sensor": {
            "method": "DELETE",
            "path": "/api/v1/sensors/{namespace}/{name}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "delete_options_grace_period_seconds": "query deleteOptions.gracePeriodSeconds",
                "delete_options_preconditions_uid": "query deleteOptions.preconditions.uid",
                "delete_options_preconditions_resource_version": "query deleteOptions.preconditions.resourceVersion",
                "delete_options_orphan_dependents": "query deleteOptions.orphanDependents",
                "delete_options_propagation_policy": "query deleteOptions.propagationPolicy",
                "delete_options_dry_run": "query deleteOptions.dryRun",
                "delete_options_ignore_store_read_error_with_cluster_breaking_potential": "query deleteOptions.ignoreStoreReadErrorWithClusterBreakingPotential",
            },
        },
        "sync_service_create_sync_limit": {
            "method": "POST",
            "path": "/api/v1/sync/{namespace}",
            "params": {"namespace": "path namespace"},
            "body": "application/json",
        },
        "sync_service_get_sync_limit": {
            "method": "GET",
            "path": "/api/v1/sync/{namespace}/{key}",
            "params": {
                "namespace": "path namespace",
                "key": "path key",
                "type": "query type",
                "cm_name": "query cmName",
            },
        },
        "sync_service_update_sync_limit": {
            "method": "PUT",
            "path": "/api/v1/sync/{namespace}/{key}",
            "params": {"namespace": "path namespace", "key": "path key"},
            "body": "application/json",
        },
        "sync_service_delete_sync_limit": {
            "method": "DELETE",
            "path": "/api/v1/sync/{namespace}/{key}",
            "params": {
                "namespace": "path namespace",
                "key": "path key",
                "type": "query type",
                "cm_name": "query cmName",
            },
        },
        "info_service_collect_event": {
            "method": "POST",
            "path": "/api/v1/tracking/event",
            "body": "application/json",
        },
        "info_service_get_user_info": {"method": "GET", "path": "/api/v1/userinfo"},
        "info_service_get_version": {"method": "GET", "path": "/api/v1/version"},
        "event_service_list_workflow_event_bindings": {
            "method": "GET",
            "path": "/api/v1/workflow-event-bindings/{namespace}",
            "params": {
                "namespace": "path namespace",
                "list_options_label_selector": "query listOptions.labelSelector",
                "list_options_field_selector": "query listOptions.fieldSelector",
                "list_options_watch": "query listOptions.watch",
                "list_options_allow_watch_bookmarks": "query listOptions.allowWatchBookmarks",
                "list_options_resource_version": "query listOptions.resourceVersion",
                "list_options_resource_version_match": "query listOptions.resourceVersionMatch",
                "list_options_timeout_seconds": "query listOptions.timeoutSeconds",
                "list_options_limit": "query listOptions.limit",
                "list_options_continue": "query listOptions.continue",
                "list_options_send_initial_events": "query listOptions.sendInitialEvents",
            },
        },
        "workflow_template_service_list_workflow_templates": {
            "method": "GET",
            "path": "/api/v1/workflow-templates/{namespace}",
            "params": {
                "namespace": "path namespace",
                "name_pattern": "query namePattern",
                "list_options_label_selector": "query listOptions.labelSelector",
                "list_options_field_selector": "query listOptions.fieldSelector",
                "list_options_watch": "query listOptions.watch",
                "list_options_allow_watch_bookmarks": "query listOptions.allowWatchBookmarks",
                "list_options_resource_version": "query listOptions.resourceVersion",
                "list_options_resource_version_match": "query listOptions.resourceVersionMatch",
                "list_options_timeout_seconds": "query listOptions.timeoutSeconds",
                "list_options_limit": "query listOptions.limit",
                "list_options_continue": "query listOptions.continue",
                "list_options_send_initial_events": "query listOptions.sendInitialEvents",
            },
        },
        "workflow_template_service_create_workflow_template": {
            "method": "POST",
            "path": "/api/v1/workflow-templates/{namespace}",
            "params": {"namespace": "path namespace"},
            "body": "application/json",
        },
        "workflow_template_service_lint_workflow_template": {
            "method": "POST",
            "path": "/api/v1/workflow-templates/{namespace}/lint",
            "params": {"namespace": "path namespace"},
            "body": "application/json",
        },
        "workflow_template_service_get_workflow_template": {
            "method": "GET",
            "path": "/api/v1/workflow-templates/{namespace}/{name}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "get_options_resource_version": "query getOptions.resourceVersion",
            },
        },
        "workflow_template_service_update_workflow_template": {
            "method": "PUT",
            "path": "/api/v1/workflow-templates/{namespace}/{name}",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
        },
        "workflow_template_service_delete_workflow_template": {
            "method": "DELETE",
            "path": "/api/v1/workflow-templates/{namespace}/{name}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "delete_options_grace_period_seconds": "query deleteOptions.gracePeriodSeconds",
                "delete_options_preconditions_uid": "query deleteOptions.preconditions.uid",
                "delete_options_preconditions_resource_version": "query deleteOptions.preconditions.resourceVersion",
                "delete_options_orphan_dependents": "query deleteOptions.orphanDependents",
                "delete_options_propagation_policy": "query deleteOptions.propagationPolicy",
                "delete_options_dry_run": "query deleteOptions.dryRun",
                "delete_options_ignore_store_read_error_with_cluster_breaking_potential": "query deleteOptions.ignoreStoreReadErrorWithClusterBreakingPotential",
            },
        },
        "workflow_service_list_workflows": {
            "method": "GET",
            "path": "/api/v1/workflows/{namespace}",
            "params": {
                "namespace": "path namespace",
                "list_options_label_selector": "query listOptions.labelSelector",
                "list_options_field_selector": "query listOptions.fieldSelector",
                "list_options_watch": "query listOptions.watch",
                "list_options_allow_watch_bookmarks": "query listOptions.allowWatchBookmarks",
                "list_options_resource_version": "query listOptions.resourceVersion",
                "list_options_resource_version_match": "query listOptions.resourceVersionMatch",
                "list_options_timeout_seconds": "query listOptions.timeoutSeconds",
                "list_options_limit": "query listOptions.limit",
                "list_options_continue": "query listOptions.continue",
                "list_options_send_initial_events": "query listOptions.sendInitialEvents",
                "fields": "query fields",
                "name_filter": "query nameFilter",
                "created_after": "query createdAfter",
                "finished_before": "query finishedBefore",
            },
        },
        "workflow_service_create_workflow": {
            "method": "POST",
            "path": "/api/v1/workflows/{namespace}",
            "params": {"namespace": "path namespace"},
            "body": "application/json",
        },
        "workflow_service_lint_workflow": {
            "method": "POST",
            "path": "/api/v1/workflows/{namespace}/lint",
            "params": {"namespace": "path namespace"},
            "body": "application/json",
        },
        "workflow_service_submit_workflow": {
            "method": "POST",
            "path": "/api/v1/workflows/{namespace}/submit",
            "params": {"namespace": "path namespace"},
            "body": "application/json",
        },
        "workflow_service_get_workflow": {
            "method": "GET",
            "path": "/api/v1/workflows/{namespace}/{name}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "get_options_resource_version": "query getOptions.resourceVersion",
                "fields": "query fields",
                "uid": "query uid",
            },
        },
        "workflow_service_delete_workflow": {
            "method": "DELETE",
            "path": "/api/v1/workflows/{namespace}/{name}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "delete_options_grace_period_seconds": "query deleteOptions.gracePeriodSeconds",
                "delete_options_preconditions_uid": "query deleteOptions.preconditions.uid",
                "delete_options_preconditions_resource_version": "query deleteOptions.preconditions.resourceVersion",
                "delete_options_orphan_dependents": "query deleteOptions.orphanDependents",
                "delete_options_propagation_policy": "query deleteOptions.propagationPolicy",
                "delete_options_dry_run": "query deleteOptions.dryRun",
                "delete_options_ignore_store_read_error_with_cluster_breaking_potential": "query deleteOptions.ignoreStoreReadErrorWithClusterBreakingPotential",
                "force": "query force",
            },
        },
        "workflow_service_workflow_logs": {
            "method": "GET",
            "path": "/api/v1/workflows/{namespace}/{name}/log",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "pod_name": "query podName",
                "log_options_container": "query logOptions.container",
                "log_options_follow": "query logOptions.follow",
                "log_options_previous": "query logOptions.previous",
                "log_options_since_seconds": "query logOptions.sinceSeconds",
                "log_options_since_time_seconds": "query logOptions.sinceTime.seconds",
                "log_options_since_time_nanos": "query logOptions.sinceTime.nanos",
                "log_options_timestamps": "query logOptions.timestamps",
                "log_options_tail_lines": "query logOptions.tailLines",
                "log_options_limit_bytes": "query logOptions.limitBytes",
                "log_options_insecure_skip_tls_verify_backend": "query logOptions.insecureSkipTLSVerifyBackend",
                "log_options_stream": "query logOptions.stream",
                "grep": "query grep",
                "selector": "query selector",
            },
        },
        "workflow_service_resubmit_workflow": {
            "method": "PUT",
            "path": "/api/v1/workflows/{namespace}/{name}/resubmit",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
            "unsafe": True,
        },
        "workflow_service_resume_workflow": {
            "method": "PUT",
            "path": "/api/v1/workflows/{namespace}/{name}/resume",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
            "unsafe": True,
        },
        "workflow_service_retry_workflow": {
            "method": "PUT",
            "path": "/api/v1/workflows/{namespace}/{name}/retry",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
            "unsafe": True,
        },
        "workflow_service_set_workflow": {
            "method": "PUT",
            "path": "/api/v1/workflows/{namespace}/{name}/set",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
            "unsafe": True,
        },
        "workflow_service_stop_workflow": {
            "method": "PUT",
            "path": "/api/v1/workflows/{namespace}/{name}/stop",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
            "unsafe": True,
        },
        "workflow_service_suspend_workflow": {
            "method": "PUT",
            "path": "/api/v1/workflows/{namespace}/{name}/suspend",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
            "unsafe": True,
        },
        "workflow_service_terminate_workflow": {
            "method": "PUT",
            "path": "/api/v1/workflows/{namespace}/{name}/terminate",
            "params": {"namespace": "path namespace", "name": "path name"},
            "body": "application/json",
            "unsafe": True,
        },
        "workflow_service_pod_logs": {
            "method": "GET",
            "path": "/api/v1/workflows/{namespace}/{name}/{podName}/log",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "pod_name": "path podName",
                "log_options_container": "query logOptions.container",
                "log_options_follow": "query logOptions.follow",
                "log_options_previous": "query logOptions.previous",
                "log_options_since_seconds": "query logOptions.sinceSeconds",
                "log_options_since_time_seconds": "query logOptions.sinceTime.seconds",
                "log_options_since_time_nanos": "query logOptions.sinceTime.nanos",
                "log_options_timestamps": "query logOptions.timestamps",
                "log_options_tail_lines": "query logOptions.tailLines",
                "log_options_limit_bytes": "query logOptions.limitBytes",
                "log_options_insecure_skip_tls_verify_backend": "query logOptions.insecureSkipTLSVerifyBackend",
                "log_options_stream": "query logOptions.stream",
                "grep": "query grep",
                "selector": "query selector",
            },
        },
        "artifact_service_get_artifact_file": {
            "method": "GET",
            "path": "/artifact-files/{namespace}/{idDiscriminator}/{id}/{nodeId}/{artifactDiscriminator}/{artifactName}",
            "params": {
                "namespace": "path namespace",
                "id_discriminator": "path idDiscriminator",
                "id": "path id",
                "node_id": "path nodeId",
                "artifact_discriminator": "path artifactDiscriminator",
                "artifact_name": "path artifactName",
            },
        },
        "artifact_service_get_output_artifact_by_uid": {
            "method": "GET",
            "path": "/artifacts-by-uid/{uid}/{nodeId}/{artifactName}",
            "params": {
                "uid": "path uid",
                "node_id": "path nodeId",
                "artifact_name": "path artifactName",
            },
        },
        "artifact_service_get_output_artifact": {
            "method": "GET",
            "path": "/artifacts/{namespace}/{name}/{nodeId}/{artifactName}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "node_id": "path nodeId",
                "artifact_name": "path artifactName",
            },
        },
        "artifact_service_get_input_artifact_by_uid": {
            "method": "GET",
            "path": "/input-artifacts-by-uid/{uid}/{nodeId}/{artifactName}",
            "params": {
                "uid": "path uid",
                "node_id": "path nodeId",
                "artifact_name": "path artifactName",
            },
        },
        "artifact_service_get_input_artifact": {
            "method": "GET",
            "path": "/input-artifacts/{namespace}/{name}/{nodeId}/{artifactName}",
            "params": {
                "namespace": "path namespace",
                "name": "path name",
                "node_id": "path nodeId",
                "artifact_name": "path artifactName",
            },
        },
    }

    @capability(read_only=True)
    def archived_workflow_service_list_archived_workflows(
        self,
        list_options_label_selector: str | None = None,
        list_options_field_selector: str | None = None,
        list_options_watch: bool | None = None,
        list_options_allow_watch_bookmarks: bool | None = None,
        list_options_resource_version: str | None = None,
        list_options_resource_version_match: str | None = None,
        list_options_timeout_seconds: str | None = None,
        list_options_limit: str | None = None,
        list_options_continue: str | None = None,
        list_options_send_initial_events: bool | None = None,
        name_prefix: str | None = None,
        namespace: str | None = None,
        name_filter: str | None = None,
    ) -> Any:
        """Archived workflow service list archived workflows.

        `GET /api/v1/archived-workflows`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def archived_workflow_service_list_archived_workflow_label_keys(
        self, namespace: str | None = None
    ) -> Any:
        """Archived workflow service list archived workflow label keys.

        `GET /api/v1/archived-workflows-label-keys`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def archived_workflow_service_list_archived_workflow_label_values(
        self,
        list_options_label_selector: str | None = None,
        list_options_field_selector: str | None = None,
        list_options_watch: bool | None = None,
        list_options_allow_watch_bookmarks: bool | None = None,
        list_options_resource_version: str | None = None,
        list_options_resource_version_match: str | None = None,
        list_options_timeout_seconds: str | None = None,
        list_options_limit: str | None = None,
        list_options_continue: str | None = None,
        list_options_send_initial_events: bool | None = None,
        namespace: str | None = None,
    ) -> Any:
        """Archived workflow service list archived workflow label values.

        `GET /api/v1/archived-workflows-label-values`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def archived_workflow_service_get_archived_workflow(
        self, uid: str, namespace: str | None = None, name: str | None = None
    ) -> Any:
        """Archived workflow service get archived workflow.

        `GET /api/v1/archived-workflows/{uid}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def archived_workflow_service_delete_archived_workflow(
        self, uid: str, namespace: str | None = None, name: str | None = None
    ) -> Any:
        """Archived workflow service delete archived workflow.

        `DELETE /api/v1/archived-workflows/{uid}`
        """
        raise NotImplementedError

    @capability()
    def archived_workflow_service_resubmit_archived_workflow(
        self, uid: str, body: dict[str, Any]
    ) -> Any:
        """Archived workflow service resubmit archived workflow.

        `PUT /api/v1/archived-workflows/{uid}/resubmit`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def archived_workflow_service_retry_archived_workflow(
        self, uid: str, body: dict[str, Any]
    ) -> Any:
        """Archived workflow service retry archived workflow.

        `PUT /api/v1/archived-workflows/{uid}/retry`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def cluster_workflow_template_service_list_cluster_workflow_templates(
        self,
        list_options_label_selector: str | None = None,
        list_options_field_selector: str | None = None,
        list_options_watch: bool | None = None,
        list_options_allow_watch_bookmarks: bool | None = None,
        list_options_resource_version: str | None = None,
        list_options_resource_version_match: str | None = None,
        list_options_timeout_seconds: str | None = None,
        list_options_limit: str | None = None,
        list_options_continue: str | None = None,
        list_options_send_initial_events: bool | None = None,
    ) -> Any:
        """Cluster workflow template service list cluster workflow templates.

        `GET /api/v1/cluster-workflow-templates`
        """
        raise NotImplementedError

    @capability()
    def cluster_workflow_template_service_create_cluster_workflow_template(
        self, body: dict[str, Any]
    ) -> Any:
        """Cluster workflow template service create cluster workflow template.

        `POST /api/v1/cluster-workflow-templates`
        """
        raise NotImplementedError

    @capability()
    def cluster_workflow_template_service_lint_cluster_workflow_template(
        self, body: dict[str, Any]
    ) -> Any:
        """Cluster workflow template service lint cluster workflow template.

        `POST /api/v1/cluster-workflow-templates/lint`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def cluster_workflow_template_service_get_cluster_workflow_template(
        self, name: str, get_options_resource_version: str | None = None
    ) -> Any:
        """Cluster workflow template service get cluster workflow template.

        `GET /api/v1/cluster-workflow-templates/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def cluster_workflow_template_service_update_cluster_workflow_template(
        self, name: str, body: dict[str, Any]
    ) -> Any:
        """Cluster workflow template service update cluster workflow template.

        `PUT /api/v1/cluster-workflow-templates/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def cluster_workflow_template_service_delete_cluster_workflow_template(
        self,
        name: str,
        delete_options_grace_period_seconds: str | None = None,
        delete_options_preconditions_uid: str | None = None,
        delete_options_preconditions_resource_version: str | None = None,
        delete_options_orphan_dependents: bool | None = None,
        delete_options_propagation_policy: str | None = None,
        delete_options_dry_run: list[str] | None = None,
        delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None,
    ) -> Any:
        """Cluster workflow template service delete cluster workflow template.

        `DELETE /api/v1/cluster-workflow-templates/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def cron_workflow_service_list_cron_workflows(
        self,
        namespace: str,
        list_options_label_selector: str | None = None,
        list_options_field_selector: str | None = None,
        list_options_watch: bool | None = None,
        list_options_allow_watch_bookmarks: bool | None = None,
        list_options_resource_version: str | None = None,
        list_options_resource_version_match: str | None = None,
        list_options_timeout_seconds: str | None = None,
        list_options_limit: str | None = None,
        list_options_continue: str | None = None,
        list_options_send_initial_events: bool | None = None,
    ) -> Any:
        """Cron workflow service list cron workflows.

        `GET /api/v1/cron-workflows/{namespace}`
        """
        raise NotImplementedError

    @capability()
    def cron_workflow_service_create_cron_workflow(
        self, namespace: str, body: dict[str, Any]
    ) -> Any:
        """Cron workflow service create cron workflow.

        `POST /api/v1/cron-workflows/{namespace}`
        """
        raise NotImplementedError

    @capability()
    def cron_workflow_service_lint_cron_workflow(self, namespace: str, body: dict[str, Any]) -> Any:
        """Cron workflow service lint cron workflow.

        `POST /api/v1/cron-workflows/{namespace}/lint`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def cron_workflow_service_get_cron_workflow(
        self, namespace: str, name: str, get_options_resource_version: str | None = None
    ) -> Any:
        """Cron workflow service get cron workflow.

        `GET /api/v1/cron-workflows/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def cron_workflow_service_update_cron_workflow(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Cron workflow service update cron workflow.

        `PUT /api/v1/cron-workflows/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def cron_workflow_service_delete_cron_workflow(
        self,
        namespace: str,
        name: str,
        delete_options_grace_period_seconds: str | None = None,
        delete_options_preconditions_uid: str | None = None,
        delete_options_preconditions_resource_version: str | None = None,
        delete_options_orphan_dependents: bool | None = None,
        delete_options_propagation_policy: str | None = None,
        delete_options_dry_run: list[str] | None = None,
        delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None,
    ) -> Any:
        """Cron workflow service delete cron workflow.

        `DELETE /api/v1/cron-workflows/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability()
    def cron_workflow_service_resume_cron_workflow(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Cron workflow service resume cron workflow.

        `PUT /api/v1/cron-workflows/{namespace}/{name}/resume`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def cron_workflow_service_suspend_cron_workflow(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Cron workflow service suspend cron workflow.

        `PUT /api/v1/cron-workflows/{namespace}/{name}/suspend`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def event_source_service_list_event_sources(
        self,
        namespace: str,
        list_options_label_selector: str | None = None,
        list_options_field_selector: str | None = None,
        list_options_watch: bool | None = None,
        list_options_allow_watch_bookmarks: bool | None = None,
        list_options_resource_version: str | None = None,
        list_options_resource_version_match: str | None = None,
        list_options_timeout_seconds: str | None = None,
        list_options_limit: str | None = None,
        list_options_continue: str | None = None,
        list_options_send_initial_events: bool | None = None,
    ) -> Any:
        """Event source service list event sources.

        `GET /api/v1/event-sources/{namespace}`
        """
        raise NotImplementedError

    @capability()
    def event_source_service_create_event_source(self, namespace: str, body: dict[str, Any]) -> Any:
        """Event source service create event source.

        `POST /api/v1/event-sources/{namespace}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def event_source_service_get_event_source(self, namespace: str, name: str) -> Any:
        """Event source service get event source.

        `GET /api/v1/event-sources/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def event_source_service_update_event_source(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Event source service update event source.

        `PUT /api/v1/event-sources/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def event_source_service_delete_event_source(
        self,
        namespace: str,
        name: str,
        delete_options_grace_period_seconds: str | None = None,
        delete_options_preconditions_uid: str | None = None,
        delete_options_preconditions_resource_version: str | None = None,
        delete_options_orphan_dependents: bool | None = None,
        delete_options_propagation_policy: str | None = None,
        delete_options_dry_run: list[str] | None = None,
        delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None,
    ) -> Any:
        """Event source service delete event source.

        `DELETE /api/v1/event-sources/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability()
    def event_service_receive_event(self, namespace: str, discriminator: str, body: Any) -> Any:
        """Event service receive event.

        `POST /api/v1/events/{namespace}/{discriminator}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def info_service_get_info(self) -> Any:
        """Info service get info.

        `GET /api/v1/info`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def sensor_service_list_sensors(
        self,
        namespace: str,
        list_options_label_selector: str | None = None,
        list_options_field_selector: str | None = None,
        list_options_watch: bool | None = None,
        list_options_allow_watch_bookmarks: bool | None = None,
        list_options_resource_version: str | None = None,
        list_options_resource_version_match: str | None = None,
        list_options_timeout_seconds: str | None = None,
        list_options_limit: str | None = None,
        list_options_continue: str | None = None,
        list_options_send_initial_events: bool | None = None,
    ) -> Any:
        """Sensor service list sensors.

        `GET /api/v1/sensors/{namespace}`
        """
        raise NotImplementedError

    @capability()
    def sensor_service_create_sensor(self, namespace: str, body: dict[str, Any]) -> Any:
        """Sensor service create sensor.

        `POST /api/v1/sensors/{namespace}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def sensor_service_get_sensor(
        self, namespace: str, name: str, get_options_resource_version: str | None = None
    ) -> Any:
        """Sensor service get sensor.

        `GET /api/v1/sensors/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def sensor_service_update_sensor(self, namespace: str, name: str, body: dict[str, Any]) -> Any:
        """Sensor service update sensor.

        `PUT /api/v1/sensors/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def sensor_service_delete_sensor(
        self,
        namespace: str,
        name: str,
        delete_options_grace_period_seconds: str | None = None,
        delete_options_preconditions_uid: str | None = None,
        delete_options_preconditions_resource_version: str | None = None,
        delete_options_orphan_dependents: bool | None = None,
        delete_options_propagation_policy: str | None = None,
        delete_options_dry_run: list[str] | None = None,
        delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None,
    ) -> Any:
        """Sensor service delete sensor.

        `DELETE /api/v1/sensors/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability()
    def sync_service_create_sync_limit(self, namespace: str, body: dict[str, Any]) -> Any:
        """Sync service create sync limit.

        `POST /api/v1/sync/{namespace}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def sync_service_get_sync_limit(
        self, namespace: str, key: str, type: str | None = None, cm_name: str | None = None
    ) -> Any:
        """Sync service get sync limit.

        `GET /api/v1/sync/{namespace}/{key}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def sync_service_update_sync_limit(self, namespace: str, key: str, body: dict[str, Any]) -> Any:
        """Sync service update sync limit.

        `PUT /api/v1/sync/{namespace}/{key}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def sync_service_delete_sync_limit(
        self, namespace: str, key: str, type: str | None = None, cm_name: str | None = None
    ) -> Any:
        """Sync service delete sync limit.

        `DELETE /api/v1/sync/{namespace}/{key}`
        """
        raise NotImplementedError

    @capability()
    def info_service_collect_event(self, body: dict[str, Any]) -> Any:
        """Info service collect event.

        `POST /api/v1/tracking/event`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def info_service_get_user_info(self) -> Any:
        """Info service get user info.

        `GET /api/v1/userinfo`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def info_service_get_version(self) -> Any:
        """Info service get version.

        `GET /api/v1/version`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def event_service_list_workflow_event_bindings(
        self,
        namespace: str,
        list_options_label_selector: str | None = None,
        list_options_field_selector: str | None = None,
        list_options_watch: bool | None = None,
        list_options_allow_watch_bookmarks: bool | None = None,
        list_options_resource_version: str | None = None,
        list_options_resource_version_match: str | None = None,
        list_options_timeout_seconds: str | None = None,
        list_options_limit: str | None = None,
        list_options_continue: str | None = None,
        list_options_send_initial_events: bool | None = None,
    ) -> Any:
        """Event service list workflow event bindings.

        `GET /api/v1/workflow-event-bindings/{namespace}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def workflow_template_service_list_workflow_templates(
        self,
        namespace: str,
        name_pattern: str | None = None,
        list_options_label_selector: str | None = None,
        list_options_field_selector: str | None = None,
        list_options_watch: bool | None = None,
        list_options_allow_watch_bookmarks: bool | None = None,
        list_options_resource_version: str | None = None,
        list_options_resource_version_match: str | None = None,
        list_options_timeout_seconds: str | None = None,
        list_options_limit: str | None = None,
        list_options_continue: str | None = None,
        list_options_send_initial_events: bool | None = None,
    ) -> Any:
        """Workflow template service list workflow templates.

        `GET /api/v1/workflow-templates/{namespace}`
        """
        raise NotImplementedError

    @capability()
    def workflow_template_service_create_workflow_template(
        self, namespace: str, body: dict[str, Any]
    ) -> Any:
        """Workflow template service create workflow template.

        `POST /api/v1/workflow-templates/{namespace}`
        """
        raise NotImplementedError

    @capability()
    def workflow_template_service_lint_workflow_template(
        self, namespace: str, body: dict[str, Any]
    ) -> Any:
        """Workflow template service lint workflow template.

        `POST /api/v1/workflow-templates/{namespace}/lint`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def workflow_template_service_get_workflow_template(
        self, namespace: str, name: str, get_options_resource_version: str | None = None
    ) -> Any:
        """Workflow template service get workflow template.

        `GET /api/v1/workflow-templates/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def workflow_template_service_update_workflow_template(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Workflow template service update workflow template.

        `PUT /api/v1/workflow-templates/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def workflow_template_service_delete_workflow_template(
        self,
        namespace: str,
        name: str,
        delete_options_grace_period_seconds: str | None = None,
        delete_options_preconditions_uid: str | None = None,
        delete_options_preconditions_resource_version: str | None = None,
        delete_options_orphan_dependents: bool | None = None,
        delete_options_propagation_policy: str | None = None,
        delete_options_dry_run: list[str] | None = None,
        delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None,
    ) -> Any:
        """Workflow template service delete workflow template.

        `DELETE /api/v1/workflow-templates/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def workflow_service_list_workflows(
        self,
        namespace: str,
        list_options_label_selector: str | None = None,
        list_options_field_selector: str | None = None,
        list_options_watch: bool | None = None,
        list_options_allow_watch_bookmarks: bool | None = None,
        list_options_resource_version: str | None = None,
        list_options_resource_version_match: str | None = None,
        list_options_timeout_seconds: str | None = None,
        list_options_limit: str | None = None,
        list_options_continue: str | None = None,
        list_options_send_initial_events: bool | None = None,
        fields: str | None = None,
        name_filter: str | None = None,
        created_after: str | None = None,
        finished_before: str | None = None,
    ) -> Any:
        """Workflow service list workflows.

        `GET /api/v1/workflows/{namespace}`
        """
        raise NotImplementedError

    @capability()
    def workflow_service_create_workflow(self, namespace: str, body: dict[str, Any]) -> Any:
        """Workflow service create workflow.

        `POST /api/v1/workflows/{namespace}`
        """
        raise NotImplementedError

    @capability()
    def workflow_service_lint_workflow(self, namespace: str, body: dict[str, Any]) -> Any:
        """Workflow service lint workflow.

        `POST /api/v1/workflows/{namespace}/lint`
        """
        raise NotImplementedError

    @capability()
    def workflow_service_submit_workflow(self, namespace: str, body: dict[str, Any]) -> Any:
        """Workflow service submit workflow.

        `POST /api/v1/workflows/{namespace}/submit`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def workflow_service_get_workflow(
        self,
        namespace: str,
        name: str,
        get_options_resource_version: str | None = None,
        fields: str | None = None,
        uid: str | None = None,
    ) -> Any:
        """Workflow service get workflow.

        `GET /api/v1/workflows/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def workflow_service_delete_workflow(
        self,
        namespace: str,
        name: str,
        delete_options_grace_period_seconds: str | None = None,
        delete_options_preconditions_uid: str | None = None,
        delete_options_preconditions_resource_version: str | None = None,
        delete_options_orphan_dependents: bool | None = None,
        delete_options_propagation_policy: str | None = None,
        delete_options_dry_run: list[str] | None = None,
        delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None,
        force: bool | None = None,
    ) -> Any:
        """Workflow service delete workflow.

        `DELETE /api/v1/workflows/{namespace}/{name}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def workflow_service_workflow_logs(
        self,
        namespace: str,
        name: str,
        pod_name: str | None = None,
        log_options_container: str | None = None,
        log_options_follow: bool | None = None,
        log_options_previous: bool | None = None,
        log_options_since_seconds: str | None = None,
        log_options_since_time_seconds: str | None = None,
        log_options_since_time_nanos: int | None = None,
        log_options_timestamps: bool | None = None,
        log_options_tail_lines: str | None = None,
        log_options_limit_bytes: str | None = None,
        log_options_insecure_skip_tls_verify_backend: bool | None = None,
        log_options_stream: str | None = None,
        grep: str | None = None,
        selector: str | None = None,
    ) -> Any:
        """Workflow service workflow logs.

        `GET /api/v1/workflows/{namespace}/{name}/log`
        """
        raise NotImplementedError

    @capability()
    def workflow_service_resubmit_workflow(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Workflow service resubmit workflow.

        `PUT /api/v1/workflows/{namespace}/{name}/resubmit`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def workflow_service_resume_workflow(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Workflow service resume workflow.

        `PUT /api/v1/workflows/{namespace}/{name}/resume`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def workflow_service_retry_workflow(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Workflow service retry workflow.

        `PUT /api/v1/workflows/{namespace}/{name}/retry`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def workflow_service_set_workflow(self, namespace: str, name: str, body: dict[str, Any]) -> Any:
        """Workflow service set workflow.

        `PUT /api/v1/workflows/{namespace}/{name}/set`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def workflow_service_stop_workflow(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Workflow service stop workflow.

        `PUT /api/v1/workflows/{namespace}/{name}/stop`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def workflow_service_suspend_workflow(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Workflow service suspend workflow.

        `PUT /api/v1/workflows/{namespace}/{name}/suspend`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability()
    def workflow_service_terminate_workflow(
        self, namespace: str, name: str, body: dict[str, Any]
    ) -> Any:
        """Workflow service terminate workflow.

        `PUT /api/v1/workflows/{namespace}/{name}/terminate`

        Not safe to repeat.
        """
        raise NotImplementedError

    @capability(read_only=True)
    def workflow_service_pod_logs(
        self,
        namespace: str,
        name: str,
        pod_name: str,
        log_options_container: str | None = None,
        log_options_follow: bool | None = None,
        log_options_previous: bool | None = None,
        log_options_since_seconds: str | None = None,
        log_options_since_time_seconds: str | None = None,
        log_options_since_time_nanos: int | None = None,
        log_options_timestamps: bool | None = None,
        log_options_tail_lines: str | None = None,
        log_options_limit_bytes: str | None = None,
        log_options_insecure_skip_tls_verify_backend: bool | None = None,
        log_options_stream: str | None = None,
        grep: str | None = None,
        selector: str | None = None,
    ) -> Any:
        """DEPRECATED: Cannot work via HTTP if podName is an empty string. Use WorkflowLogs.

        `GET /api/v1/workflows/{namespace}/{name}/{podName}/log`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def artifact_service_get_artifact_file(
        self,
        namespace: str,
        id_discriminator: str,
        id: str,
        node_id: str,
        artifact_discriminator: str,
        artifact_name: str,
    ) -> Any:
        """Get an artifact.

        `GET /artifact-files/{namespace}/{idDiscriminator}/{id}/{nodeId}/{artifactDiscriminator}/{artifactName}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def artifact_service_get_output_artifact_by_uid(
        self, uid: str, node_id: str, artifact_name: str
    ) -> Any:
        """Get an output artifact by UID.

        `GET /artifacts-by-uid/{uid}/{nodeId}/{artifactName}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def artifact_service_get_output_artifact(
        self, namespace: str, name: str, node_id: str, artifact_name: str
    ) -> Any:
        """Get an output artifact.

        `GET /artifacts/{namespace}/{name}/{nodeId}/{artifactName}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def artifact_service_get_input_artifact_by_uid(
        self, uid: str, node_id: str, artifact_name: str
    ) -> Any:
        """Get an input artifact by UID.

        `GET /input-artifacts-by-uid/{uid}/{nodeId}/{artifactName}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def artifact_service_get_input_artifact(
        self, namespace: str, name: str, node_id: str, artifact_name: str
    ) -> Any:
        """Get an input artifact.

        `GET /input-artifacts/{namespace}/{name}/{nodeId}/{artifactName}`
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
