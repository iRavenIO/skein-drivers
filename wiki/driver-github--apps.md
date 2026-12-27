# Driver `github`: apps

[All groups](driver-github.md)

## Capabilities

### `apps_get_authenticated(client_id: str | None = None) -> Any`

Get the authenticated app.

`GET /app`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_create_from_manifest(code: str) -> Any`

Create a GitHub App from a manifest.

`POST /app-manifests/{code}/conversions`

- Flags: neither
- A step that uses it is safe: no

### `apps_get_webhook_config_for_app() -> Any`

Get a webhook configuration for an app.

`GET /app/hook/config`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_update_webhook_config_for_app(body: dict[str, typing.Any]) -> Any`

Update a webhook configuration for an app.

`PATCH /app/hook/config`

- Flags: neither
- A step that uses it is safe: no

### `apps_list_webhook_deliveries(per_page: int | None = None, cursor: str | None = None, status: str | None = None) -> Any`

List deliveries for an app webhook.

`GET /app/hook/deliveries`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_get_webhook_delivery(delivery_id: int) -> Any`

Get a delivery for an app webhook.

`GET /app/hook/deliveries/{delivery_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_redeliver_webhook_delivery(delivery_id: int) -> Any`

Redeliver a delivery for an app webhook.

`POST /app/hook/deliveries/{delivery_id}/attempts`

- Flags: neither
- A step that uses it is safe: no

### `apps_list_installation_requests_for_authenticated_app(per_page: int | None = None, page: int | None = None) -> Any`

List installation requests for the authenticated app.

`GET /app/installation-requests`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_list_installations(per_page: int | None = None, page: int | None = None, since: str | None = None, outdated: str | None = None) -> Any`

List installations for the authenticated app.

`GET /app/installations`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_get_installation(installation_id: int) -> Any`

Get an installation for the authenticated app.

`GET /app/installations/{installation_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_delete_installation(installation_id: int) -> Any`

Delete an installation for the authenticated app.

`DELETE /app/installations/{installation_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `apps_create_installation_access_token(installation_id: int, client_id: str | None = None, body: dict[str, typing.Any] | None = None) -> Any`

Create an installation access token for an app.

`POST /app/installations/{installation_id}/access_tokens`

- Flags: neither
- A step that uses it is safe: no

### `apps_suspend_installation(installation_id: int) -> Any`

Suspend an app installation.

`PUT /app/installations/{installation_id}/suspended`

- Flags: idempotent
- A step that uses it is safe: yes

### `apps_unsuspend_installation(installation_id: int) -> Any`

Unsuspend an app installation.

`DELETE /app/installations/{installation_id}/suspended`

- Flags: idempotent
- A step that uses it is safe: yes

### `apps_delete_authorization(client_id: str, body: dict[str, typing.Any]) -> Any`

Delete an app authorization.

`DELETE /applications/{client_id}/grant`

- Flags: idempotent
- A step that uses it is safe: yes

### `apps_check_token(client_id: str, body: dict[str, typing.Any]) -> Any`

Check a token.

`POST /applications/{client_id}/token`

- Flags: neither
- A step that uses it is safe: no

### `apps_reset_token(client_id: str, body: dict[str, typing.Any]) -> Any`

Reset a token.

`PATCH /applications/{client_id}/token`

- Flags: neither
- A step that uses it is safe: no

### `apps_delete_token(client_id: str, body: dict[str, typing.Any]) -> Any`

Delete an app token.

`DELETE /applications/{client_id}/token`

- Flags: idempotent
- A step that uses it is safe: yes

### `apps_scope_token(client_id: str, body: dict[str, typing.Any]) -> Any`

Create a scoped access token.

`POST /applications/{client_id}/token/scoped`

- Flags: neither
- A step that uses it is safe: no

### `apps_get_by_slug(app_slug: str) -> Any`

Get an app.

`GET /apps/{app_slug}`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_list_repos_accessible_to_installation(per_page: int | None = None, page: int | None = None) -> Any`

List repositories accessible to the app installation.

`GET /installation/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_revoke_installation_access_token() -> Any`

Revoke an installation access token.

`DELETE /installation/token`

- Flags: idempotent
- A step that uses it is safe: yes

### `apps_get_subscription_plan_for_account(account_id: int) -> Any`

Get a subscription plan for an account.

`GET /marketplace_listing/accounts/{account_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_list_plans(per_page: int | None = None, page: int | None = None) -> Any`

List plans.

`GET /marketplace_listing/plans`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_list_accounts_for_plan(plan_id: int, sort: str | None = None, direction: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List accounts for a plan.

`GET /marketplace_listing/plans/{plan_id}/accounts`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_get_subscription_plan_for_account_stubbed(account_id: int) -> Any`

Get a subscription plan for an account (stubbed).

`GET /marketplace_listing/stubbed/accounts/{account_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_list_plans_stubbed(per_page: int | None = None, page: int | None = None) -> Any`

List plans (stubbed).

`GET /marketplace_listing/stubbed/plans`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_list_accounts_for_plan_stubbed(plan_id: int, sort: str | None = None, direction: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List accounts for a plan (stubbed).

`GET /marketplace_listing/stubbed/plans/{plan_id}/accounts`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_get_org_installation(org: str, client_id: str | None = None) -> Any`

Get an organization installation for the authenticated app.

`GET /orgs/{org}/installation`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_get_repo_installation(owner: str, repo: str, client_id: str | None = None) -> Any`

Get a repository installation for the authenticated app.

`GET /repos/{owner}/{repo}/installation`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_list_installations_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List app installations accessible to the user access token.

`GET /user/installations`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_list_installation_repos_for_authenticated_user(installation_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List repositories accessible to the user access token.

`GET /user/installations/{installation_id}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_add_repo_to_installation_for_authenticated_user(installation_id: int, repository_id: int) -> Any`

Add a repository to an app installation.

`PUT /user/installations/{installation_id}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `apps_remove_repo_from_installation_for_authenticated_user(installation_id: int, repository_id: int) -> Any`

Remove a repository from an app installation.

`DELETE /user/installations/{installation_id}/repositories/{repository_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `apps_list_subscriptions_for_authenticated_user(per_page: int | None = None, page: int | None = None) -> Any`

List subscriptions for the authenticated user.

`GET /user/marketplace_purchases`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_list_subscriptions_for_authenticated_user_stubbed(per_page: int | None = None, page: int | None = None) -> Any`

List subscriptions for the authenticated user (stubbed).

`GET /user/marketplace_purchases/stubbed`

- Flags: read-only
- A step that uses it is safe: yes

### `apps_get_user_installation(username: str, client_id: str | None = None) -> Any`

Get a user installation for the authenticated app.

`GET /users/{username}/installation`

- Flags: read-only
- A step that uses it is safe: yes
