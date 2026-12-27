# Driver `gitlab`: Sidekiq

[All groups](driver-gitlab.md)

## Capabilities

### `get_sidekiq_queue_metrics() -> Any`

List all job queue metrics.

`GET /api/v4/sidekiq/queue_metrics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_sidekiq_process_metrics() -> Any`

List all Sidekiq processes.

`GET /api/v4/sidekiq/process_metrics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_sidekiq_job_stats() -> Any`

Retrieve job completion metrics.

`GET /api/v4/sidekiq/job_stats`

- Flags: read-only
- A step that uses it is safe: yes

### `get_sidekiq_compound_metrics() -> Any`

List all Sidekiq metrics.

`GET /api/v4/sidekiq/compound_metrics`

- Flags: read-only
- A step that uses it is safe: yes

### `get_admin_sidekiq_concurrency_limits_by_worker_class(worker_class: str) -> Any`

Get a Sidekiq worker concurrency limit.

`GET /api/v4/admin/sidekiq/concurrency_limits/{worker_class}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_sidekiq_concurrency_limits_by_worker_class(worker_class: str, body: dict[str, typing.Any]) -> Any`

Update a Sidekiq worker concurrency limit override.

`PUT /api/v4/admin/sidekiq/concurrency_limits/{worker_class}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_admin_sidekiq_concurrency_limits_by_worker_class(worker_class: str) -> Any`

Delete a Sidekiq worker concurrency limit override.

`DELETE /api/v4/admin/sidekiq/concurrency_limits/{worker_class}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_admin_sidekiq_queues_by_queue_name(queue_name: str, organization_id: str | None = None, user: str | None = None, user_id: str | None = None, gl_user_id: str | None = None, scoped_user: str | None = None, scoped_user_id: str | None = None, project: str | None = None, root_namespace: str | None = None, gl_root_namespace_id: str | None = None, client_id: str | None = None, caller_id: str | None = None, remote_ip: str | None = None, job_id: str | None = None, pipeline_id: str | None = None, related_class: str | None = None, feature_category: str | None = None, artifact_size: str | None = None, artifact_used_cdn: str | None = None, artifacts_dependencies_size: str | None = None, artifacts_dependencies_count: str | None = None, root_caller_id: str | None = None, merge_action_status: str | None = None, bulk_import_entity_id: str | None = None, sidekiq_destination_shard_redis: str | None = None, kubernetes_agent_id: str | None = None, mvcc_manifest: str | None = None, client_type: str | None = None, client_name: str | None = None, client_version: str | None = None, subscription_plan: str | None = None, ai_resource: str | None = None, worker_class: str | None = None) -> Any`

Delete jobs from a Sidekiq queue.

`DELETE /api/v4/admin/sidekiq/queues/{queue_name}`

- Flags: idempotent
- A step that uses it is safe: yes
