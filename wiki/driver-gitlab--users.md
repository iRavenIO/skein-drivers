# Driver `gitlab`: Users

[All groups](driver-gitlab.md)

## Capabilities

### `get_users_support_pin(id: int) -> Any`

Retrieve a Support PIN for a user.

`GET /api/v4/users/{id}/support_pin`

- Flags: read-only
- A step that uses it is safe: yes

### `post_users_support_pin_revoke(id: int) -> Any`

Revoke a Support PIN for a user.

`POST /api/v4/users/{id}/support_pin/revoke`

- Flags: neither
- A step that uses it is safe: no

### `get_users(username: str | None = None, extern_uid: str | None = None, public_email: str | None = None, provider: str | None = None, search: str | None = None, active: bool | None = None, humans: bool | None = None, external: bool | None = None, blocked: bool | None = None, created_after: str | None = None, created_before: str | None = None, without_projects: bool | None = None, without_project_bots: bool | None = None, admins: bool | None = None, two_factor: str | None = None, exclude_active: bool | None = None, exclude_external: bool | None = None, exclude_humans: bool | None = None, exclude_internal: bool | None = None, order_by: str | None = None, sort: str | None = None, page: int | None = None, per_page: int | None = None, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None, skip_ldap: bool | None = None, auditors: bool | None = None) -> Any`

List all users.

`GET /api/v4/users`

- Flags: read-only
- A step that uses it is safe: yes

### `post_users(body: dict[str, typing.Any]) -> Any`

Create a user.

`POST /api/v4/users`

- Flags: neither
- A step that uses it is safe: no

### `get_users_by_id(id: int, with_custom_attributes: bool | None = None, custom_attributes: dict[str, typing.Any] | None = None) -> Any`

Retrieve a user.

`GET /api/v4/users/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_users_by_id(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Update a user.

`PUT /api/v4/users/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `delete_users_by_id(id: int, hard_delete: bool | None = None) -> Any`

Delete a user.

`DELETE /api/v4/users/{id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_users_status(user_id: str) -> Any`

Retrieve the status of a user.

`GET /api/v4/users/{user_id}/status`

- Flags: read-only
- A step that uses it is safe: yes

### `post_users_follow(id: int) -> Any`

Follow a user.

`POST /api/v4/users/{id}/follow`

- Flags: neither
- A step that uses it is safe: no

### `post_users_unfollow(id: int) -> Any`

Unfollow a user.

`POST /api/v4/users/{id}/unfollow`

- Flags: neither
- A step that uses it is safe: no

### `get_users_following(id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all accounts followed by a user.

`GET /api/v4/users/{id}/following`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_followers(id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all accounts that follow a user.

`GET /api/v4/users/{id}/followers`

- Flags: read-only
- A step that uses it is safe: yes

### `patch_users_disable_two_factor(id: int) -> Any`

Disable two-factor authentication for a user.

`PATCH /api/v4/users/{id}/disable_two_factor`

- Flags: neither
- A step that uses it is safe: no

### `delete_users_identities_by_provider(id: int, provider: str) -> Any`

Delete authentication identity from a user.

`DELETE /api/v4/users/{id}/identities/{provider}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_users_emails(id: int, body: dict[str, typing.Any]) -> Any`

Add an email address for a user.

`POST /api/v4/users/{id}/emails`

- Flags: neither
- A step that uses it is safe: no

### `get_users_emails(id: int, page: int | None = None, per_page: int | None = None) -> Any`

List all email addresses for a user.

`GET /api/v4/users/{id}/emails`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_users_emails_by_email_id(id: int, email_id: int) -> Any`

Delete an email address for a user.

`DELETE /api/v4/users/{id}/emails/{email_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_users_activate(id: int) -> Any`

Reactivate a user.

`POST /api/v4/users/{id}/activate`

- Flags: neither
- A step that uses it is safe: no

### `post_users_approve(id: int) -> Any`

Approve access to a user.

`POST /api/v4/users/{id}/approve`

- Flags: neither
- A step that uses it is safe: no

### `post_users_reject(id: int) -> Any`

Reject access to a user.

`POST /api/v4/users/{id}/reject`

- Flags: neither
- A step that uses it is safe: no

### `post_users_deactivate(id: int) -> Any`

Deactivate a user.

`POST /api/v4/users/{id}/deactivate`

- Flags: neither
- A step that uses it is safe: no

### `post_users_block(id: int) -> Any`

Block access to a user.

`POST /api/v4/users/{id}/block`

- Flags: neither
- A step that uses it is safe: no

### `post_users_unblock(id: int) -> Any`

Unblock access to a user.

`POST /api/v4/users/{id}/unblock`

- Flags: neither
- A step that uses it is safe: no

### `post_users_ban(id: int) -> Any`

Ban a user.

`POST /api/v4/users/{id}/ban`

- Flags: neither
- A step that uses it is safe: no

### `post_users_unban(id: int) -> Any`

Unban a user.

`POST /api/v4/users/{id}/unban`

- Flags: neither
- A step that uses it is safe: no

### `get_users_memberships(user_id: int, type: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all project and group memberships for a user.

`GET /api/v4/users/{user_id}/memberships`

- Flags: read-only
- A step that uses it is safe: yes

### `get_users_associations_count(id: int) -> Any`

Retrieve association counts for a user.

`GET /api/v4/users/{id}/associations_count`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user() -> Any`

Retrieve current user details.

`GET /api/v4/user`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_emails(page: int | None = None, per_page: int | None = None) -> Any`

List all email addresses for a user.

`GET /api/v4/user/emails`

- Flags: read-only
- A step that uses it is safe: yes

### `post_user_emails(body: dict[str, typing.Any]) -> Any`

Add an email address.

`POST /api/v4/user/emails`

- Flags: neither
- A step that uses it is safe: no

### `put_user_credit_card_validation(user_id: str, body: dict[str, typing.Any]) -> Any`

Update a user's credit_card_validation. Deprecated.

`PUT /api/v4/user/{user_id}/credit_card_validation`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_user_support_pin() -> Any`

Create a Support PIN.

`POST /api/v4/user/support_pin`

- Flags: neither
- A step that uses it is safe: no

### `get_user_support_pin() -> Any`

Retrieve Support PIN.

`GET /api/v4/user/support_pin`

- Flags: read-only
- A step that uses it is safe: yes

### `put_user_preferences(body: dict[str, typing.Any] | None = None) -> Any`

Update your user preferences.

`PUT /api/v4/user/preferences`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_user_preferences() -> Any`

Retrieve your user preferences.

`GET /api/v4/user/preferences`

- Flags: read-only
- A step that uses it is safe: yes

### `get_user_emails_by_email_id(email_id: int) -> Any`

Retrieve details on an email address.

`GET /api/v4/user/emails/{email_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_user_emails_by_email_id(email_id: int) -> Any`

Delete an email address.

`DELETE /api/v4/user/emails/{email_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_user_activities(from_: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all activity for a user.

`GET /api/v4/user/activities`

- Flags: read-only
- A step that uses it is safe: yes

### `put_user_status(body: dict[str, typing.Any] | None = None) -> Any`

Set a user status.

`PUT /api/v4/user/status`

- Flags: idempotent
- A step that uses it is safe: yes

### `patch_user_status(body: dict[str, typing.Any] | None = None) -> Any`

Update a user status.

`PATCH /api/v4/user/status`

- Flags: neither
- A step that uses it is safe: no

### `get_user_status() -> Any`

Retrieve your user status.

`GET /api/v4/user/status`

- Flags: read-only
- A step that uses it is safe: yes

### `delete_users_phone_number(id: int) -> Any`

Delete the phone number of a user.

`DELETE /api/v4/users/{id}/phone_number`

- Flags: idempotent
- A step that uses it is safe: yes

### `post_user_runners(body: dict[str, typing.Any]) -> Any`

Create a runner owned by currently authenticated user.

`POST /api/v4/user/runners`

- Flags: neither
- A step that uses it is safe: no

### `get_user_counts() -> Any`

Return the user specific counts.

`GET /api/v4/user_counts`

- Flags: read-only
- A step that uses it is safe: yes
