# Driver `argo_workflows`

Argo Workflows API.

Package `skein-drivers-argo-workflows` · interface 1

## About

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

## Capabilities

### `archived_workflow_service_list_archived_workflows(list_options_label_selector: str | None = None, list_options_field_selector: str | None = None, list_options_watch: bool | None = None, list_options_allow_watch_bookmarks: bool | None = None, list_options_resource_version: str | None = None, list_options_resource_version_match: str | None = None, list_options_timeout_seconds: str | None = None, list_options_limit: str | None = None, list_options_continue: str | None = None, list_options_send_initial_events: bool | None = None, name_prefix: str | None = None, namespace: str | None = None, name_filter: str | None = None) -> Any`

Archived workflow service list archived workflows.

`GET /api/v1/archived-workflows`

- Flags: read-only
- A step that uses it is safe: yes

### `archived_workflow_service_list_archived_workflow_label_keys(namespace: str | None = None) -> Any`

Archived workflow service list archived workflow label keys.

`GET /api/v1/archived-workflows-label-keys`

- Flags: read-only
- A step that uses it is safe: yes

### `archived_workflow_service_list_archived_workflow_label_values(list_options_label_selector: str | None = None, list_options_field_selector: str | None = None, list_options_watch: bool | None = None, list_options_allow_watch_bookmarks: bool | None = None, list_options_resource_version: str | None = None, list_options_resource_version_match: str | None = None, list_options_timeout_seconds: str | None = None, list_options_limit: str | None = None, list_options_continue: str | None = None, list_options_send_initial_events: bool | None = None, namespace: str | None = None) -> Any`

Archived workflow service list archived workflow label values.

`GET /api/v1/archived-workflows-label-values`

- Flags: read-only
- A step that uses it is safe: yes

### `archived_workflow_service_get_archived_workflow(uid: str, namespace: str | None = None, name: str | None = None) -> Any`

Archived workflow service get archived workflow.

`GET /api/v1/archived-workflows/{uid}`

- Flags: read-only
- A step that uses it is safe: yes

### `archived_workflow_service_delete_archived_workflow(uid: str, namespace: str | None = None, name: str | None = None) -> Any`

Archived workflow service delete archived workflow.

`DELETE /api/v1/archived-workflows/{uid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `archived_workflow_service_resubmit_archived_workflow(uid: str, body: dict[str, typing.Any]) -> Any`

Archived workflow service resubmit archived workflow.

`PUT /api/v1/archived-workflows/{uid}/resubmit`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `archived_workflow_service_retry_archived_workflow(uid: str, body: dict[str, typing.Any]) -> Any`

Archived workflow service retry archived workflow.

`PUT /api/v1/archived-workflows/{uid}/retry`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `cluster_workflow_template_service_list_cluster_workflow_templates(list_options_label_selector: str | None = None, list_options_field_selector: str | None = None, list_options_watch: bool | None = None, list_options_allow_watch_bookmarks: bool | None = None, list_options_resource_version: str | None = None, list_options_resource_version_match: str | None = None, list_options_timeout_seconds: str | None = None, list_options_limit: str | None = None, list_options_continue: str | None = None, list_options_send_initial_events: bool | None = None) -> Any`

Cluster workflow template service list cluster workflow templates.

`GET /api/v1/cluster-workflow-templates`

- Flags: read-only
- A step that uses it is safe: yes

### `cluster_workflow_template_service_create_cluster_workflow_template(body: dict[str, typing.Any]) -> Any`

Cluster workflow template service create cluster workflow template.

`POST /api/v1/cluster-workflow-templates`

- Flags: neither
- A step that uses it is safe: no

### `cluster_workflow_template_service_lint_cluster_workflow_template(body: dict[str, typing.Any]) -> Any`

Cluster workflow template service lint cluster workflow template.

`POST /api/v1/cluster-workflow-templates/lint`

- Flags: neither
- A step that uses it is safe: no

### `cluster_workflow_template_service_get_cluster_workflow_template(name: str, get_options_resource_version: str | None = None) -> Any`

Cluster workflow template service get cluster workflow template.

`GET /api/v1/cluster-workflow-templates/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `cluster_workflow_template_service_update_cluster_workflow_template(name: str, body: dict[str, typing.Any]) -> Any`

Cluster workflow template service update cluster workflow template.

`PUT /api/v1/cluster-workflow-templates/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `cluster_workflow_template_service_delete_cluster_workflow_template(name: str, delete_options_grace_period_seconds: str | None = None, delete_options_preconditions_uid: str | None = None, delete_options_preconditions_resource_version: str | None = None, delete_options_orphan_dependents: bool | None = None, delete_options_propagation_policy: str | None = None, delete_options_dry_run: list[str] | None = None, delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None) -> Any`

Cluster workflow template service delete cluster workflow template.

`DELETE /api/v1/cluster-workflow-templates/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `cron_workflow_service_list_cron_workflows(namespace: str, list_options_label_selector: str | None = None, list_options_field_selector: str | None = None, list_options_watch: bool | None = None, list_options_allow_watch_bookmarks: bool | None = None, list_options_resource_version: str | None = None, list_options_resource_version_match: str | None = None, list_options_timeout_seconds: str | None = None, list_options_limit: str | None = None, list_options_continue: str | None = None, list_options_send_initial_events: bool | None = None) -> Any`

Cron workflow service list cron workflows.

`GET /api/v1/cron-workflows/{namespace}`

- Flags: read-only
- A step that uses it is safe: yes

### `cron_workflow_service_create_cron_workflow(namespace: str, body: dict[str, typing.Any]) -> Any`

Cron workflow service create cron workflow.

`POST /api/v1/cron-workflows/{namespace}`

- Flags: neither
- A step that uses it is safe: no

### `cron_workflow_service_lint_cron_workflow(namespace: str, body: dict[str, typing.Any]) -> Any`

Cron workflow service lint cron workflow.

`POST /api/v1/cron-workflows/{namespace}/lint`

- Flags: neither
- A step that uses it is safe: no

### `cron_workflow_service_get_cron_workflow(namespace: str, name: str, get_options_resource_version: str | None = None) -> Any`

Cron workflow service get cron workflow.

`GET /api/v1/cron-workflows/{namespace}/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `cron_workflow_service_update_cron_workflow(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Cron workflow service update cron workflow.

`PUT /api/v1/cron-workflows/{namespace}/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `cron_workflow_service_delete_cron_workflow(namespace: str, name: str, delete_options_grace_period_seconds: str | None = None, delete_options_preconditions_uid: str | None = None, delete_options_preconditions_resource_version: str | None = None, delete_options_orphan_dependents: bool | None = None, delete_options_propagation_policy: str | None = None, delete_options_dry_run: list[str] | None = None, delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None) -> Any`

Cron workflow service delete cron workflow.

`DELETE /api/v1/cron-workflows/{namespace}/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `cron_workflow_service_resume_cron_workflow(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Cron workflow service resume cron workflow.

`PUT /api/v1/cron-workflows/{namespace}/{name}/resume`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `cron_workflow_service_suspend_cron_workflow(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Cron workflow service suspend cron workflow.

`PUT /api/v1/cron-workflows/{namespace}/{name}/suspend`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `event_source_service_list_event_sources(namespace: str, list_options_label_selector: str | None = None, list_options_field_selector: str | None = None, list_options_watch: bool | None = None, list_options_allow_watch_bookmarks: bool | None = None, list_options_resource_version: str | None = None, list_options_resource_version_match: str | None = None, list_options_timeout_seconds: str | None = None, list_options_limit: str | None = None, list_options_continue: str | None = None, list_options_send_initial_events: bool | None = None) -> Any`

Event source service list event sources.

`GET /api/v1/event-sources/{namespace}`

- Flags: read-only
- A step that uses it is safe: yes

### `event_source_service_create_event_source(namespace: str, body: dict[str, typing.Any]) -> Any`

Event source service create event source.

`POST /api/v1/event-sources/{namespace}`

- Flags: neither
- A step that uses it is safe: no

### `event_source_service_get_event_source(namespace: str, name: str) -> Any`

Event source service get event source.

`GET /api/v1/event-sources/{namespace}/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `event_source_service_update_event_source(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Event source service update event source.

`PUT /api/v1/event-sources/{namespace}/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `event_source_service_delete_event_source(namespace: str, name: str, delete_options_grace_period_seconds: str | None = None, delete_options_preconditions_uid: str | None = None, delete_options_preconditions_resource_version: str | None = None, delete_options_orphan_dependents: bool | None = None, delete_options_propagation_policy: str | None = None, delete_options_dry_run: list[str] | None = None, delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None) -> Any`

Event source service delete event source.

`DELETE /api/v1/event-sources/{namespace}/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `event_service_receive_event(namespace: str, discriminator: str, body: Any) -> Any`

Event service receive event.

`POST /api/v1/events/{namespace}/{discriminator}`

- Flags: neither
- A step that uses it is safe: no

### `info_service_get_info() -> Any`

Info service get info.

`GET /api/v1/info`

- Flags: read-only
- A step that uses it is safe: yes

### `sensor_service_list_sensors(namespace: str, list_options_label_selector: str | None = None, list_options_field_selector: str | None = None, list_options_watch: bool | None = None, list_options_allow_watch_bookmarks: bool | None = None, list_options_resource_version: str | None = None, list_options_resource_version_match: str | None = None, list_options_timeout_seconds: str | None = None, list_options_limit: str | None = None, list_options_continue: str | None = None, list_options_send_initial_events: bool | None = None) -> Any`

Sensor service list sensors.

`GET /api/v1/sensors/{namespace}`

- Flags: read-only
- A step that uses it is safe: yes

### `sensor_service_create_sensor(namespace: str, body: dict[str, typing.Any]) -> Any`

Sensor service create sensor.

`POST /api/v1/sensors/{namespace}`

- Flags: neither
- A step that uses it is safe: no

### `sensor_service_get_sensor(namespace: str, name: str, get_options_resource_version: str | None = None) -> Any`

Sensor service get sensor.

`GET /api/v1/sensors/{namespace}/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `sensor_service_update_sensor(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Sensor service update sensor.

`PUT /api/v1/sensors/{namespace}/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `sensor_service_delete_sensor(namespace: str, name: str, delete_options_grace_period_seconds: str | None = None, delete_options_preconditions_uid: str | None = None, delete_options_preconditions_resource_version: str | None = None, delete_options_orphan_dependents: bool | None = None, delete_options_propagation_policy: str | None = None, delete_options_dry_run: list[str] | None = None, delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None) -> Any`

Sensor service delete sensor.

`DELETE /api/v1/sensors/{namespace}/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `sync_service_create_sync_limit(namespace: str, body: dict[str, typing.Any]) -> Any`

Sync service create sync limit.

`POST /api/v1/sync/{namespace}`

- Flags: neither
- A step that uses it is safe: no

### `sync_service_get_sync_limit(namespace: str, key: str, type: str | None = None, cm_name: str | None = None) -> Any`

Sync service get sync limit.

`GET /api/v1/sync/{namespace}/{key}`

- Flags: read-only
- A step that uses it is safe: yes

### `sync_service_update_sync_limit(namespace: str, key: str, body: dict[str, typing.Any]) -> Any`

Sync service update sync limit.

`PUT /api/v1/sync/{namespace}/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `sync_service_delete_sync_limit(namespace: str, key: str, type: str | None = None, cm_name: str | None = None) -> Any`

Sync service delete sync limit.

`DELETE /api/v1/sync/{namespace}/{key}`

- Flags: idempotent
- A step that uses it is safe: yes

### `info_service_collect_event(body: dict[str, typing.Any]) -> Any`

Info service collect event.

`POST /api/v1/tracking/event`

- Flags: neither
- A step that uses it is safe: no

### `info_service_get_user_info() -> Any`

Info service get user info.

`GET /api/v1/userinfo`

- Flags: read-only
- A step that uses it is safe: yes

### `info_service_get_version() -> Any`

Info service get version.

`GET /api/v1/version`

- Flags: read-only
- A step that uses it is safe: yes

### `event_service_list_workflow_event_bindings(namespace: str, list_options_label_selector: str | None = None, list_options_field_selector: str | None = None, list_options_watch: bool | None = None, list_options_allow_watch_bookmarks: bool | None = None, list_options_resource_version: str | None = None, list_options_resource_version_match: str | None = None, list_options_timeout_seconds: str | None = None, list_options_limit: str | None = None, list_options_continue: str | None = None, list_options_send_initial_events: bool | None = None) -> Any`

Event service list workflow event bindings.

`GET /api/v1/workflow-event-bindings/{namespace}`

- Flags: read-only
- A step that uses it is safe: yes

### `workflow_template_service_list_workflow_templates(namespace: str, name_pattern: str | None = None, list_options_label_selector: str | None = None, list_options_field_selector: str | None = None, list_options_watch: bool | None = None, list_options_allow_watch_bookmarks: bool | None = None, list_options_resource_version: str | None = None, list_options_resource_version_match: str | None = None, list_options_timeout_seconds: str | None = None, list_options_limit: str | None = None, list_options_continue: str | None = None, list_options_send_initial_events: bool | None = None) -> Any`

Workflow template service list workflow templates.

`GET /api/v1/workflow-templates/{namespace}`

- Flags: read-only
- A step that uses it is safe: yes

### `workflow_template_service_create_workflow_template(namespace: str, body: dict[str, typing.Any]) -> Any`

Workflow template service create workflow template.

`POST /api/v1/workflow-templates/{namespace}`

- Flags: neither
- A step that uses it is safe: no

### `workflow_template_service_lint_workflow_template(namespace: str, body: dict[str, typing.Any]) -> Any`

Workflow template service lint workflow template.

`POST /api/v1/workflow-templates/{namespace}/lint`

- Flags: neither
- A step that uses it is safe: no

### `workflow_template_service_get_workflow_template(namespace: str, name: str, get_options_resource_version: str | None = None) -> Any`

Workflow template service get workflow template.

`GET /api/v1/workflow-templates/{namespace}/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `workflow_template_service_update_workflow_template(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Workflow template service update workflow template.

`PUT /api/v1/workflow-templates/{namespace}/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `workflow_template_service_delete_workflow_template(namespace: str, name: str, delete_options_grace_period_seconds: str | None = None, delete_options_preconditions_uid: str | None = None, delete_options_preconditions_resource_version: str | None = None, delete_options_orphan_dependents: bool | None = None, delete_options_propagation_policy: str | None = None, delete_options_dry_run: list[str] | None = None, delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None) -> Any`

Workflow template service delete workflow template.

`DELETE /api/v1/workflow-templates/{namespace}/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `workflow_service_list_workflows(namespace: str, list_options_label_selector: str | None = None, list_options_field_selector: str | None = None, list_options_watch: bool | None = None, list_options_allow_watch_bookmarks: bool | None = None, list_options_resource_version: str | None = None, list_options_resource_version_match: str | None = None, list_options_timeout_seconds: str | None = None, list_options_limit: str | None = None, list_options_continue: str | None = None, list_options_send_initial_events: bool | None = None, fields: str | None = None, name_filter: str | None = None, created_after: str | None = None, finished_before: str | None = None) -> Any`

Workflow service list workflows.

`GET /api/v1/workflows/{namespace}`

- Flags: read-only
- A step that uses it is safe: yes

### `workflow_service_create_workflow(namespace: str, body: dict[str, typing.Any]) -> Any`

Workflow service create workflow.

`POST /api/v1/workflows/{namespace}`

- Flags: neither
- A step that uses it is safe: no

### `workflow_service_lint_workflow(namespace: str, body: dict[str, typing.Any]) -> Any`

Workflow service lint workflow.

`POST /api/v1/workflows/{namespace}/lint`

- Flags: neither
- A step that uses it is safe: no

### `workflow_service_submit_workflow(namespace: str, body: dict[str, typing.Any]) -> Any`

Workflow service submit workflow.

`POST /api/v1/workflows/{namespace}/submit`

- Flags: neither
- A step that uses it is safe: no

### `workflow_service_get_workflow(namespace: str, name: str, get_options_resource_version: str | None = None, fields: str | None = None, uid: str | None = None) -> Any`

Workflow service get workflow.

`GET /api/v1/workflows/{namespace}/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `workflow_service_delete_workflow(namespace: str, name: str, delete_options_grace_period_seconds: str | None = None, delete_options_preconditions_uid: str | None = None, delete_options_preconditions_resource_version: str | None = None, delete_options_orphan_dependents: bool | None = None, delete_options_propagation_policy: str | None = None, delete_options_dry_run: list[str] | None = None, delete_options_ignore_store_read_error_with_cluster_breaking_potential: bool | None = None, force: bool | None = None) -> Any`

Workflow service delete workflow.

`DELETE /api/v1/workflows/{namespace}/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `workflow_service_workflow_logs(namespace: str, name: str, pod_name: str | None = None, log_options_container: str | None = None, log_options_follow: bool | None = None, log_options_previous: bool | None = None, log_options_since_seconds: str | None = None, log_options_since_time_seconds: str | None = None, log_options_since_time_nanos: int | None = None, log_options_timestamps: bool | None = None, log_options_tail_lines: str | None = None, log_options_limit_bytes: str | None = None, log_options_insecure_skip_tls_verify_backend: bool | None = None, log_options_stream: str | None = None, grep: str | None = None, selector: str | None = None) -> Any`

Workflow service workflow logs.

`GET /api/v1/workflows/{namespace}/{name}/log`

- Flags: read-only
- A step that uses it is safe: yes

### `workflow_service_resubmit_workflow(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Workflow service resubmit workflow.

`PUT /api/v1/workflows/{namespace}/{name}/resubmit`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `workflow_service_resume_workflow(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Workflow service resume workflow.

`PUT /api/v1/workflows/{namespace}/{name}/resume`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `workflow_service_retry_workflow(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Workflow service retry workflow.

`PUT /api/v1/workflows/{namespace}/{name}/retry`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `workflow_service_set_workflow(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Workflow service set workflow.

`PUT /api/v1/workflows/{namespace}/{name}/set`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `workflow_service_stop_workflow(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Workflow service stop workflow.

`PUT /api/v1/workflows/{namespace}/{name}/stop`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `workflow_service_suspend_workflow(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Workflow service suspend workflow.

`PUT /api/v1/workflows/{namespace}/{name}/suspend`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `workflow_service_terminate_workflow(namespace: str, name: str, body: dict[str, typing.Any]) -> Any`

Workflow service terminate workflow.

`PUT /api/v1/workflows/{namespace}/{name}/terminate`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `workflow_service_pod_logs(namespace: str, name: str, pod_name: str, log_options_container: str | None = None, log_options_follow: bool | None = None, log_options_previous: bool | None = None, log_options_since_seconds: str | None = None, log_options_since_time_seconds: str | None = None, log_options_since_time_nanos: int | None = None, log_options_timestamps: bool | None = None, log_options_tail_lines: str | None = None, log_options_limit_bytes: str | None = None, log_options_insecure_skip_tls_verify_backend: bool | None = None, log_options_stream: str | None = None, grep: str | None = None, selector: str | None = None) -> Any`

DEPRECATED: Cannot work via HTTP if podName is an empty string. Use WorkflowLogs.

`GET /api/v1/workflows/{namespace}/{name}/{podName}/log`

- Flags: read-only
- A step that uses it is safe: yes

### `artifact_service_get_artifact_file(namespace: str, id_discriminator: str, id: str, node_id: str, artifact_discriminator: str, artifact_name: str) -> Any`

Get an artifact.

`GET /artifact-files/{namespace}/{idDiscriminator}/{id}/{nodeId}/{artifactDiscriminator}/{artifactName}`

- Flags: read-only
- A step that uses it is safe: yes

### `artifact_service_get_output_artifact_by_uid(uid: str, node_id: str, artifact_name: str) -> Any`

Get an output artifact by UID.

`GET /artifacts-by-uid/{uid}/{nodeId}/{artifactName}`

- Flags: read-only
- A step that uses it is safe: yes

### `artifact_service_get_output_artifact(namespace: str, name: str, node_id: str, artifact_name: str) -> Any`

Get an output artifact.

`GET /artifacts/{namespace}/{name}/{nodeId}/{artifactName}`

- Flags: read-only
- A step that uses it is safe: yes

### `artifact_service_get_input_artifact_by_uid(uid: str, node_id: str, artifact_name: str) -> Any`

Get an input artifact by UID.

`GET /input-artifacts-by-uid/{uid}/{nodeId}/{artifactName}`

- Flags: read-only
- A step that uses it is safe: yes

### `artifact_service_get_input_artifact(namespace: str, name: str, node_id: str, artifact_name: str) -> Any`

Get an input artifact.

`GET /input-artifacts/{namespace}/{name}/{nodeId}/{artifactName}`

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

### `ArgoWorkflowsApi`

Calls an Argo Workflows server.

```toml
[drivers.argo_workflows]
use = "skein_drivers_argo_workflows.driver:ArgoWorkflowsApi"
```

Install: `uv add "skein-drivers-argo-workflows @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/argo_workflows"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the Argo server, such as https://argo:2746. | `base_url` | `SKEIN_DRIVERS__ARGO_WORKFLOWS__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__ARGO_WORKFLOWS__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__ARGO_WORKFLOWS__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__ARGO_WORKFLOWS__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__ARGO_WORKFLOWS__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__ARGO_WORKFLOWS__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__ARGO_WORKFLOWS__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__ARGO_WORKFLOWS__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-openapi/0.8.0" | no | The name the service sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__ARGO_WORKFLOWS__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__ARGO_WORKFLOWS__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__ARGO_WORKFLOWS__MAX_PAGES` |

### `ScriptedArgoWorkflows`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.argo_workflows]
use = "skein_drivers_argo_workflows.driver:ScriptedArgoWorkflows"
```

Install: `uv add "skein-drivers-argo-workflows @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/argo_workflows"`

No settings.

## Example fake script

```yaml
# Written by the generator: an empty answer for every capability of ArgoWorkflows.
# Real ones are in <capability>.json.
answers:
  archived_workflow_service_list_archived_workflows: {}
  archived_workflow_service_list_archived_workflow_label_keys: {}
  archived_workflow_service_list_archived_workflow_label_values: {}
  archived_workflow_service_get_archived_workflow: {}
  archived_workflow_service_delete_archived_workflow: {}
  archived_workflow_service_resubmit_archived_workflow: {}
  archived_workflow_service_retry_archived_workflow: {}
  cluster_workflow_template_service_list_cluster_workflow_templates: {}
  cluster_workflow_template_service_create_cluster_workflow_template: {}
  cluster_workflow_template_service_lint_cluster_workflow_template: {}
  cluster_workflow_template_service_get_cluster_workflow_template: {}
  cluster_workflow_template_service_update_cluster_workflow_template: {}
  cluster_workflow_template_service_delete_cluster_workflow_template: {}
  cron_workflow_service_list_cron_workflows: {}
  cron_workflow_service_create_cron_workflow: {}
  cron_workflow_service_lint_cron_workflow: {}
  cron_workflow_service_get_cron_workflow: {}
  cron_workflow_service_update_cron_workflow: {}
  cron_workflow_service_delete_cron_workflow: {}
  cron_workflow_service_resume_cron_workflow: {}
  cron_workflow_service_suspend_cron_workflow: {}
  event_source_service_list_event_sources: {}
  event_source_service_create_event_source: {}
  event_source_service_get_event_source: {}
  event_source_service_update_event_source: {}
  event_source_service_delete_event_source: {}
  event_service_receive_event: {}
  info_service_get_info: {}
  sensor_service_list_sensors: {}
  sensor_service_create_sensor: {}
  sensor_service_get_sensor: {}
  sensor_service_update_sensor: {}
  sensor_service_delete_sensor: {}
  sync_service_create_sync_limit: {}
  sync_service_get_sync_limit: {}
  sync_service_update_sync_limit: {}
  sync_service_delete_sync_limit: {}
  info_service_collect_event: {}
  info_service_get_user_info: {}
  info_service_get_version: {}
  event_service_list_workflow_event_bindings: {}
  workflow_template_service_list_workflow_templates: {}
  workflow_template_service_create_workflow_template: {}
  workflow_template_service_lint_workflow_template: {}
  workflow_template_service_get_workflow_template: {}
  workflow_template_service_update_workflow_template: {}
  workflow_template_service_delete_workflow_template: {}
  workflow_service_list_workflows: {}
  workflow_service_create_workflow: {}
  workflow_service_lint_workflow: {}
  workflow_service_submit_workflow: {}
  workflow_service_get_workflow: {}
  workflow_service_delete_workflow: {}
  workflow_service_workflow_logs: {}
  workflow_service_resubmit_workflow: {}
  workflow_service_resume_workflow: {}
  workflow_service_retry_workflow: {}
  workflow_service_set_workflow: {}
  workflow_service_stop_workflow: {}
  workflow_service_suspend_workflow: {}
  workflow_service_terminate_workflow: {}
  workflow_service_pod_logs: {}
  artifact_service_get_artifact_file: null
  artifact_service_get_output_artifact_by_uid: null
  artifact_service_get_output_artifact: null
  artifact_service_get_input_artifact_by_uid: null
  artifact_service_get_input_artifact: null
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
