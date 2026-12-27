# Driver `gitlab`: Provider identities

[All groups](driver-gitlab.md)

## Capabilities

### `get_groups_saml_identities(id: str) -> Any`

Retrieve SAML identities for a group.

`GET /api/v4/groups/{id}/saml/identities`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_saml_by_uid(id: str, uid: str) -> Any`

Retrieve a SAML identity.

`GET /api/v4/groups/{id}/saml/{uid}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_groups_saml_by_uid(id: str, uid: str, body: dict[str, typing.Any]) -> Any`

Update `extern_uid` field for a SAML identity.

`PATCH /api/v4/groups/{id}/saml/{uid}`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_saml_by_uid(id: str, uid: str) -> Any`

Delete a SAML identity.

`DELETE /api/v4/groups/{id}/saml/{uid}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_groups_scim_identities(id: str) -> Any`

Retrieve SCIM identities for a group.

`GET /api/v4/groups/{id}/scim/identities`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_scim_by_uid(id: str, uid: str) -> Any`

Retrieve a SCIM identity.

`GET /api/v4/groups/{id}/scim/{uid}`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_groups_scim_by_uid(id: str, uid: str, body: dict[str, typing.Any]) -> Any`

Update `extern_uid` field for a SCIM identity.

`PATCH /api/v4/groups/{id}/scim/{uid}`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_scim_by_uid(id: str, uid: str) -> Any`

Delete a SCIM identity.

`DELETE /api/v4/groups/{id}/scim/{uid}`

- Flags: idempotent
- A step that uses it is safe: yes
