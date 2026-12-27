# Driver `gitlab`: Cluster agents

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_cluster_agents_url_configurations(id: str | int, agent_id: int) -> Any`

List all agent URL configurations.

`GET /api/v4/projects/{id}/cluster_agents/{agent_id}/url_configurations`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_cluster_agents_url_configurations(id: str | int, agent_id: int, body: dict[str, typing.Any]) -> Any`

Create an agent URL configuration.

`POST /api/v4/projects/{id}/cluster_agents/{agent_id}/url_configurations`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_cluster_agents_url_configurations_by_url_configuration_id(id: str | int, agent_id: int, url_configuration_id: int) -> Any`

Retrieve an agent URL configuration.

`GET /api/v4/projects/{id}/cluster_agents/{agent_id}/url_configurations/{url_configuration_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_cluster_agents_url_configurations_by_url_configuration_id(id: str | int, agent_id: int, url_configuration_id: int) -> Any`

Delete an agent URL configuration.

`DELETE /api/v4/projects/{id}/cluster_agents/{agent_id}/url_configurations/{url_configuration_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_cluster_agents(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all agents.

`GET /api/v4/projects/{id}/cluster_agents`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_cluster_agents(id: str | int, body: dict[str, typing.Any]) -> Any`

Create an agent.

`POST /api/v4/projects/{id}/cluster_agents`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_cluster_agents_by_agent_id(id: str | int, agent_id: int) -> Any`

Retrieve details on an agent.

`GET /api/v4/projects/{id}/cluster_agents/{agent_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_cluster_agents_by_agent_id(id: str | int, agent_id: int) -> Any`

Delete an agent.

`DELETE /api/v4/projects/{id}/cluster_agents/{agent_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_cluster_agents_tokens(id: str | int, agent_id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all agent tokens.

`GET /api/v4/projects/{id}/cluster_agents/{agent_id}/tokens`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_cluster_agents_tokens(id: str | int, agent_id: int, body: dict[str, typing.Any]) -> Any`

Create an agent token.

`POST /api/v4/projects/{id}/cluster_agents/{agent_id}/tokens`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_cluster_agents_tokens_by_token_id(id: str | int, agent_id: int, token_id: int) -> Any`

Retrieve an agent token.

`GET /api/v4/projects/{id}/cluster_agents/{agent_id}/tokens/{token_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_cluster_agents_tokens_by_token_id(id: str | int, agent_id: int, token_id: int) -> Any`

Revoke an agent token.

`DELETE /api/v4/projects/{id}/cluster_agents/{agent_id}/tokens/{token_id}`

- Flags: idempotent
- A step that uses it is safe: yes
