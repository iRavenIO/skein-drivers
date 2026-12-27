# Driver `gitlab`: Licenses

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_managed_licenses(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all software license policies.

`GET /api/v4/projects/{id}/managed_licenses`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_managed_licenses(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a software license policy.

`POST /api/v4/projects/{id}/managed_licenses`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_managed_licenses_by_managed_license_id(id: str | int, managed_license_id: str) -> Any`

Retrieve a software license policy.

`GET /api/v4/projects/{id}/managed_licenses/{managed_license_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_projects_managed_licenses_by_managed_license_id(id: str | int, managed_license_id: str, body: dict[str, typing.Any] | None = None) -> Any`

Update a software license policy.

`PATCH /api/v4/projects/{id}/managed_licenses/{managed_license_id}`

- Flags: neither
- A step that uses it is safe: no

### `delete_projects_managed_licenses_by_managed_license_id(id: str | int, managed_license_id: str) -> Any`

Delete a software license policy.

`DELETE /api/v4/projects/{id}/managed_licenses/{managed_license_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_license() -> Any`

Retrieve license information.

`GET /api/v4/license`

- Flags: read-only
- A step that uses it is safe: yes

### `post_license(body: dict[str, typing.Any]) -> Any`

Create a license.

`POST /api/v4/license`

- Flags: neither
- A step that uses it is safe: no

### `get_license_usage_export() -> Any`

Download license usage data.

`GET /api/v4/license/usage_export`

- Flags: read-only
- A step that uses it is safe: yes

### `get_license_by_id(id: int) -> Any`

Retrieve a license.

`GET /api/v4/license/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_license_by_id(id: int) -> Any`

Delete a license.

`DELETE /api/v4/license/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_license_refresh_billable_users(id: int) -> Any`

Trigger recalculation of billable users.

`PUT /api/v4/license/{id}/refresh_billable_users`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_licenses() -> Any`

List all licenses.

`GET /api/v4/licenses`

- Flags: read-only
- A step that uses it is safe: yes
