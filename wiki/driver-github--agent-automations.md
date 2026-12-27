# Driver `github`: agent-automations

[All groups](driver-github.md)

## Capabilities

### `agent_automations_list_automations(page: int | None = None, per_page: int | None = None, type: str | None = None) -> Any`

List automations for user.

`GET /agents/automations`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_list_repo_automation_tags(owner: str, repo: str, page: int | None = None, per_page: int | None = None) -> Any`

List automation tags in a repository.

`GET /agents/repos/{owner}/{repo}/automation-tags`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_create_repo_automation_tag(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create an automation tag in a repository.

`POST /agents/repos/{owner}/{repo}/automation-tags`

- Flags: neither
- A step that uses it is safe: no

### `agent_automations_get_repo_automation_tag(owner: str, repo: str, tag_id: str) -> Any`

Get an automation tag in a repository.

`GET /agents/repos/{owner}/{repo}/automation-tags/{tag_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_update_repo_automation_tag(owner: str, repo: str, tag_id: str, body: dict[str, typing.Any]) -> Any`

Update an automation tag in a repository.

`PATCH /agents/repos/{owner}/{repo}/automation-tags/{tag_id}`

- Flags: neither
- A step that uses it is safe: no

### `agent_automations_delete_repo_automation_tag(owner: str, repo: str, tag_id: str, expected_tag_version: str) -> Any`

Delete an automation tag in a repository.

`DELETE /agents/repos/{owner}/{repo}/automation-tags/{tag_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agent_automations_list_repo_automations(owner: str, repo: str, page: int | None = None, per_page: int | None = None, type: str | None = None, tag_id: str | None = None, is_tag_membership_included: bool | None = None) -> Any`

List automations for a repository.

`GET /agents/repos/{owner}/{repo}/automations`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_create_repo_automation(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create an automation for a repository.

`POST /agents/repos/{owner}/{repo}/automations`

- Flags: neither
- A step that uses it is safe: no

### `agent_automations_list_available_repo_automation_tools(owner: str, repo: str) -> Any`

List available automation tools for a repository.

`GET /agents/repos/{owner}/{repo}/automations/available-tools`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_list_available_repo_automation_triggers(owner: str, repo: str) -> Any`

List available automation triggers for a repository.

`GET /agents/repos/{owner}/{repo}/automations/available-triggers`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_get_repo_automation_configuration(owner: str, repo: str) -> Any`

Get repository automation configuration.

`GET /agents/repos/{owner}/{repo}/automations/configuration`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_get_repo_automation(owner: str, repo: str, automation_id: str, is_tag_membership_included: bool | None = None) -> Any`

Get an automation.

`GET /agents/repos/{owner}/{repo}/automations/{automation_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_edit_repo_automation(owner: str, repo: str, automation_id: str, body: dict[str, typing.Any]) -> Any`

Update an automation.

`PATCH /agents/repos/{owner}/{repo}/automations/{automation_id}`

- Flags: neither
- A step that uses it is safe: no

### `agent_automations_delete_repo_automation(owner: str, repo: str, automation_id: str) -> Any`

Delete an automation.

`DELETE /agents/repos/{owner}/{repo}/automations/{automation_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agent_automations_list_automation_revisions(owner: str, repo: str, automation_id: str, cursor: str | None = None, per_page: int | None = None) -> Any`

List revisions for an automation.

`GET /agents/repos/{owner}/{repo}/automations/{automation_id}/revisions`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_get_automation_revision(owner: str, repo: str, automation_id: str, revision_id: str) -> Any`

Get an automation revision.

`GET /agents/repos/{owner}/{repo}/automations/{automation_id}/revisions/{revision_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_attach_automation_tag(owner: str, repo: str, automation_id: str, tag_id: str, body: dict[str, typing.Any]) -> Any`

Attach an automation tag.

`PUT /agents/repos/{owner}/{repo}/automations/{automation_id}/tags/{tag_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agent_automations_detach_automation_tag(owner: str, repo: str, automation_id: str, tag_id: str, expected_tag_membership_version: str) -> Any`

Detach an automation tag.

`DELETE /agents/repos/{owner}/{repo}/automations/{automation_id}/tags/{tag_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `agent_automations_list_repo_automation_tasks(owner: str, repo: str, automation_id: str, per_page: int | None = None, page: int | None = None, sort: str | None = None, direction: str | None = None, state: str | None = None, is_archived: bool | None = None) -> Any`

List tasks for an automation in a repository.

`GET /agents/repos/{owner}/{repo}/automations/{automation_id}/tasks`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_automations_create_repo_automation_task(owner: str, repo: str, automation_id: str, body: dict[str, typing.Any]) -> Any`

Run an automation.

`POST /agents/repos/{owner}/{repo}/automations/{automation_id}/tasks`

- Flags: neither
- A step that uses it is safe: no
