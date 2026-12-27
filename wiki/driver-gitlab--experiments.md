# Driver `gitlab`: Experiments

[All groups](driver-gitlab.md)

## Capabilities

### `get_experiments() -> Any`

List all experiments.

`GET /api/v4/experiments`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_experiments_cache(name: str) -> Any`

Delete cached assignments for an experiment.

`DELETE /api/v4/experiments/{name}/cache`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_experiments_assignments(experiment_name: str, context: dict[str, typing.Any] | None = None) -> Any`

Get current variant assignment for an experiment context.

`GET /api/v4/experiments/{experiment_name}/assignments`

- Flags: read-only
- A step that uses it is safe: yes

### `post_experiments_assignments(experiment_name: str, body: dict[str, typing.Any]) -> Any`

Force a variant assignment for an experiment context.

`POST /api/v4/experiments/{experiment_name}/assignments`

- Flags: neither
- A step that uses it is safe: no

### `delete_experiments_assignments(experiment_name: str, context: dict[str, typing.Any] | None = None) -> Any`

Clear a variant assignment for an experiment context.

`DELETE /api/v4/experiments/{experiment_name}/assignments`

- Flags: idempotent
- A step that uses it is safe: yes
