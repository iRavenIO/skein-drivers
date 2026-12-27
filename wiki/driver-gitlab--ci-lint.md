# Driver `gitlab`: CI lint

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_ci_lint(id: str | int, sha: str | None = None, content_ref: str | None = None, dry_run: bool | None = None, include_jobs: bool | None = None, ref: str | None = None, dry_run_ref: str | None = None) -> Any`

Validate existing CI/CD configuration.

`GET /api/v4/projects/{id}/ci/lint`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_ci_lint(id: str | int, body: dict[str, typing.Any]) -> Any`

Validate a CI/CD configuration.

`POST /api/v4/projects/{id}/ci/lint`

- Flags: neither
- A step that uses it is safe: no
