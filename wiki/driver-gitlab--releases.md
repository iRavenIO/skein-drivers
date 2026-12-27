# Driver `gitlab`: Releases

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_releases_assets_links(id: str | int, tag_name: str, page: int | None = None, per_page: int | None = None) -> Any`

List all release links.

`GET /api/v4/projects/{id}/releases/{tag_name}/assets/links`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_releases_assets_links(id: str | int, tag_name: str, body: dict[str, typing.Any]) -> Any`

Create a release link.

`POST /api/v4/projects/{id}/releases/{tag_name}/assets/links`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_releases_assets_links_by_link_id(id: str | int, tag_name: str, link_id: int) -> Any`

Retrieve a release link.

`GET /api/v4/projects/{id}/releases/{tag_name}/assets/links/{link_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_releases_assets_links_by_link_id(id: str | int, tag_name: str, link_id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a release link.

`PUT /api/v4/projects/{id}/releases/{tag_name}/assets/links/{link_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_releases_assets_links_by_link_id(id: str | int, tag_name: str, link_id: int) -> Any`

Delete a release link.

`DELETE /api/v4/projects/{id}/releases/{tag_name}/assets/links/{link_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_releases(id: str | int, sort: str | None = None, simple: bool | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all releases in a group.

`GET /api/v4/groups/{id}/releases`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_releases(id: str | int, page: int | None = None, per_page: int | None = None, order_by: str | None = None, sort: str | None = None, include_html_description: bool | None = None, updated_before: str | None = None, updated_after: str | None = None) -> Any`

List all releases in a project.

`GET /api/v4/projects/{id}/releases`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_releases(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a release.

`POST /api/v4/projects/{id}/releases`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_releases_by_tag_name(id: str | int, tag_name: str, include_html_description: bool | None = None) -> Any`

Retrieve a release by tag name.

`GET /api/v4/projects/{id}/releases/{tag_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_releases_by_tag_name(id: str | int, tag_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a release.

`PUT /api/v4/projects/{id}/releases/{tag_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_projects_releases_by_tag_name(id: str | int, tag_name: str) -> Any`

Delete a release.

`DELETE /api/v4/projects/{id}/releases/{tag_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_releases_downloads_by_direct_asset_path(id: str | int, tag_name: str, direct_asset_path: str) -> Any`

Download a project release asset file.

`GET /api/v4/projects/{id}/releases/{tag_name}/downloads/{direct_asset_path}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_releases_permalink_latest(id: str | int) -> Any`

Get the latest project release.

`GET /api/v4/projects/{id}/releases/permalink/latest`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_releases_permalink_latest_by_suffix_path(id: str | int, suffix_path: str) -> Any`

Get the latest project release.

`GET /api/v4/projects/{id}/releases/permalink/latest/{suffix_path}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_releases_evidence(id: str | int, tag_name: str) -> Any`

Generate release evidence.

`POST /api/v4/projects/{id}/releases/{tag_name}/evidence`

- Flags: neither
- A step that uses it is safe: no
