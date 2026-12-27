# Driver `gitlab`: GitLab Pages

[All groups](driver-gitlab.md)

## Capabilities

### `get_pages_domains(domain: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all Pages domains.

`GET /api/v4/pages/domains`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_pages_domains(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all Pages domains in a project.

`GET /api/v4/projects/{id}/pages/domains`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_pages_domains(id: str | int, body: dict[str, typing.Any]) -> Any`

Create Pages domain.

`POST /api/v4/projects/{id}/pages/domains`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_pages_domains_by_domain(id: str | int, domain: str) -> Any`

Retrieve a Pages domain.

`GET /api/v4/projects/{id}/pages/domains/{domain}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_pages_domains_by_domain(id: str | int, domain: str, body: dict[str, typing.Any] | None = None) -> Any`

Update Pages domain.

`PUT /api/v4/projects/{id}/pages/domains/{domain}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_pages_domains_by_domain(id: str | int, domain: str) -> Any`

Delete Pages domain.

`DELETE /api/v4/projects/{id}/pages/domains/{domain}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_projects_pages_domains_verify(id: str | int, domain: str) -> Any`

Verify Pages domain.

`PUT /api/v4/projects/{id}/pages/domains/{domain}/verify`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_pages(id: str | int) -> Any`

Unpublish Pages.

`DELETE /api/v4/projects/{id}/pages`

- Flags: idempotent
- A step that uses it is safe: yes

### `patch_projects_pages(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Update Pages settings for a project.

`PATCH /api/v4/projects/{id}/pages`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_pages(id: str | int) -> Any`

Retrieve Pages settings for a project.

`GET /api/v4/projects/{id}/pages`

- Flags: read-only
- A step that uses it is safe: yes
