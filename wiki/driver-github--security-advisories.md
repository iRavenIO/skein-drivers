# Driver `github`: security-advisories

[All groups](driver-github.md)

## Capabilities

### `security_advisories_list_global_advisories(ghsa_id: str | None = None, type: str | None = None, cve_id: str | None = None, ecosystem: str | None = None, severity: str | None = None, cwes: str | list[str] | None = None, is_withdrawn: bool | None = None, affects: str | list[str] | None = None, published: str | None = None, updated: str | None = None, modified: str | None = None, epss_percentage: str | None = None, epss_percentile: str | None = None, before: str | None = None, after: str | None = None, direction: str | None = None, per_page: int | None = None, sort: str | None = None) -> Any`

List global security advisories.

`GET /advisories`

- Flags: read-only
- A step that uses it is safe: yes

### `security_advisories_get_global_advisory(ghsa_id: str) -> Any`

Get a global security advisory.

`GET /advisories/{ghsa_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `security_advisories_list_org_repository_advisories(org: str, direction: str | None = None, sort: str | None = None, before: str | None = None, after: str | None = None, per_page: int | None = None, state: str | None = None) -> Any`

List repository security advisories for an organization.

`GET /orgs/{org}/security-advisories`

- Flags: read-only
- A step that uses it is safe: yes

### `security_advisories_list_repository_advisories(owner: str, repo: str, direction: str | None = None, sort: str | None = None, before: str | None = None, after: str | None = None, per_page: int | None = None, state: str | None = None) -> Any`

List repository security advisories.

`GET /repos/{owner}/{repo}/security-advisories`

- Flags: read-only
- A step that uses it is safe: yes

### `security_advisories_create_repository_advisory(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a repository security advisory.

`POST /repos/{owner}/{repo}/security-advisories`

- Flags: neither
- A step that uses it is safe: no

### `security_advisories_create_private_vulnerability_report(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Privately report a security vulnerability.

`POST /repos/{owner}/{repo}/security-advisories/reports`

- Flags: neither
- A step that uses it is safe: no

### `security_advisories_get_repository_advisory(owner: str, repo: str, ghsa_id: str) -> Any`

Get a repository security advisory.

`GET /repos/{owner}/{repo}/security-advisories/{ghsa_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `security_advisories_update_repository_advisory(owner: str, repo: str, ghsa_id: str, body: dict[str, typing.Any]) -> Any`

Update a repository security advisory.

`PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id}`

- Flags: neither
- A step that uses it is safe: no

### `security_advisories_list_repository_advisory_comments(owner: str, repo: str, ghsa_id: str, since: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List repository security advisory comments.

`GET /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments`

- Flags: read-only
- A step that uses it is safe: yes

### `security_advisories_create_repository_advisory_comment(owner: str, repo: str, ghsa_id: str, body: dict[str, typing.Any]) -> Any`

Create a repository advisory comment.

`POST /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments`

- Flags: neither
- A step that uses it is safe: no

### `security_advisories_get_repository_advisory_comment(owner: str, repo: str, ghsa_id: str, comment_id: int) -> Any`

Get a repository advisory comment.

`GET /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments/{comment_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `security_advisories_update_repository_advisory_comment(owner: str, repo: str, ghsa_id: str, comment_id: int, body: dict[str, typing.Any]) -> Any`

Update a repository advisory comment.

`PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments/{comment_id}`

- Flags: neither
- A step that uses it is safe: no

### `security_advisories_create_repository_advisory_cve_request(owner: str, repo: str, ghsa_id: str) -> Any`

Request a CVE for a repository security advisory.

`POST /repos/{owner}/{repo}/security-advisories/{ghsa_id}/cve`

- Flags: neither
- A step that uses it is safe: no

### `security_advisories_create_fork(owner: str, repo: str, ghsa_id: str) -> Any`

Create a temporary private fork.

`POST /repos/{owner}/{repo}/security-advisories/{ghsa_id}/forks`

- Flags: neither
- A step that uses it is safe: no
