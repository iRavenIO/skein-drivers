# Driver `gitlab`: Keys

[All groups](driver-gitlab.md)

## Capabilities

### `post_users_keys(user_id: int, body: dict[str, typing.Any]) -> Any`

Add an SSH key for a user.

`POST /api/v4/users/{user_id}/keys`

- Flags: neither
- A step that uses it is safe: no

### `get_users_keys(user_id: str, page: int | None = None, per_page: int | None = None) -> Any`

List all SSH keys for a user.

`GET /api/v4/users/{user_id}/keys`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_keys_by_key_id(id: int, key_id: int) -> Any`

Retrieve an SSH key for a user.

`GET /api/v4/users/{id}/keys/{key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_users_keys_by_key_id(id: int, key_id: int) -> Any`

Delete an SSH key for a user.

`DELETE /api/v4/users/{id}/keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_users_gpg_keys(id: int, body: dict[str, typing.Any]) -> Any`

Add a GPG key for a user.

`POST /api/v4/users/{id}/gpg_keys`

- Flags: neither
- A step that uses it is safe: no

### `get_users_gpg_keys(id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all GPG keys for a user.

`GET /api/v4/users/{id}/gpg_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_gpg_keys_by_key_id(id: int, key_id: int) -> Any`

Retrieve a GPG key for a user.

`GET /api/v4/users/{id}/gpg_keys/{key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_users_gpg_keys_by_key_id(id: int, key_id: int) -> Any`

Delete a GPG key for a user.

`DELETE /api/v4/users/{id}/gpg_keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_users_gpg_keys_revoke(id: int, key_id: int) -> Any`

Revoke a GPG key for a user.

`POST /api/v4/users/{id}/gpg_keys/{key_id}/revoke`

- Flags: neither
- A step that uses it is safe: no

### `get_user_keys(page: int | None = None, per_page: int | None = None) -> Any`

List all SSH keys.

`GET /api/v4/user/keys`

- Flags: read-only
- A step that uses it is safe: yes

### `post_user_keys(body: dict[str, typing.Any]) -> Any`

Add an SSH key.

`POST /api/v4/user/keys`

- Flags: neither
- A step that uses it is safe: no

### `get_user_keys_by_key_id(key_id: int) -> Any`

Retrieve an SSH key.

`GET /api/v4/user/keys/{key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_user_keys_by_key_id(key_id: int) -> Any`

Delete an SSH key.

`DELETE /api/v4/user/keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_user_gpg_keys(page: int | None = None, per_page: int | None = None) -> Any`

List all GPG keys.

`GET /api/v4/user/gpg_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `post_user_gpg_keys(body: dict[str, typing.Any]) -> Any`

Add a GPG key.

`POST /api/v4/user/gpg_keys`

- Flags: neither
- A step that uses it is safe: no

### `get_user_gpg_keys_by_key_id(key_id: int) -> Any`

Retrieve a GPG key.

`GET /api/v4/user/gpg_keys/{key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_user_gpg_keys_by_key_id(key_id: int) -> Any`

Delete a GPG key.

`DELETE /api/v4/user/gpg_keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_user_gpg_keys_revoke(key_id: int) -> Any`

Revoke a GPG key.

`POST /api/v4/user/gpg_keys/{key_id}/revoke`

- Flags: neither
- A step that uses it is safe: no

### `get_keys_by_id(id: str | int) -> Any`

Retrieve user by SSH key ID.

`GET /api/v4/keys/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_keys(fingerprint: str) -> Any`

Retrieve user by SSH key fingerprint.

`GET /api/v4/keys`

- Flags: read-only
- A step that uses it is safe: yes

### `get_groups_ssh_certificates(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all group SSH certificates.

`GET /api/v4/groups/{id}/ssh_certificates`

- Flags: read-only
- A step that uses it is safe: yes

### `post_groups_ssh_certificates(id: str | int, body: dict[str, typing.Any]) -> Any`

Add a group SSH certificate.

`POST /api/v4/groups/{id}/ssh_certificates`

- Flags: neither
- A step that uses it is safe: no

### `delete_groups_ssh_certificates_by_ssh_certificates_id(id: str | int, ssh_certificates_id: int) -> Any`

Delete a group SSH certificate.

`DELETE /api/v4/groups/{id}/ssh_certificates/{ssh_certificates_id}`

- Flags: idempotent
- A step that uses it is safe: yes
