# Driver `gitlab`: Packages: Cargo

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_packages_cargo_config_json(id: str | int) -> Any`

Get config.json.

`GET /api/v4/projects/{id}/packages/cargo/config.json`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_cargo_1_by_package_name(id: str | int, package_name: str) -> Any`

Get the sparse index for a Cargo crate (1-character name).

`GET /api/v4/projects/{id}/packages/cargo/1/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_cargo_2_by_package_name(id: str | int, package_name: str) -> Any`

Get the sparse index for a Cargo crate (2-character name).

`GET /api/v4/projects/{id}/packages/cargo/2/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_cargo_3_by_package_name(id: str | int, first_char: str, package_name: str) -> Any`

Get the sparse index for a Cargo crate (3-character name).

`GET /api/v4/projects/{id}/packages/cargo/3/{first_char}/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_cargo_by_package_name(id: str | int, prefix_1: str, prefix_2: str, package_name: str) -> Any`

Get the sparse index for a Cargo crate (4+ character name).

`GET /api/v4/projects/{id}/packages/cargo/{prefix_1}/{prefix_2}/{package_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_packages_cargo_download(id: str | int, package_name: str, package_version: str) -> Any`

Download a Cargo crate.

`GET /api/v4/projects/{id}/packages/cargo/{package_name}/{package_version}/download`

- Flags: read-only
- A step that uses it is safe: yes

### `put_projects_packages_cargo_api_v1_crates_new(id: str | int, body: dict[str, typing.Any]) -> Any`

Publish a Cargo crate.

`PUT /api/v4/projects/{id}/packages/cargo/api/v1/crates/new`

- Flags: idempotent
- A step that uses it is safe: yes
