# Driver `gitlab`: Vulnerabilities

[All groups](driver-gitlab.md)

## Capabilities

### `post_security_projects_vulnerability_exports(id: str | int, body: dict[str, typing.Any] | None = None) -> Any`

Create a project-level vulnerability export.

`POST /api/v4/security/projects/{id}/vulnerability_exports`

- Flags: neither
- A step that uses it is safe: no

### `post_security_groups_vulnerability_exports(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Create a group-level vulnerability export.

`POST /api/v4/security/groups/{id}/vulnerability_exports`

- Flags: neither
- A step that uses it is safe: no

### `post_security_vulnerability_exports(body: dict[str, typing.Any] | None = None) -> Any`

Create an instance-level vulnerability export.

`POST /api/v4/security/vulnerability_exports`

- Flags: neither
- A step that uses it is safe: no

### `get_security_vulnerability_exports_by_id(id: int) -> Any`

Retrieve a vulnerability export.

`GET /api/v4/security/vulnerability_exports/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_security_vulnerability_exports_download(id: int) -> Any`

Download a vulnerability export.

`GET /api/v4/security/vulnerability_exports/{id}/download`

- Flags: read-only
- A step that uses it is safe: yes

### `post_security_projects_vulnerability_archive_exports(id: str | int, body: dict[str, typing.Any]) -> Any`

Create an export for archived vulnerabilities.

`POST /api/v4/security/projects/{id}/vulnerability_archive_exports`

- Flags: neither
- A step that uses it is safe: no

### `get_security_vulnerability_archive_exports_by_id(id: int) -> Any`

Retrieve a vulnerability archive export.

`GET /api/v4/security/vulnerability_archive_exports/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_security_vulnerability_archive_exports_download(id: int) -> Any`

Download a vulnerability archive export.

`GET /api/v4/security/vulnerability_archive_exports/{id}/download`

- Flags: read-only
- A step that uses it is safe: yes

### `get_vulnerabilities_issue_links(id: int) -> Any`

Get related issues for a vulnerability.

`GET /api/v4/vulnerabilities/{id}/issue_links`

- Flags: read-only
- A step that uses it is safe: yes

### `post_vulnerabilities_issue_links(id: int, body: dict[str, typing.Any]) -> Any`

Relate an issue to a vulnerability.

`POST /api/v4/vulnerabilities/{id}/issue_links`

- Flags: neither
- A step that uses it is safe: no

### `delete_vulnerabilities_issue_links_by_issue_link_id(id: int, issue_link_id: int) -> Any`

Delete a link between an issue and a vulnerability.

`DELETE /api/v4/vulnerabilities/{id}/issue_links/{issue_link_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_projects_vulnerability_findings(id: str | int, report_type: list[str] | None = None, scope: str | None = None, severity: list[str] | None = None, pipeline_id: str | None = None, page: int | None = None, per_page: int | None = None) -> Any`

List all project vulnerability findings.

`GET /api/v4/projects/{id}/vulnerability_findings`

- Flags: read-only
- A step that uses it is safe: yes

### `post_vulnerabilities_flags_ai_detection(vulnerability_id: str, body: dict[str, typing.Any]) -> Any`

Update AI False Positive Detection results.

`POST /api/v4/vulnerabilities/{vulnerability_id}/flags/ai_detection`

- Flags: neither
- A step that uses it is safe: no

### `get_vulnerabilities_by_id(id: str) -> Any`

Retrieve a vulnerability.

`GET /api/v4/vulnerabilities/{id}`

- Flags: read-only
- A step that uses it is safe: yes

### `post_vulnerabilities_resolve(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Resolve a vulnerability.

`POST /api/v4/vulnerabilities/{id}/resolve`

- Flags: neither
- A step that uses it is safe: no

### `post_vulnerabilities_dismiss(id: str) -> Any`

Dismiss a vulnerability.

`POST /api/v4/vulnerabilities/{id}/dismiss`

- Flags: neither
- A step that uses it is safe: no

### `post_vulnerabilities_confirm(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Confirm a vulnerability.

`POST /api/v4/vulnerabilities/{id}/confirm`

- Flags: neither
- A step that uses it is safe: no

### `post_vulnerabilities_revert(id: str, body: dict[str, typing.Any] | None = None) -> Any`

Revert a vulnerability to detected state.

`POST /api/v4/vulnerabilities/{id}/revert`

- Flags: neither
- A step that uses it is safe: no

### `get_projects_vulnerabilities(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all project vulnerabilities.

`GET /api/v4/projects/{id}/vulnerabilities`

- Flags: read-only
- A step that uses it is safe: yes

### `post_projects_vulnerabilities(id: str | int, body: dict[str, typing.Any]) -> Any`

Create a new vulnerability.

`POST /api/v4/projects/{id}/vulnerabilities`

- Flags: neither
- A step that uses it is safe: no
