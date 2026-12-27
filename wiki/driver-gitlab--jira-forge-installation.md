# Driver `gitlab`: Jira forge installation

[All groups](driver-gitlab.md)

## Capabilities

### `put_integrations_jira_forge_installation(body: dict[str, typing.Any] | None = None) -> Any`

Update the GitLab for Jira (Forge) installation instance URL.

`PUT /api/v4/integrations/jira_forge/installation`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_integrations_jira_forge_installation() -> Any`

Destroy the GitLab for Jira (Forge) installation on app uninstall.

`DELETE /api/v4/integrations/jira_forge/installation`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_integrations_jira_forge_installation_forge_token() -> Any`

Register the GitLab for Jira (Forge) system token for direct dev-info sync.

`POST /api/v4/integrations/jira_forge/installation/forge_token`

- Flags: neither
- A step that uses it is safe: no
