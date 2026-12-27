# Driver `github`: users

[All groups](driver-github.md)

## Capabilities

### `users_get_authenticated() -> Any`

Get the authenticated user.

`GET /user`

- Flags: read-only
- A step that uses it is safe: yes

### `users_update_authenticated(body: dict[str, typing.Any] | None = None) -> Any`

Update the authenticated user.

`PATCH /user`

- Flags: neither
- A step that uses it is safe: no

### `users_list_blocked_by_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List users blocked by the authenticated user.

`GET /user/blocks`

- Flags: read-only
- A step that uses it is safe: yes

### `users_check_blocked(username: str) -> Any`

Check if a user is blocked by the authenticated user.

`GET /user/blocks/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `users_block(username: str) -> Any`

Block a user.

`PUT /user/blocks/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_unblock(username: str) -> Any`

Unblock a user.

`DELETE /user/blocks/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_set_primary_email_visibility_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Set primary email visibility for the authenticated user.

`PATCH /user/email/visibility`

- Flags: neither
- A step that uses it is safe: no

### `users_list_emails_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List email addresses for the authenticated user.

`GET /user/emails`

- Flags: read-only
- A step that uses it is safe: yes

### `users_add_email_for_authenticated_user(body: dict[str, typing.Any] | list[str] | str | None = None) -> Any`

Add an email address for the authenticated user.

`POST /user/emails`

- Flags: neither
- A step that uses it is safe: no

### `users_delete_email_for_authenticated_user(body: dict[str, typing.Any] | list[str] | str | None = None) -> Any`

Delete an email address for the authenticated user.

`DELETE /user/emails`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_list_followers_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List followers of the authenticated user.

`GET /user/followers`

- Flags: read-only
- A step that uses it is safe: yes

### `users_list_followed_by_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List the people the authenticated user follows.

`GET /user/following`

- Flags: read-only
- A step that uses it is safe: yes

### `users_check_person_is_followed_by_authenticated(username: str) -> Any`

Check if a person is followed by the authenticated user.

`GET /user/following/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `users_follow(username: str) -> Any`

Follow a user.

`PUT /user/following/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_unfollow(username: str) -> Any`

Unfollow a user.

`DELETE /user/following/{username}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_list_gpg_keys_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List GPG keys for the authenticated user.

`GET /user/gpg_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `users_create_gpg_key_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Create a GPG key for the authenticated user.

`POST /user/gpg_keys`

- Flags: neither
- A step that uses it is safe: no

### `users_get_gpg_key_for_authenticated_user(gpg_key_id: int) -> Any`

Get a GPG key for the authenticated user.

`GET /user/gpg_keys/{gpg_key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `users_delete_gpg_key_for_authenticated_user(gpg_key_id: int) -> Any`

Delete a GPG key for the authenticated user.

`DELETE /user/gpg_keys/{gpg_key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_list_issue_fields_for_authenticated_user() -> Any`

List issue fields.

`GET /user/issue-fields`

- Flags: read-only
- A step that uses it is safe: yes

### `users_create_issue_field_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Create an issue field.

`POST /user/issue-fields`

- Flags: neither
- A step that uses it is safe: no

### `users_update_issue_field_for_authenticated_user(issue_field_id: int, body: dict[str, typing.Any]) -> Any`

Update an issue field.

`PATCH /user/issue-fields/{issue_field_id}`

- Flags: neither
- A step that uses it is safe: no

### `users_delete_issue_field_for_authenticated_user(issue_field_id: int) -> Any`

Delete an issue field.

`DELETE /user/issue-fields/{issue_field_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_list_issue_types_for_authenticated_user() -> Any`

List issue types.

`GET /user/issue-types`

- Flags: read-only
- A step that uses it is safe: yes

### `users_create_issue_type_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Create an issue type.

`POST /user/issue-types`

- Flags: neither
- A step that uses it is safe: no

### `users_update_issue_type_for_authenticated_user(issue_type_id: int, body: dict[str, typing.Any]) -> Any`

Update an issue type.

`PUT /user/issue-types/{issue_type_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_delete_issue_type_for_authenticated_user(issue_type_id: int) -> Any`

Delete an issue type.

`DELETE /user/issue-types/{issue_type_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_list_public_ssh_keys_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List public SSH keys for the authenticated user.

`GET /user/keys`

- Flags: read-only
- A step that uses it is safe: yes

### `users_create_public_ssh_key_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Create a public SSH key for the authenticated user.

`POST /user/keys`

- Flags: neither
- A step that uses it is safe: no

### `users_get_public_ssh_key_for_authenticated_user(key_id: int) -> Any`

Get a public SSH key for the authenticated user.

`GET /user/keys/{key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `users_delete_public_ssh_key_for_authenticated_user(key_id: int) -> Any`

Delete a public SSH key for the authenticated user.

`DELETE /user/keys/{key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_list_public_emails_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List public email addresses for the authenticated user.

`GET /user/public_emails`

- Flags: read-only
- A step that uses it is safe: yes

### `users_list_social_accounts_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List social accounts for the authenticated user.

`GET /user/social_accounts`

- Flags: read-only
- A step that uses it is safe: yes

### `users_add_social_account_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Add social accounts for the authenticated user.

`POST /user/social_accounts`

- Flags: neither
- A step that uses it is safe: no

### `users_delete_social_account_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Delete social accounts for the authenticated user.

`DELETE /user/social_accounts`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_list_ssh_signing_keys_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List SSH signing keys for the authenticated user.

`GET /user/ssh_signing_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `users_create_ssh_signing_key_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Create a SSH signing key for the authenticated user.

`POST /user/ssh_signing_keys`

- Flags: neither
- A step that uses it is safe: no

### `users_get_ssh_signing_key_for_authenticated_user(ssh_signing_key_id: int) -> Any`

Get an SSH signing key for the authenticated user.

`GET /user/ssh_signing_keys/{ssh_signing_key_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `users_delete_ssh_signing_key_for_authenticated_user(ssh_signing_key_id: int) -> Any`

Delete an SSH signing key for the authenticated user.

`DELETE /user/ssh_signing_keys/{ssh_signing_key_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_get_by_id(account_id: int) -> Any`

Get a user using their ID.

`GET /user/{account_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `users_list(since: int | None = None, per_page: int | None = None) -> Any`

List users.

`GET /users`

- Flags: read-only
- A step that uses it is safe: yes

### `users_get_by_username(username: str) -> Any`

Get a user.

`GET /users/{username}`

- Flags: read-only
- A step that uses it is safe: yes

### `users_list_attestations_bulk(username: str, body: dict[str, typing.Any], per_page: int | None = None, before: str | None = None, after: str | None = None) -> Any`

List attestations by bulk subject digests.

`POST /users/{username}/attestations/bulk-list`

- Flags: neither
- A step that uses it is safe: no

### `users_delete_attestations_bulk(username: str, body: dict[str, typing.Any]) -> Any`

Delete attestations in bulk.

`POST /users/{username}/attestations/delete-request`

- Flags: neither
- A step that uses it is safe: no

### `users_delete_attestations_by_subject_digest(username: str, subject_digest: str) -> Any`

Delete attestations by subject digest.

`DELETE /users/{username}/attestations/digest/{subject_digest}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_delete_attestations_by_id(username: str, attestation_id: int) -> Any`

Delete attestations by ID.

`DELETE /users/{username}/attestations/{attestation_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `users_list_attestations(username: str, subject_digest: str, per_page: int | None = None, before: str | None = None, after: str | None = None, predicate_type: str | None = None) -> Any`

List attestations.

`GET /users/{username}/attestations/{subject_digest}`

- Flags: read-only
- A step that uses it is safe: yes

### `users_list_followers_for_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List followers of a user.

`GET /users/{username}/followers`

- Flags: read-only
- A step that uses it is safe: yes

### `users_list_following_for_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List the people a user follows.

`GET /users/{username}/following`

- Flags: read-only
- A step that uses it is safe: yes

### `users_check_following_for_user(username: str, target_user: str) -> Any`

Check if a user follows another user.

`GET /users/{username}/following/{target_user}`

- Flags: read-only
- A step that uses it is safe: yes

### `users_list_gpg_keys_for_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List GPG keys for a user.

`GET /users/{username}/gpg_keys`

- Flags: read-only
- A step that uses it is safe: yes

### `users_get_context_for_user(username: str, subject_type: str | None = None, subject_id: str | None = None) -> Any`

Get contextual information for a user.

`GET /users/{username}/hovercard`

- Flags: read-only
- A step that uses it is safe: yes

### `users_list_public_keys_for_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List public keys for a user.

`GET /users/{username}/keys`

- Flags: read-only
- A step that uses it is safe: yes

### `users_list_social_accounts_for_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List social accounts for a user.

`GET /users/{username}/social_accounts`

- Flags: read-only
- A step that uses it is safe: yes

### `users_list_ssh_signing_keys_for_user(username: str, per_page: int | None = None, page: int | None = None) -> Any`

List SSH signing keys for a user.

`GET /users/{username}/ssh_signing_keys`

- Flags: read-only
- A step that uses it is safe: yes
