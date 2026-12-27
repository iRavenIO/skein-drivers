# Driver `github`: code-quality

[All groups](driver-github.md)

## Capabilities

### `code_quality_list_findings_for_repo(owner: str, repo: str, per_page: int | None = None, direction: str | None = None, before: str | None = None, after: str | None = None, state: str | None = None) -> Any`

List code quality findings for a repository.

`GET /repos/{owner}/{repo}/code-quality/findings`

- Flags: read-only
- A step that uses it is safe: yes

### `code_quality_get_finding(owner: str, repo: str, finding_number: int) -> Any`

Get a code quality finding.

`GET /repos/{owner}/{repo}/code-quality/findings/{finding_number}`

- Flags: read-only
- A step that uses it is safe: yes

### `code_quality_get_setup(owner: str, repo: str) -> Any`

Get a code quality setup configuration.

`GET /repos/{owner}/{repo}/code-quality/setup`

- Flags: read-only
- A step that uses it is safe: yes

### `code_quality_update_setup(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Update a code quality setup configuration.

`PATCH /repos/{owner}/{repo}/code-quality/setup`

- Flags: neither
- A step that uses it is safe: no
