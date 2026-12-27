# Driver `gitlab`: Agents

[All groups](driver-gitlab.md)

## Capabilities

### `get_job_allowed_agents() -> Any`

List all GitLab agents for Kubernetes by job token.

`GET /api/v4/job/allowed_agents`

- Flags: read-only
- A step that uses it is safe: yes
