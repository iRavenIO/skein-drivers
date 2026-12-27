# Driver `gitlab`: GitLab Duo workflows

[All groups](driver-gitlab.md)

## Capabilities

### `post_ai_duo_workflows_workflows_audit_events(id: int, body: dict[str, typing.Any]) -> Any`

Ingest AI audit events from Duo Workflow Service.

`POST /api/v4/ai/duo_workflows/workflows/{id}/audit_events`

- Flags: neither
- A step that uses it is safe: no

### `post_ai_duo_workflows_tools_risk_assessment_results(body: dict[str, typing.Any]) -> Any`

Submit risk assessment results for a merge request.

`POST /api/v4/ai/duo_workflows/tools/risk_assessment/results`

- Flags: neither
- A step that uses it is safe: no

### `post_ai_duo_workflows_code_review_add_comments(body: dict[str, typing.Any]) -> Any`

Add code review comments to a merge request.

`POST /api/v4/ai/duo_workflows/code_review/add_comments`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_duo_workflows_code_review_custom_instructions(project_id: str, merge_request_iid: int) -> Any`

Fetch the Duo Code Review custom instructions for a merge request.

`GET /api/v4/ai/duo_workflows/code_review/custom_instructions`

- Flags: read-only
- A step that uses it is safe: yes

### `post_ai_duo_workflows_agent_workflows(body: dict[str, typing.Any] | None = None) -> Any`

Create workflow persistence (agent-initiated, limited privileges).

`POST /api/v4/ai/duo_workflows/agent_workflows`

- Flags: neither
- A step that uses it is safe: no

### `post_ai_duo_workflows_workflows_capsules_authorize(workflow_id: int) -> Any`

Authorize a session capsule upload.

`POST /api/v4/ai/duo_workflows/workflows/{workflow_id}/capsules/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_ai_duo_workflows_workflows_capsules(workflow_id: int, body: dict[str, typing.Any]) -> Any`

Upload a session capsule.

`POST /api/v4/ai/duo_workflows/workflows/{workflow_id}/capsules`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_duo_workflows_workflows_capsules(workflow_id: int, thread_ts: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List session capsules.

`GET /api/v4/ai/duo_workflows/workflows/{workflow_id}/capsules`

- Flags: read-only
- A step that uses it is safe: yes

### `get_ai_duo_workflows_workflows_capsules_download(workflow_id: int, capsule_id: str) -> Any`

Download a session capsule.

`GET /api/v4/ai/duo_workflows/workflows/{workflow_id}/capsules/{capsule_id}/download`

- Flags: read-only
- A step that uses it is safe: yes

### `post_ai_duo_workflows_revoke_token(body: dict[str, typing.Any]) -> Any`

Revoke ai_workflows token.

`POST /api/v4/ai/duo_workflows/revoke_token`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_duo_workflows_workflows_by_id(id: int) -> Any`

Get workflow details.

`GET /api/v4/ai/duo_workflows/workflows/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_ai_duo_workflows_workflows_by_id(id: int, body: dict[str, typing.Any]) -> Any`

Update the workflow status.

`PATCH /api/v4/ai/duo_workflows/workflows/{id}`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_duo_workflows_workflows_catalog_items(id: int, requested_schema: int | None = None, workspace_agents: bool | None = None) -> Any`

Get the AI Catalog item a workflow runs, with its sub-items.

`GET /api/v4/ai/duo_workflows/workflows/{id}/catalog_items`

- Flags: read-only
- A step that uses it is safe: yes

### `post_ai_duo_workflows_workflows_checkpoints(id: int, body: dict[str, typing.Any]) -> Any`

Create workflow checkpoint.

`POST /api/v4/ai/duo_workflows/workflows/{id}/checkpoints`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_duo_workflows_workflows_checkpoints(id: int, accept_compressed: bool | None = None, checkpoint_ns: str | None = None, channels: list[str] | None = None) -> Any`

List all workflow checkpoints.

`GET /api/v4/ai/duo_workflows/workflows/{id}/checkpoints`

- Flags: read-only
- A step that uses it is safe: yes

### `get_ai_duo_workflows_workflows_checkpoints_by_thread_ts(id: int, thread_ts: str, accept_compressed: bool | None = None) -> Any`

Get a workflow checkpoint reconstructed from incremental blobs.

`GET /api/v4/ai/duo_workflows/workflows/{id}/checkpoints/by_thread_ts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_ai_duo_workflows_workflows_checkpoints_by_checkpoint_id(id: int, checkpoint_id: int, accept_compressed: bool | None = None) -> Any`

Get details on a workflow checkpoint.

`GET /api/v4/ai/duo_workflows/workflows/{id}/checkpoints/{checkpoint_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_ai_duo_workflows_workflows_checkpoint_writes_batch(id: int, body: dict[str, typing.Any]) -> Any`

Create multiple workflow checkpoint writes.

`POST /api/v4/ai/duo_workflows/workflows/{id}/checkpoint_writes_batch`

- Flags: neither
- A step that uses it is safe: no

### `post_ai_duo_workflows_workflows_events(id: int, body: dict[str, typing.Any]) -> Any`

Create workflow event.

`POST /api/v4/ai/duo_workflows/workflows/{id}/events`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_duo_workflows_workflows_events(id: int, event_type: str | None = None) -> Any`

List all workflow events.

`GET /api/v4/ai/duo_workflows/workflows/{id}/events`

- Flags: read-only
- A step that uses it is safe: yes

### `put_ai_duo_workflows_workflows_events_by_event_id(id: int, event_id: int, body: dict[str, typing.Any]) -> Any`

Update workflow event.

`PUT /api/v4/ai/duo_workflows/workflows/{id}/events/{event_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_ai_duo_workflows_direct_access(body: dict[str, typing.Any] | None = None) -> Any`

Connection details for accessing Duo Agent Platform Service directly.

`POST /api/v4/ai/duo_workflows/direct_access`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_duo_workflows_list_tools(workflow_definition: str | None = None) -> Any`

List Duo Agent Platform tools.

`GET /api/v4/ai/duo_workflows/list_tools`

- Flags: read-only
- A step that uses it is safe: yes

### `get_ai_duo_workflows_ws(workflow_id: str | None = None, environment: str | None = None) -> Any`

Get Duo Workflows WebSocket connection details.

`GET /api/v4/ai/duo_workflows/ws`

- Flags: read-only
- A step that uses it is safe: yes

### `get_ai_duo_workflows_workflows_trace_jsonl(workflow_id: int, full: bool | None = None, thread: str | None = None) -> Any`

Get workflow trace as JSONL.

`GET /api/v4/ai/duo_workflows/workflows/{workflow_id}/trace.jsonl`

- Flags: read-only
- A step that uses it is safe: yes

### `post_ai_duo_workflows_workflows(body: dict[str, typing.Any] | None = None) -> Any`

Create a flow.

`POST /api/v4/ai/duo_workflows/workflows`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_duo_workflows_workflows_agent_privileges() -> Any`

List all agent privileges.

`GET /api/v4/ai/duo_workflows/workflows/agent_privileges`

- Flags: read-only
- A step that uses it is safe: yes

### `post_ai_duo_workflows_workflows_execute(workflow_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Request Duo Workflows server-side execution connection details.

`POST /api/v4/ai/duo_workflows/workflows/{workflow_id}/execute`

- Flags: neither
- A step that uses it is safe: no

### `post_ai_duo_workflows_workflows_session_files_authorize(workflow_id: str) -> Any`

Workhorse authorize a session file upload.

`POST /api/v4/ai/duo_workflows/workflows/{workflow_id}/session_files/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_ai_duo_workflows_workflows_session_files(workflow_id: str, body: dict[str, typing.Any]) -> Any`

Upload a session file.

`POST /api/v4/ai/duo_workflows/workflows/{workflow_id}/session_files`

- Flags: neither
- A step that uses it is safe: no

### `get_ai_duo_workflows_workflows_session_files_by_file_id(workflow_id: str, file_id: int) -> Any`

Get a session file with its contents.

`GET /api/v4/ai/duo_workflows/workflows/{workflow_id}/session_files/{file_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_ai_duo_workflows_workflows_session_files_raw(workflow_id: str, file_id: int) -> Any`

Download a session file.

`GET /api/v4/ai/duo_workflows/workflows/{workflow_id}/session_files/{file_id}/raw`

- Flags: read-only
- A step that uses it is safe: yes

### `post_ai_duo_workflows_workflows_resume(workflow_id: str, body: dict[str, typing.Any]) -> Any`

Resume a paused or idle workflow.

`POST /api/v4/ai/duo_workflows/workflows/{workflow_id}/resume`

- Flags: neither
- A step that uses it is safe: no

### `post_ai_duo_workflows_workflows_restart(workflow_id: str) -> Any`

Restart a failed or stopped workflow as a new session.

`POST /api/v4/ai/duo_workflows/workflows/{workflow_id}/restart`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_merge_requests_suggested_reviewers(id: str | int, merge_request_iid: int, body: dict[str, typing.Any]) -> Any`

Set the AI-recommended reviewers for a merge request.

`POST /api/v4/projects/{id}/merge_requests/{merge_request_iid}/suggested_reviewers`

- Flags: neither
- A step that uses it is safe: no
