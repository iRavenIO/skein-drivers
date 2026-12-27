# Driver `gitlab`: Terraform

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_terraform_state_versions_by_serial(id: str | int, name: str, serial: int) -> Any`

Retrieve a Terraform state version.

`GET /api/v4/projects/{id}/terraform/state/{name}/versions/{serial}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_projects_terraform_state_versions_by_serial(id: str | int, name: str, serial: int) -> Any`

Delete a Terraform state version.

`DELETE /api/v4/projects/{id}/terraform/state/{name}/versions/{serial}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_terraform_state_by_name(id: str | int, name: str, id_query: str | None = None) -> Any`

Retrieve a Terraform state.

`GET /api/v4/projects/{id}/terraform/state/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_terraform_state_by_name(id: str | int, name: str, body: dict[str, typing.Any]) -> Any`

Create or update a Terraform state.

`POST /api/v4/projects/{id}/terraform/state/{name}`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_terraform_state_by_name(id: str | int, name: str) -> Any`

Delete a Terraform state.

`DELETE /api/v4/projects/{id}/terraform/state/{name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_terraform_state_authorize(id: str | int, name: str) -> Any`

Authorize Terraform state upload.

`POST /api/v4/projects/{id}/terraform/state/{name}/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_terraform_state_lock(id: str | int, name: str, body: dict[str, typing.Any]) -> Any`

Lock a Terraform state.

`POST /api/v4/projects/{id}/terraform/state/{name}/lock`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_terraform_state_lock(id: str | int, name: str, id_query: str | None = None) -> Any`

Unlock a Terraform state.

`DELETE /api/v4/projects/{id}/terraform/state/{name}/lock`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_packages_terraform_modules_by_module_system(id: str | int, module_name: str, module_system: str, terraform_get: str | None = None) -> Any`

Download the latest version of a module.

`GET /api/v4/projects/{id}/packages/terraform/modules/{module_name}/{module_system}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_terraform_modules_by_module_version(id: str | int, module_name: str, module_system: str, module_version: str, terraform_get: str | None = None) -> Any`

Download a specific version of a module.

`GET /api/v4/projects/{id}/packages/terraform/modules/{module_name}/{module_system}/{module_version}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_terraform_modules_file_authorize(id: str | int, module_name: str, module_system: str, module_version: str) -> Any`

Workhorse authorize Terraform Module package file.

`PUT /api/v4/projects/{id}/packages/terraform/modules/{module_name}/{module_system}/{module_version}/file/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_packages_terraform_modules_file(id: str | int, module_name: str, module_system: str, module_version: str, body: dict[str, typing.Any]) -> Any`

Upload Terraform Module package file.

`PUT /api/v4/projects/{id}/packages/terraform/modules/{module_name}/{module_system}/{module_version}/file`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_packages_terraform_modules_v1_versions(module_namespace: str, module_name: str, module_system: str) -> Any`

List all available versions for a module.

`GET /api/v4/packages/terraform/modules/v1/{module_namespace}/{module_name}/{module_system}/versions`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_terraform_modules_v1_by_module_namespace_by_module_name_by_module_system_download(module_namespace: str, module_name: str, module_system: str) -> Any`

Retrieve download URL for latest module version.

`GET /api/v4/packages/terraform/modules/v1/{module_namespace}/{module_name}/{module_system}/download`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_terraform_modules_v1_by_module_system(module_namespace: str, module_name: str, module_system: str) -> Any`

Retrieve latest version for a module.

`GET /api/v4/packages/terraform/modules/v1/{module_namespace}/{module_name}/{module_system}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_terraform_modules_v1_by_module_namespace_by_module_name_by_module_system_by_module_version_download(module_namespace: str, module_name: str, module_system: str, module_version: str) -> Any`

Get download location for specific version of a module.

`GET /api/v4/packages/terraform/modules/v1/{module_namespace}/{module_name}/{module_system}/{module_version}/download`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_terraform_modules_v1_file(module_namespace: str, module_name: str, module_system: str, module_version: str) -> Any`

Download specific version of a module.

`GET /api/v4/packages/terraform/modules/v1/{module_namespace}/{module_name}/{module_system}/{module_version}/file`

- Flags: read-only
- A step that uses it is safe: yes

### `get_packages_terraform_modules_v1_by_module_version(module_namespace: str, module_name: str, module_system: str, module_version: str) -> Any`

Get details about specific version of a module.

`GET /api/v4/packages/terraform/modules/v1/{module_namespace}/{module_name}/{module_system}/{module_version}`

- Flags: read-only
- A step that uses it is safe: yes
