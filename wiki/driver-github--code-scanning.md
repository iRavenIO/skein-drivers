# Driver `github`: code-scanning

[All groups](driver-github.md)

## Capabilities

### `code_scanning_get_ai_scan_enablement_for_org(org: str) -> Any`

Get the AI Scan setting for an organization.

`GET /orgs/{org}/code-scanning/ai-scan`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_update_ai_scan_enablement_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Update the AI Scan setting for an organization.

`PATCH /orgs/{org}/code-scanning/ai-scan`

- Flags: neither
- A step that uses it is safe: no

### `code_scanning_list_alerts_for_org(org: str, tool_name: str | None = None, tool_guid: str | None = None, before: str | None = None, after: str | None = None, page: int | None = None, per_page: int | None = None, direction: str | None = None, state: str | None = None, sort: str | None = None, severity: str | None = None, assignees: str | None = None) -> Any`

List code scanning alerts for an organization.

`GET /orgs/{org}/code-scanning/alerts`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_create_agentic_autofix(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Send code scanning alerts to agentic autofix.

`POST /repos/{owner}/{repo}/code-scanning/agentic-autofixes`

- Flags: neither
- A step that uses it is safe: no

### `code_scanning_get_ai_scan_enablement(owner: str, repo: str) -> Any`

Get AI Scan enablement for a repository.

`GET /repos/{owner}/{repo}/code-scanning/ai-scan`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_update_ai_scan_enablement(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Update AI Scan enablement for a repository.

`PATCH /repos/{owner}/{repo}/code-scanning/ai-scan`

- Flags: neither
- A step that uses it is safe: no

### `code_scanning_list_alerts_for_repo(owner: str, repo: str, tool_name: str | None = None, tool_guid: str | None = None, page: int | None = None, per_page: int | None = None, ref: str | None = None, pr: int | None = None, direction: str | None = None, before: str | None = None, after: str | None = None, sort: str | None = None, state: str | None = None, severity: str | None = None, assignees: str | None = None) -> Any`

List code scanning alerts for a repository.

`GET /repos/{owner}/{repo}/code-scanning/alerts`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_get_alert(owner: str, repo: str, alert_number: int) -> Any`

Get a code scanning alert.

`GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_update_alert(owner: str, repo: str, alert_number: int, body: dict[str, typing.Any]) -> Any`

Update a code scanning alert.

`PATCH /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}`

- Flags: neither
- A step that uses it is safe: no

### `code_scanning_get_autofix(owner: str, repo: str, alert_number: int) -> Any`

Get the status of an autofix for a code scanning alert.

`GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_create_autofix(owner: str, repo: str, alert_number: int) -> Any`

Create an autofix for a code scanning alert.

`POST /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix`

- Flags: neither
- A step that uses it is safe: no

### `code_scanning_commit_autofix(owner: str, repo: str, alert_number: int, body: dict[str, typing.Any] | None = None) -> Any`

Commit an autofix for a code scanning alert.

`POST /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix/commits`

- Flags: neither
- A step that uses it is safe: no

### `code_scanning_list_alert_instances(owner: str, repo: str, alert_number: int, page: int | None = None, per_page: int | None = None, ref: str | None = None, pr: int | None = None) -> Any`

List instances of a code scanning alert.

`GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/instances`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_list_recent_analyses(owner: str, repo: str, tool_name: str | None = None, tool_guid: str | None = None, page: int | None = None, per_page: int | None = None, pr: int | None = None, ref: str | None = None, sarif_id: str | None = None, direction: str | None = None, sort: str | None = None) -> Any`

List code scanning analyses for a repository.

`GET /repos/{owner}/{repo}/code-scanning/analyses`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_get_analysis(owner: str, repo: str, analysis_id: int) -> Any`

Get a code scanning analysis for a repository.

`GET /repos/{owner}/{repo}/code-scanning/analyses/{analysis_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_delete_analysis(owner: str, repo: str, analysis_id: int, confirm_delete: str | None = None) -> Any`

Delete a code scanning analysis from a repository.

`DELETE /repos/{owner}/{repo}/code-scanning/analyses/{analysis_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `code_scanning_list_codeql_databases(owner: str, repo: str) -> Any`

List CodeQL databases for a repository.

`GET /repos/{owner}/{repo}/code-scanning/codeql/databases`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_get_codeql_database(owner: str, repo: str, language: str) -> Any`

Get a CodeQL database for a repository.

`GET /repos/{owner}/{repo}/code-scanning/codeql/databases/{language}`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_delete_codeql_database(owner: str, repo: str, language: str) -> Any`

Delete a CodeQL database.

`DELETE /repos/{owner}/{repo}/code-scanning/codeql/databases/{language}`

- Flags: idempotent
- A step that uses it is safe: yes

### `code_scanning_create_variant_analysis(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a CodeQL variant analysis.

`POST /repos/{owner}/{repo}/code-scanning/codeql/variant-analyses`

- Flags: neither
- A step that uses it is safe: no

### `code_scanning_get_variant_analysis(owner: str, repo: str, codeql_variant_analysis_id: int) -> Any`

Get the summary of a CodeQL variant analysis.

`GET /repos/{owner}/{repo}/code-scanning/codeql/variant-analyses/{codeql_variant_analysis_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_get_variant_analysis_repo_task(owner: str, repo: str, codeql_variant_analysis_id: int, repo_owner: str, repo_name: str) -> Any`

Get the analysis status of a repository in a CodeQL variant analysis.

`GET /repos/{owner}/{repo}/code-scanning/codeql/variant-analyses/{codeql_variant_analysis_id}/repos/{repo_owner}/{repo_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_get_default_setup(owner: str, repo: str) -> Any`

Get a code scanning default setup configuration.

`GET /repos/{owner}/{repo}/code-scanning/default-setup`

- Flags: read-only
- A step that uses it is safe: yes

### `code_scanning_update_default_setup(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Update a code scanning default setup configuration.

`PATCH /repos/{owner}/{repo}/code-scanning/default-setup`

- Flags: neither
- A step that uses it is safe: no

### `code_scanning_upload_sarif(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Upload an analysis as SARIF data.

`POST /repos/{owner}/{repo}/code-scanning/sarifs`

- Flags: neither
- A step that uses it is safe: no

### `code_scanning_get_sarif(owner: str, repo: str, sarif_id: str) -> Any`

Get information about a SARIF upload.

`GET /repos/{owner}/{repo}/code-scanning/sarifs/{sarif_id}`

- Flags: read-only
- A step that uses it is safe: yes
