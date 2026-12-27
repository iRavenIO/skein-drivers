# Driver `github`: checks

[All groups](driver-github.md)

## Capabilities

### `checks_create(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a check run.

`POST /repos/{owner}/{repo}/check-runs`

- Flags: neither
- A step that uses it is safe: no

### `checks_get(owner: str, repo: str, check_run_id: int) -> Any`

Get a check run.

`GET /repos/{owner}/{repo}/check-runs/{check_run_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `checks_update(owner: str, repo: str, check_run_id: int, body: dict[str, typing.Any]) -> Any`

Update a check run.

`PATCH /repos/{owner}/{repo}/check-runs/{check_run_id}`

- Flags: neither
- A step that uses it is safe: no

### `checks_list_annotations(owner: str, repo: str, check_run_id: int, per_page: int | None = None, page: int | None = None) -> Any`

List check run annotations.

`GET /repos/{owner}/{repo}/check-runs/{check_run_id}/annotations`

- Flags: read-only
- A step that uses it is safe: yes

### `checks_rerequest_run(owner: str, repo: str, check_run_id: int) -> Any`

Rerequest a check run.

`POST /repos/{owner}/{repo}/check-runs/{check_run_id}/rerequest`

- Flags: neither
- A step that uses it is safe: no

### `checks_create_suite(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a check suite.

`POST /repos/{owner}/{repo}/check-suites`

- Flags: neither
- A step that uses it is safe: no

### `checks_set_suites_preferences(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Update repository preferences for check suites.

`PATCH /repos/{owner}/{repo}/check-suites/preferences`

- Flags: neither
- A step that uses it is safe: no

### `checks_get_suite(owner: str, repo: str, check_suite_id: int) -> Any`

Get a check suite.

`GET /repos/{owner}/{repo}/check-suites/{check_suite_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `checks_list_for_suite(owner: str, repo: str, check_suite_id: int, check_name: str | None = None, status: str | None = None, filter: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List check runs in a check suite.

`GET /repos/{owner}/{repo}/check-suites/{check_suite_id}/check-runs`

- Flags: read-only
- A step that uses it is safe: yes

### `checks_rerequest_suite(owner: str, repo: str, check_suite_id: int) -> Any`

Rerequest a check suite.

`POST /repos/{owner}/{repo}/check-suites/{check_suite_id}/rerequest`

- Flags: neither
- A step that uses it is safe: no

### `checks_list_for_ref(owner: str, repo: str, ref: str, check_name: str | None = None, status: str | None = None, filter: str | None = None, per_page: int | None = None, page: int | None = None, app_id: int | None = None) -> Any`

List check runs for a Git reference.

`GET /repos/{owner}/{repo}/commits/{ref}/check-runs`

- Flags: read-only
- A step that uses it is safe: yes

### `checks_list_suites_for_ref(owner: str, repo: str, ref: str, app_id: int | None = None, check_name: str | None = None, per_page: int | None = None, page: int | None = None) -> Any`

List check suites for a Git reference.

`GET /repos/{owner}/{repo}/commits/{ref}/check-suites`

- Flags: read-only
- A step that uses it is safe: yes
