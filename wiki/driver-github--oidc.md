# Driver `github`: oidc

[All groups](driver-github.md)

## Capabilities

### `oidc_list_oidc_custom_property_inclusions_for_enterprise(enterprise: str) -> Any`

List OIDC custom property inclusions for an enterprise.

`GET /enterprises/{enterprise}/actions/oidc/customization/properties/repo`

- Flags: read-only
- A step that uses it is safe: yes

### `oidc_create_oidc_custom_property_inclusion_for_enterprise(enterprise: str, body: dict[str, typing.Any]) -> Any`

Create an OIDC custom property inclusion for an enterprise.

`POST /enterprises/{enterprise}/actions/oidc/customization/properties/repo`

- Flags: neither
- A step that uses it is safe: no

### `oidc_delete_oidc_custom_property_inclusion_for_enterprise(enterprise: str, custom_property_name: str) -> Any`

Delete an OIDC custom property inclusion for an enterprise.

`DELETE /enterprises/{enterprise}/actions/oidc/customization/properties/repo/{custom_property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `oidc_list_oidc_custom_property_inclusions_for_org(org: str) -> Any`

List OIDC custom property inclusions for an organization.

`GET /orgs/{org}/actions/oidc/customization/properties/repo`

- Flags: read-only
- A step that uses it is safe: yes

### `oidc_create_oidc_custom_property_inclusion_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Create an OIDC custom property inclusion for an organization.

`POST /orgs/{org}/actions/oidc/customization/properties/repo`

- Flags: neither
- A step that uses it is safe: no

### `oidc_delete_oidc_custom_property_inclusion_for_org(org: str, custom_property_name: str) -> Any`

Delete an OIDC custom property inclusion for an organization.

`DELETE /orgs/{org}/actions/oidc/customization/properties/repo/{custom_property_name}`

- Flags: idempotent
- A step that uses it is safe: yes

### `oidc_get_oidc_custom_sub_template_for_org(org: str) -> Any`

Get the customization template for an OIDC subject claim for an organization.

`GET /orgs/{org}/actions/oidc/customization/sub`

- Flags: read-only
- A step that uses it is safe: yes

### `oidc_update_oidc_custom_sub_template_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Set the customization template for an OIDC subject claim for an organization.

`PUT /orgs/{org}/actions/oidc/customization/sub`

- Flags: idempotent
- A step that uses it is safe: yes
