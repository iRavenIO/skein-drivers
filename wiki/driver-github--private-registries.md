# Driver `github`: private-registries

[All groups](driver-github.md)

## Capabilities

### `private_registries_list_org_private_registries(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List private registries for an organization.

`GET /orgs/{org}/private-registries`

- Flags: read-only
- A step that uses it is safe: yes

### `private_registries_create_org_private_registry(org: str, body: dict[str, typing.Any]) -> Any`

Create a private registry for an organization.

`POST /orgs/{org}/private-registries`

- Flags: neither
- A step that uses it is safe: no

### `private_registries_get_org_public_key(org: str) -> Any`

Get private registries public key for an organization.

`GET /orgs/{org}/private-registries/public-key`

- Flags: read-only
- A step that uses it is safe: yes

### `private_registries_get_org_private_registry(org: str, secret_name: str) -> Any`

Get a private registry for an organization.

`GET /orgs/{org}/private-registries/{secret_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `private_registries_update_org_private_registry(org: str, secret_name: str, body: dict[str, typing.Any]) -> Any`

Update a private registry for an organization.

`PATCH /orgs/{org}/private-registries/{secret_name}`

- Flags: neither
- A step that uses it is safe: no

### `private_registries_delete_org_private_registry(org: str, secret_name: str) -> Any`

Delete a private registry for an organization.

`DELETE /orgs/{org}/private-registries/{secret_name}`

- Flags: idempotent
- A step that uses it is safe: yes
