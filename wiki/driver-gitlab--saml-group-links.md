# Driver `gitlab`: SAML group links

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_saml_group_links(id: str | int) -> Any`

Lists SAML group links.

`GET /api/v4/groups/{id}/saml_group_links`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_saml_group_links(id: str | int, body: dict[str, typing.Any]) -> Any`

Add SAML group link.

`POST /api/v4/groups/{id}/saml_group_links`

- Flags: neither
- A step that uses it is safe: no

### `get_groups_saml_group_links_by_saml_group_name(id: str | int, saml_group_name: str, provider: str | None = None) -> Any`

Get SAML group link.

`GET /api/v4/groups/{id}/saml_group_links/{saml_group_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_groups_saml_group_links_by_saml_group_name(id: str | int, saml_group_name: str, provider: str | None = None) -> Any`

Delete SAML group link.

`DELETE /api/v4/groups/{id}/saml_group_links/{saml_group_name}`

- Flags: idempotent
- A step that uses it is safe: yes
