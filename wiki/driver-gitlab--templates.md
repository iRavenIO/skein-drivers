# Driver `gitlab`: Templates

[All groups](driver-gitlab.md)

## Capabilities

### `get_templates_licenses(popular: bool | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all license templates.

`GET /api/v4/templates/licenses`

- Flags: read-only
- A step that uses it is safe: yes

### `get_templates_licenses_by_name(name: str, project: str | None = None, fullname: str | None = None) -> Any`

Retrieve a license template.

`GET /api/v4/templates/licenses/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_templates_gitignores(page: int | None = None, per_page: int | None = None) -> Any`

List all .gitignore templates.

`GET /api/v4/templates/gitignores`

- Flags: read-only
- A step that uses it is safe: yes

### `get_templates_gitignores_by_name(name: str) -> Any`

Retrieve a .gitignore template.

`GET /api/v4/templates/gitignores/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_templates_gitlab_ci_ymls(page: int | None = None, per_page: int | None = None) -> Any`

List all GitLab CI/CD YAML templates.

`GET /api/v4/templates/gitlab_ci_ymls`

- Flags: read-only
- A step that uses it is safe: yes

### `get_templates_gitlab_ci_ymls_by_name(name: str) -> Any`

Retrieve a GitLab CI/CD YAML template.

`GET /api/v4/templates/gitlab_ci_ymls/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_templates_dockerfiles(page: int | None = None, per_page: int | None = None) -> Any`

List all Dockerfile templates.

`GET /api/v4/templates/dockerfiles`

- Flags: read-only
- A step that uses it is safe: yes

### `get_templates_dockerfiles_by_name(name: str) -> Any`

Retrieve a Dockerfile template.

`GET /api/v4/templates/dockerfiles/{name}`

- Flags: read-only
- A step that uses it is safe: yes
