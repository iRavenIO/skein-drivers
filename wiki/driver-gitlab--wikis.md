# Driver `gitlab`: Wikis

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_wikis(id: str | int, with_content: bool | None = None) -> Any`

List all wiki pages for a group.

`GET /api/v4/groups/{id}/wikis`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_wikis(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a wiki page for a group.

`POST /api/v4/groups/{id}/wikis`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_wikis_by_slug(id: str | int, slug: str, version: str | None = None, render_html: bool | None = None) -> Any`

Retrieve a wiki page for a group.

`GET /api/v4/groups/{id}/wikis/{slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_groups_wikis_by_slug(id: str | int, slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a wiki page for a group.

`PUT /api/v4/groups/{id}/wikis/{slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_wikis_by_slug(id: str | int, slug: str) -> Any`

Delete a wiki page for a group.

`DELETE /api/v4/groups/{id}/wikis/{slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_groups_wikis_attachments(id: str | int, body: dict[str, typing.Any]) -> Any`

Upload an attachment to a group wiki.

`POST /api/v4/groups/{id}/wikis/attachments`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_wikis(id: str | int, with_content: bool | None = None) -> Any`

List all wiki pages for a project.

`GET /api/v4/projects/{id}/wikis`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_wikis(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a wiki page for a project.

`POST /api/v4/projects/{id}/wikis`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_wikis_by_slug(id: str | int, slug: str, version: str | None = None, render_html: bool | None = None) -> Any`

Retrieve a wiki page for a project.

`GET /api/v4/projects/{id}/wikis/{slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_wikis_by_slug(id: str | int, slug: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a wiki page for a project.

`PUT /api/v4/projects/{id}/wikis/{slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_wikis_by_slug(id: str | int, slug: str) -> Any`

Delete a wiki page for a project.

`DELETE /api/v4/projects/{id}/wikis/{slug}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_projects_wikis_attachments(id: str | int, body: dict[str, typing.Any]) -> Any`

Upload an attachment to a project wiki.

`POST /api/v4/projects/{id}/wikis/attachments`

- Flags: neither
- A step that uses it is safe: no
