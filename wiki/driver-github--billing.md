# Driver `github`: billing

[All groups](driver-github.md)

## Capabilities

### `billing_get_github_billing_ai_credit_usage_report_org(org: str, year: int | None = None, month: int | None = None, day: int | None = None, user: str | None = None, model: str | None = None, product: str | None = None) -> Any`

Get billing AI credit usage report for an organization.

`GET /organizations/{org}/settings/billing/ai_credit/usage`

- Flags: read-only
- A step that uses it is safe: yes

### `billing_get_all_budgets_org(org: str, page: int | None = None, per_page: int | None = None, scope: str | None = None, user: str | None = None) -> Any`

Get all budgets for an organization.

`GET /organizations/{org}/settings/billing/budgets`

- Flags: read-only
- A step that uses it is safe: yes

### `billing_create_organization_budget(org: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a budget for an organization.

`POST /organizations/{org}/settings/billing/budgets`

- Flags: neither
- A step that uses it is safe: no

### `billing_get_budget_org(org: str, budget_id: str) -> Any`

Get a budget by ID for an organization.

`GET /organizations/{org}/settings/billing/budgets/{budget_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `billing_update_budget_org(org: str, budget_id: str, body: dict[str, typing.Any]) -> Any`

Update a budget for an organization.

`PATCH /organizations/{org}/settings/billing/budgets/{budget_id}`

- Flags: neither
- A step that uses it is safe: no

### `billing_delete_budget_org(org: str, budget_id: str) -> Any`

Delete a budget for an organization.

`DELETE /organizations/{org}/settings/billing/budgets/{budget_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `billing_get_github_billing_premium_request_usage_report_org(org: str, year: int | None = None, month: int | None = None, day: int | None = None, user: str | None = None, model: str | None = None, product: str | None = None) -> Any`

Get billing premium request usage report for an organization.

`GET /organizations/{org}/settings/billing/premium_request/usage`

- Flags: read-only
- A step that uses it is safe: yes

### `billing_get_github_billing_usage_report_org(org: str, year: int | None = None, month: int | None = None, day: int | None = None) -> Any`

Get billing usage report for an organization.

`GET /organizations/{org}/settings/billing/usage`

- Flags: read-only
- A step that uses it is safe: yes

### `billing_get_github_billing_usage_summary_report_org(org: str, year: int | None = None, month: int | None = None, day: int | None = None, repository: str | None = None, product: str | None = None, sku: str | None = None) -> Any`

Get billing usage summary for an organization.

`GET /organizations/{org}/settings/billing/usage/summary`

- Flags: read-only
- A step that uses it is safe: yes

### `billing_get_github_billing_ai_credit_usage_report_user(username: str, year: int | None = None, month: int | None = None, day: int | None = None, model: str | None = None, product: str | None = None) -> Any`

Get billing AI credit usage report for a user.

`GET /users/{username}/settings/billing/ai_credit/usage`

- Flags: read-only
- A step that uses it is safe: yes

### `billing_get_github_billing_premium_request_usage_report_user(username: str, year: int | None = None, month: int | None = None, day: int | None = None, model: str | None = None, product: str | None = None) -> Any`

Get billing premium request usage report for a user.

`GET /users/{username}/settings/billing/premium_request/usage`

- Flags: read-only
- A step that uses it is safe: yes

### `billing_get_github_billing_usage_report_user(username: str, year: int | None = None, month: int | None = None, day: int | None = None) -> Any`

Get billing usage report for a user.

`GET /users/{username}/settings/billing/usage`

- Flags: read-only
- A step that uses it is safe: yes

### `billing_get_github_billing_usage_summary_report_user(username: str, year: int | None = None, month: int | None = None, day: int | None = None, repository: str | None = None, product: str | None = None, sku: str | None = None) -> Any`

Get billing usage summary for a user.

`GET /users/{username}/settings/billing/usage/summary`

- Flags: read-only
- A step that uses it is safe: yes
