# Driver `gitlab`: Project import

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_import_authorize() -> Any`

Workhorse authorize the project import upload.

`POST /api/v4/projects/import/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_import(body: dict[str, typing.Any]) -> Any`

Import a project from a local archive.

`POST /api/v4/projects/import`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_import(id: str | int) -> Any`

Retrieve the status of a project import.

`GET /api/v4/projects/{id}/import`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_import_git(id: str | int, body: dict[str, typing.Any]) -> Any`

Import a project from a Git URL.

`POST /api/v4/projects/{id}/import/git`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_remote_import(body: dict[str, typing.Any]) -> Any`

Import a project from a remote archive.

`POST /api/v4/projects/remote-import`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_import_relation_authorize() -> Any`

Authorize project relation import.

`POST /api/v4/projects/import-relation/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_import_relation(body: dict[str, typing.Any]) -> Any`

Import project resources.

`POST /api/v4/projects/import-relation`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_relation_imports(id: str | int) -> Any`

Retrieve the status of a project resource import.

`GET /api/v4/projects/{id}/relation-imports`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_remote_import_s3(body: dict[str, typing.Any]) -> Any`

Import a project from an AWS S3 bucket.

`POST /api/v4/projects/remote-import-s3`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_export(id: str | int) -> Any`

Retrieve the status of a project export.

`GET /api/v4/projects/{id}/export`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_export(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Export a project.

`POST /api/v4/projects/{id}/export`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_export_download(id: str | int) -> Any`

Download a project export.

`GET /api/v4/projects/{id}/export/download`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_export_relations(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Schedule a relations export for a project.

`POST /api/v4/projects/{id}/export_relations`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_export_relations_download(id: str | int, relation: str, batched: bool | None = None, batch_number: int | None = None) -> Any`

Download a relations export for a project.

`GET /api/v4/projects/{id}/export_relations/download`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_export_relations_status(id: str | int, relation: str | None = None) -> Any`

Retrieve the status of an relations export for a project.

`GET /api/v4/projects/{id}/export_relations/status`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_github_webhooks(id: int) -> Any`

Receive a GitHub webhook delivery for an OAuth-connected repository.

`POST /api/v4/projects/{id}/github/webhooks`

- Flags: neither
- A step that uses it is safe: no

### `post_import_github(body: dict[str, typing.Any]) -> Any`

Import a repository from GitHub.

`POST /api/v4/import/github`

- Flags: neither
- A step that uses it is safe: no

### `post_import_github_cancel(body: dict[str, typing.Any]) -> Any`

Cancel a GitHub project import.

`POST /api/v4/import/github/cancel`

- Flags: neither
- A step that uses it is safe: no

### `post_projects_import_github_sync_restore(id: str | int, body: dict[str, typing.Any]) -> Any`

Restore GitHub updates with a new personal access token.

`POST /api/v4/projects/{id}/import/github/sync/restore`

- Flags: neither
- A step that uses it is safe: no

### `post_import_bitbucket_server(body: dict[str, typing.Any]) -> Any`

Import repository from Bitbucket Server.

`POST /api/v4/import/bitbucket_server`

- Flags: neither
- A step that uses it is safe: no

### `post_import_bitbucket(body: dict[str, typing.Any]) -> Any`

Import repository from Bitbucket Cloud.

`POST /api/v4/import/bitbucket`

- Flags: neither
- A step that uses it is safe: no
