# Driver `gitlab`: ML Model Registry

[All groups](driver-gitlab.md)

## Capabilities

### `put_projects_by_id_packages_ml_models_by_model_version_id_files_by_file_name_authorize(id: str | int, model_version_id: str, file_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Workhorse authorize model package file.

`PUT /api/v4/projects/{id}/packages/ml_models/{model_version_id}/files/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_by_id_packages_ml_models_by_model_version_id_files_by_path_by_file_name_authorize(id: str | int, model_version_id: str, path: str, file_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Workhorse authorize model package file.

`PUT /api/v4/projects/{id}/packages/ml_models/{model_version_id}/files/{path}/{file_name}/authorize`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_by_id_packages_ml_models_by_model_version_id_files_by_file_name(id: str | int, model_version_id: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Workhorse upload model package file.

`PUT /api/v4/projects/{id}/packages/ml_models/{model_version_id}/files/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_by_id_packages_ml_models_by_model_version_id_files_by_file_name(id: str | int, model_version_id: str, file_name: str, status: str | None = None) -> Any`

Download an ml_model package file.

`GET /api/v4/projects/{id}/packages/ml_models/{model_version_id}/files/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_by_id_packages_ml_models_by_model_version_id_files_by_path_by_file_name(id: str | int, model_version_id: str, path: str, file_name: str, body: dict[str, typing.Any]) -> Any`

Workhorse upload model package file.

`PUT /api/v4/projects/{id}/packages/ml_models/{model_version_id}/files/{path}/{file_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_by_id_packages_ml_models_by_model_version_id_files_by_path_by_file_name(id: str | int, model_version_id: str, path: str, file_name: str, status: str | None = None) -> Any`

Download an ml_model package file.

`GET /api/v4/projects/{id}/packages/ml_models/{model_version_id}/files/{path}/{file_name}`

- Flags: read-only
- A step that uses it is safe: yes
