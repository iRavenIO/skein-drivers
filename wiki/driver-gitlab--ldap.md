# Driver `gitlab`: LDAP

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_ldap_group_links(id: str | int) -> Any`

List all LDAP group links.

`GET /api/v4/groups/{id}/ldap_group_links`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_ldap_group_links(id: str | int, body: dict[str, typing.Any]) -> Any`

Add an LDAP group link with CN or filter.

`POST /api/v4/groups/{id}/ldap_group_links`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_ldap_group_links(id: str | int, provider: str, cn: str | None = None, filter: str | None = None) -> Any`

Delete an LDAP group link with CN or filter.

`DELETE /api/v4/groups/{id}/ldap_group_links`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_by_id_ldap_group_links_by_cn(id: str | int, cn: str) -> Any`

Delete LDAP group link.

`DELETE /api/v4/groups/{id}/ldap_group_links/{cn}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_groups_by_id_ldap_group_links_by_provider_by_cn(id: str | int, provider: str, cn: str) -> Any`

Delete LDAP group link.

`DELETE /api/v4/groups/{id}/ldap_group_links/{provider}/{cn}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_ldap_groups(search: str | None = None) -> Any`

List all LDAP groups.

`GET /api/v4/ldap/groups`

- Flags: read-only
- A step that uses it is safe: yes

### `get_ldap_by_provider_groups(provider: str, search: str | None = None) -> Any`

List all LDAP groups by provider.

`GET /api/v4/ldap/{provider}/groups`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_ldap_sync(id: str | int) -> Any`

Sync a group with LDAP.

`POST /api/v4/groups/{id}/ldap_sync`

- Flags: neither
- A step that uses it is safe: no
