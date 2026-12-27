# Driver `gitlab`: MLOps

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_ml_mlflow_api_2_0_mlflow_artifacts_artifacts(id: str | int, path: str | None = None) -> Any`

MLflow artifact API.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow-artifacts/artifacts`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_ml_mlflow_api_2_0_mlflow_artifacts_artifacts_by_file_path(id: str | int, model_version: str, file_path: str) -> Any`

Get MLflow artifact file.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow-artifacts/artifacts/{model_version}/{file_path}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_ml_mlflow_api_2_0_mlflow_registered_models_create(id: str | int, body: dict[str, typing.Any]) -> Any`

Creates a Registered Model.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/registered-models/create`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_ml_mlflow_api_2_0_mlflow_registered_models_get(id: str | int, name: str | None = None) -> Any`

Fetch a Registered Model by Name.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/registered-models/get`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_projects_ml_mlflow_api_2_0_mlflow_registered_models_update(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update a Registered Model by Name.

`PATCH /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/registered-models/update`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_registered_models_get_latest_versions(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Fetch the latest Model Version for the given Registered Model Name.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/registered-models/get-latest-versions`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_ml_mlflow_api_2_0_mlflow_registered_models_delete(id: str | int, name: str | None = None) -> Any`

Delete a Registered Model by Name.

`DELETE /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/registered-models/delete`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_ml_mlflow_api_2_0_mlflow_registered_models_search(id: str | int, filter: str | None = None, max_results: int | None = None, order_by: str | list[str] | None = None, page_token: str | None = None) -> Any`

Search Registered Models within a project.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/registered-models/search`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_ml_mlflow_api_2_0_mlflow_registered_models_alias(id: str | int, name: str | None = None, alias: str | None = None) -> Any`

Gets a Model Version by alias.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/registered-models/alias`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_ml_mlflow_api_2_0_mlflow_runs_create(id: str | int, body: dict[str, typing.Any]) -> Any`

Creates a Run.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/runs/create`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_ml_mlflow_api_2_0_mlflow_runs_get(id: str | int, run_id: str, run_uuid: str | None = None) -> Any`

Gets an MLFlow Run, which maps to GitLab Candidates.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/runs/get`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_ml_mlflow_api_2_0_mlflow_runs_search(id: str | int, body: dict[str, typing.Any]) -> Any`

Searches runs/candidates within a project.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/runs/search`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_runs_update(id: str | int, body: dict[str, typing.Any]) -> Any`

Updates a Run.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/runs/update`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_runs_log_metric(id: str | int, body: dict[str, typing.Any]) -> Any`

Logs a metric to a run.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/runs/log-metric`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_runs_log_parameter(id: str | int, body: dict[str, typing.Any]) -> Any`

Logs a parameter to a run.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/runs/log-parameter`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_runs_set_tag(id: str | int, body: dict[str, typing.Any]) -> Any`

Sets a tag for a run.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/runs/set-tag`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_runs_log_batch(id: str | int, body: dict[str, typing.Any]) -> Any`

Logs multiple parameters and metrics.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/runs/log-batch`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_runs_delete(id: str | int, body: dict[str, typing.Any]) -> Any`

Delete a run.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/runs/delete`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_model_versions_create(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Creates a Model Version.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/model-versions/create`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_ml_mlflow_api_2_0_mlflow_model_versions_get_download_uri(id: str | int, name: str, version: int) -> Any`

Fetch the download URI for the model version.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/model-versions/get-download-uri`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_ml_mlflow_api_2_0_mlflow_model_versions_get(id: str | int, name: str, version: str) -> Any`

Fetch model version by name and version.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/model-versions/get`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_projects_ml_mlflow_api_2_0_mlflow_model_versions_update(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Updates a Model Version.

`PATCH /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/model-versions/update`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_ml_mlflow_api_2_0_mlflow_metrics_get_history(id: str | int, run_id: str, metric_key: str, max_results: int | None = None, page_token: str | None = None) -> Any`

Gets metric history for a run.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/metrics/get-history`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_ml_mlflow_api_2_0_mlflow_experiments_get(id: str | int, experiment_id: str | None = None) -> Any`

Fetch experiment by experiment_id.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/experiments/get`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_ml_mlflow_api_2_0_mlflow_experiments_get_by_name(id: str | int, experiment_name: str | None = None) -> Any`

Fetch experiment by experiment_name.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/experiments/get-by-name`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_ml_mlflow_api_2_0_mlflow_experiments_list(id: str | int, max_results: int | None = None, page_token: str | None = None) -> Any`

List experiments.

`GET /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/experiments/list`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_ml_mlflow_api_2_0_mlflow_experiments_search(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Search experiments.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/experiments/search`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_experiments_create(id: str | int, body: dict[str, typing.Any]) -> Any`

Create experiment.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/experiments/create`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_experiments_set_experiment_tag(id: str | int, body: dict[str, typing.Any]) -> Any`

Sets a tag for an experiment.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/experiments/set-experiment-tag`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_ml_mlflow_api_2_0_mlflow_experiments_delete(id: str | int, body: dict[str, typing.Any]) -> Any`

Delete an experiment.

`POST /api/v4/projects/{id}/ml/mlflow/api/2.0/mlflow/experiments/delete`

- Flags: neither
- A step that uses it is safe: no
