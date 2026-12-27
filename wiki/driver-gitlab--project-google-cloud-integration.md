# Driver `gitlab`: Project Google Cloud integration

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_google_cloud_setup_integrations_sh(id: str | int, enable_google_cloud_artifact_registry: bool | None = None, google_cloud_artifact_registry_project_id: str | None = None) -> Any`

Retrieve setup script for Google Cloud integration.

`GET /api/v4/projects/{id}/google_cloud/setup/integrations.sh`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_google_cloud_setup_runner_deployment_project_sh(id: str | int, google_cloud_project_id: str) -> Any`

Retrieve configuration script for Google Cloud runner provisioning.

`GET /api/v4/projects/{id}/google_cloud/setup/runner_deployment_project.sh`

- Flags: read-only
- A step that uses it is safe: yes
