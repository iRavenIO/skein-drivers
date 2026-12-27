# Driver `gitlab`: Jira forge subscriptions

[All groups](driver-gitlab.md)

## Capabilities

### `post_integrations_jira_forge_subscriptions(body: dict[str, typing.Any]) -> Any`

Create a GitLab for Jira (Forge) namespace subscription.

`POST /api/v4/integrations/jira_forge/subscriptions`

- Flags: neither
- A step that uses it is safe: no

### `get_integrations_jira_forge_subscriptions() -> Any`

List GitLab for Jira (Forge) namespace subscriptions.

`GET /api/v4/integrations/jira_forge/subscriptions`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_integrations_jira_forge_subscriptions_by_id(id: int) -> Any`

Delete a GitLab for Jira (Forge) namespace subscription.

`DELETE /api/v4/integrations/jira_forge/subscriptions/{id}`

- Flags: idempotent
- A step that uses it is safe: yes
