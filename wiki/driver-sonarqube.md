# Driver `sonarqube`

Read the quality gate, issues and measures of a project, and answer to issues.

Package `skein-drivers-sonarqube` · interface 1

## Capabilities

### `api_qualitygates_project_status(projectKey: str | None = None, projectId: str | None = None, analysisId: str | None = None, branch: str | None = None, pullRequest: str | None = None) -> Any`

Whether a project passes its quality gate. Name it with `projectKey`, `projectId` or
`analysisId`; the answer is `projectStatus`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_issues_search(components: str | list[str] | None = None, componentKeys: str | list[str] | None = None, organization: str | None = None, issueStatuses: str | list[str] | None = None, statuses: str | list[str] | None = None, resolved: bool | None = None, resolutions: str | list[str] | None = None, impactSeverities: str | list[str] | None = None, impactSoftwareQualities: str | list[str] | None = None, severities: str | list[str] | None = None, types: str | list[str] | None = None, rules: str | list[str] | None = None, tags: str | list[str] | None = None, languages: str | list[str] | None = None, assignees: str | list[str] | None = None, createdAfter: str | None = None, branch: str | None = None, pullRequest: str | None = None, s: str | None = None, asc: bool | None = None, additionalFields: str | list[str] | None = None, facets: str | list[str] | None = None, p: int | None = None, ps: int | None = None) -> Any`

The issues, all pages up to 10000. A Server names the project with `components`, a Cloud
with `componentKeys` and `organization`. Open ones: `issueStatuses="OPEN,CONFIRMED"`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_measures_component(component: str, metricKeys: str | list[str], additionalFields: str | list[str] | None = None, branch: str | None = None, pullRequest: str | None = None) -> Any`

Measures of a project or a file, such as `metricKeys="coverage"`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_hotspots_search(project: str | None = None, projectKey: str | None = None, hotspots: str | list[str] | None = None, files: str | list[str] | None = None, status: str | None = None, resolution: str | None = None, branch: str | None = None, pullRequest: str | None = None, onlyMine: bool | None = None, p: int | None = None, ps: int | None = None) -> Any`

The security hotspots a person should look at, all pages up to 10000. A Server names the
project with `project`, the Cloud with `projectKey`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_ce_task(id: str, additionalFields: str | list[str] | None = None) -> Any`

A task of the compute engine: `task.status` says whether an analysis is finished.

- Flags: read-only
- A step that uses it is safe: yes

### `api_issues_add_comment(issue: str, text: str) -> Any`

Add a comment to an issue. Sending it twice adds it twice.

- Flags: neither
- A step that uses it is safe: no

### `api_issues_do_transition(issue: str, transition: str, comment: str | None = None) -> Any`

Change the state of an issue: `accept`, `falsepositive`, `reopen`, and more. `comment` is
taken by the Cloud.

- Flags: neither
- A step that uses it is safe: no

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Call any address that reads, such as `/api/webservices/list`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_head(path: str, params: dict[str, typing.Any] | None = None) -> Any`

The status and headers of an address.

- Flags: read-only
- A step that uses it is safe: yes

### `api_put(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send a `PUT`, for version 2 of the Web API.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_delete(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send a `DELETE`, for version 2 of the Web API.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send a `POST`. Version 1 takes its values in `params`.

- Flags: neither
- A step that uses it is safe: no

### `api_patch(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send a `PATCH`, for version 2 of the Web API.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `ScriptedSonarQube`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.sonarqube]
use = "skein_drivers_sonarqube.driver:ScriptedSonarQube"
```

Install: `uv add "skein-drivers-sonarqube @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/sonarqube"`

No settings.

### `SonarQubeApi`

Calls SonarQube Server or SonarQube Cloud.

```toml
[drivers.sonarqube]
use = "skein_drivers_sonarqube.driver:SonarQubeApi"
```

Install: `uv add "skein-drivers-sonarqube @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/sonarqube"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the server; https://sonarcloud.io for SonarQube Cloud. | `base_url` | `SKEIN_DRIVERS__SONARQUBE__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__SONARQUBE__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__SONARQUBE__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__SONARQUBE__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__SONARQUBE__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__SONARQUBE__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__SONARQUBE__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__SONARQUBE__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-sonarqube/0.1.0" | no | The name the server sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__SONARQUBE__USER_AGENT` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the service likes. | `page_size` | `SKEIN_DRIVERS__SONARQUBE__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__SONARQUBE__MAX_PAGES` |

## Example fake script

```yaml
# Written by hand from the reference of the Web API. Real answers are in <capability>.json.
answers:
  api_get: {}
  api_download: {path: out, size: 0, sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}
  api_head: {status: 200, headers: {}}
  api_put: null
  api_delete: null
  api_post: {}
  api_patch: {}
  api_ce_task: {"task": {"id": "AYa1", "type": "REPORT", "componentKey": "my_app", "status": "SUCCESS"}}
  api_hotspots_search: {"paging": {"pageIndex": 1, "pageSize": 100, "total": 1}, "hotspots": [{"key": "AX-9", "component": "my_app:src/app.py", "line": 30, "message": "Make sure that this is safe.", "status": "TO_REVIEW"}], "components": []}
  api_issues_add_comment: {"issue": {"key": "AX-1", "comments": [{"markdown": "Looks right."}]}}
  api_issues_do_transition: {"issue": {"key": "AX-1", "issueStatus": "ACCEPTED"}}
  api_issues_search: {"paging": {"pageIndex": 1, "pageSize": 100, "total": 1}, "issues": [{"key": "AX-1", "rule": "python:S1481", "severity": "MINOR", "component": "my_app:src/app.py", "line": 12, "message": "Remove the unused local variable.", "status": "OPEN", "type": "CODE_SMELL"}], "components": []}
  api_measures_component: {"component": {"key": "my_app", "measures": [{"metric": "coverage", "value": "83.1"}]}}
  api_qualitygates_project_status: {"projectStatus": {"status": "ERROR", "conditions": [{"status": "ERROR", "metricKey": "new_coverage", "comparator": "LT", "errorThreshold": "80", "actualValue": "71.4"}]}}
```
