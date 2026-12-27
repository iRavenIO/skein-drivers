# Driver `github`: hosted-compute

[All groups](driver-github.md)

## Capabilities

### `hosted_compute_list_network_configurations_for_org(org: str, per_page: int | None = None, page: int | None = None) -> Any`

List hosted compute network configurations for an organization.

`GET /orgs/{org}/settings/network-configurations`

- Flags: read-only
- A step that uses it is safe: yes

### `hosted_compute_create_network_configuration_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Create a hosted compute network configuration for an organization.

`POST /orgs/{org}/settings/network-configurations`

- Flags: neither
- A step that uses it is safe: no

### `hosted_compute_get_network_configuration_for_org(org: str, network_configuration_id: str) -> Any`

Get a hosted compute network configuration for an organization.

`GET /orgs/{org}/settings/network-configurations/{network_configuration_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `hosted_compute_update_network_configuration_for_org(org: str, network_configuration_id: str, body: dict[str, typing.Any]) -> Any`

Update a hosted compute network configuration for an organization.

`PATCH /orgs/{org}/settings/network-configurations/{network_configuration_id}`

- Flags: neither
- A step that uses it is safe: no

### `hosted_compute_delete_network_configuration_from_org(org: str, network_configuration_id: str) -> Any`

Delete a hosted compute network configuration from an organization.

`DELETE /orgs/{org}/settings/network-configurations/{network_configuration_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `hosted_compute_get_network_settings_for_org(org: str, network_settings_id: str) -> Any`

Get a hosted compute network settings resource for an organization.

`GET /orgs/{org}/settings/network-settings/{network_settings_id}`

- Flags: read-only
- A step that uses it is safe: yes
