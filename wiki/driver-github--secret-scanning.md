# Driver `github`: secret-scanning

[All groups](driver-github.md)

## Capabilities

### `secret_scanning_list_alerts_for_org(org: str, state: str | None = None, secret_type: str | None = None, exclude_secret_types: str | None = None, exclude_providers: str | None = None, providers: str | None = None, resolution: str | None = None, assignee: str | None = None, sort: str | None = None, direction: str | None = None, page: int | None = None, per_page: int | None = None, before: str | None = None, after: str | None = None, validity: str | None = None, is_publicly_leaked: bool | None = None, is_multi_repo: bool | None = None, hide_secret: bool | None = None, is_bypassed: bool | None = None, included_metadata: str | None = None, owner_email_hash: str | None = None) -> Any`

List secret scanning alerts for an organization.

`GET /orgs/{org}/secret-scanning/alerts`

- Flags: read-only
- A step that uses it is safe: yes

### `secret_scanning_list_org_custom_patterns(org: str, state: str | None = None, push_protection: str | None = None, dry_run_status: str | None = None, sort: str | None = None, direction: str | None = None, before: str | None = None, after: str | None = None) -> Any`

List organization custom patterns.

`GET /orgs/{org}/secret-scanning/custom-patterns`

- Flags: read-only
- A step that uses it is safe: yes

### `secret_scanning_bulk_create_org_custom_patterns(org: str, body: dict[str, typing.Any]) -> Any`

Bulk create organization custom patterns.

`POST /orgs/{org}/secret-scanning/custom-patterns`

- Flags: neither
- A step that uses it is safe: no

### `secret_scanning_bulk_delete_org_custom_patterns(org: str, body: dict[str, typing.Any]) -> Any`

Bulk delete organization custom patterns.

`DELETE /orgs/{org}/secret-scanning/custom-patterns`

- Flags: idempotent
- A step that uses it is safe: yes

### `secret_scanning_bulk_dry_run_org_custom_patterns(org: str, body: dict[str, typing.Any]) -> Any`

Bulk dry run organization custom patterns.

`POST /orgs/{org}/secret-scanning/custom-patterns/dry-runs`

- Flags: neither
- A step that uses it is safe: no

### `secret_scanning_get_bulk_dry_run_org_custom_patterns(org: str, dry_run_id: int) -> Any`

Get bulk dry run status for organization custom patterns.

`GET /orgs/{org}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `secret_scanning_cancel_bulk_dry_run_org_custom_patterns(org: str, dry_run_id: int) -> Any`

Cancel bulk dry run for organization custom patterns.

`DELETE /orgs/{org}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `secret_scanning_update_org_custom_pattern(org: str, pattern_id: int, body: Any) -> Any`

Update an organization custom pattern.

`PATCH /orgs/{org}/secret-scanning/custom-patterns/{pattern_id}`

- Flags: neither
- A step that uses it is safe: no

### `secret_scanning_list_org_pattern_configs(org: str) -> Any`

List organization pattern configurations.

`GET /orgs/{org}/secret-scanning/pattern-configurations`

- Flags: read-only
- A step that uses it is safe: yes

### `secret_scanning_update_org_pattern_configs(org: str, body: dict[str, typing.Any]) -> Any`

Update organization pattern configurations.

`PATCH /orgs/{org}/secret-scanning/pattern-configurations`

- Flags: neither
- A step that uses it is safe: no

### `secret_scanning_list_alerts_for_repo(owner: str, repo: str, state: str | None = None, secret_type: str | None = None, exclude_secret_types: str | None = None, exclude_providers: str | None = None, providers: str | None = None, resolution: str | None = None, assignee: str | None = None, sort: str | None = None, direction: str | None = None, page: int | None = None, per_page: int | None = None, before: str | None = None, after: str | None = None, validity: str | None = None, is_publicly_leaked: bool | None = None, is_multi_repo: bool | None = None, hide_secret: bool | None = None, is_bypassed: bool | None = None, included_metadata: str | None = None, owner_email_hash: str | None = None) -> Any`

List secret scanning alerts for a repository.

`GET /repos/{owner}/{repo}/secret-scanning/alerts`

- Flags: read-only
- A step that uses it is safe: yes

### `secret_scanning_get_alert(owner: str, repo: str, alert_number: int, hide_secret: bool | None = None) -> Any`

Get a secret scanning alert.

`GET /repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `secret_scanning_update_alert(owner: str, repo: str, alert_number: int, body: dict[str, typing.Any]) -> Any`

Update a secret scanning alert.

`PATCH /repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}`

- Flags: neither
- A step that uses it is safe: no

### `secret_scanning_list_locations_for_alert(owner: str, repo: str, alert_number: int, page: int | None = None, per_page: int | None = None) -> Any`

List locations for a secret scanning alert.

`GET /repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}/locations`

- Flags: read-only
- A step that uses it is safe: yes

### `secret_scanning_list_repo_custom_patterns(owner: str, repo: str, state: str | None = None, push_protection: str | None = None, dry_run_status: str | None = None, sort: str | None = None, direction: str | None = None, before: str | None = None, after: str | None = None) -> Any`

List repository custom patterns.

`GET /repos/{owner}/{repo}/secret-scanning/custom-patterns`

- Flags: read-only
- A step that uses it is safe: yes

### `secret_scanning_bulk_create_repo_custom_patterns(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Bulk create repository custom patterns.

`POST /repos/{owner}/{repo}/secret-scanning/custom-patterns`

- Flags: neither
- A step that uses it is safe: no

### `secret_scanning_bulk_delete_repo_custom_patterns(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Bulk delete repository custom patterns.

`DELETE /repos/{owner}/{repo}/secret-scanning/custom-patterns`

- Flags: idempotent
- A step that uses it is safe: yes

### `secret_scanning_bulk_dry_run_repo_custom_patterns(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Bulk dry run repository custom patterns.

`POST /repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs`

- Flags: neither
- A step that uses it is safe: no

### `secret_scanning_get_bulk_dry_run_repo_custom_patterns(owner: str, repo: str, dry_run_id: int) -> Any`

Get bulk dry run status for repository custom patterns.

`GET /repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `secret_scanning_cancel_bulk_dry_run_repo_custom_patterns(owner: str, repo: str, dry_run_id: int) -> Any`

Cancel bulk dry run for repository custom patterns.

`DELETE /repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `secret_scanning_update_repo_custom_pattern(owner: str, repo: str, pattern_id: int, body: Any) -> Any`

Update a repository custom pattern.

`PATCH /repos/{owner}/{repo}/secret-scanning/custom-patterns/{pattern_id}`

- Flags: neither
- A step that uses it is safe: no

### `secret_scanning_create_push_protection_bypass(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a push protection bypass.

`POST /repos/{owner}/{repo}/secret-scanning/push-protection-bypasses`

- Flags: neither
- A step that uses it is safe: no

### `secret_scanning_get_scan_history(owner: str, repo: str) -> Any`

Get secret scanning scan history for a repository.

`GET /repos/{owner}/{repo}/secret-scanning/scan-history`

- Flags: read-only
- A step that uses it is safe: yes
