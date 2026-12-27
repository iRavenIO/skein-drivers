# Driver `github`: agent-merge

[All groups](driver-github.md)

## Capabilities

### `agent_merge_get_agent_merge_enrollment(owner: str, repo: str, pull_number: int) -> Any`

Get Agent Merge configuration for a pull request.

`GET /agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge`

- Flags: read-only
- A step that uses it is safe: yes

### `agent_merge_put_agent_merge_enrollment(owner: str, repo: str, pull_number: int, body: dict[str, typing.Any]) -> Any`

Update Agent Merge configuration for a pull request.

`PUT /agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge`

- Flags: idempotent
- A step that uses it is safe: yes

### `agent_merge_delete_agent_merge_enrollment(owner: str, repo: str, pull_number: int) -> Any`

Disable Agent Merge for a pull request.

`DELETE /agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge`

- Flags: idempotent
- A step that uses it is safe: yes
