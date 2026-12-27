# Driver `github`: interactions

[All groups](driver-github.md)

## Capabilities

### `interactions_get_restrictions_for_org(org: str) -> Any`

Get interaction restrictions for an organization.

`GET /orgs/{org}/interaction-limits`

- Flags: read-only
- A step that uses it is safe: yes

### `interactions_set_restrictions_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Set interaction restrictions for an organization.

`PUT /orgs/{org}/interaction-limits`

- Flags: idempotent
- A step that uses it is safe: yes

### `interactions_remove_restrictions_for_org(org: str) -> Any`

Remove interaction restrictions for an organization.

`DELETE /orgs/{org}/interaction-limits`

- Flags: idempotent
- A step that uses it is safe: yes

### `interactions_get_pull_request_creation_cap_for_org(org: str) -> Any`

Get pull request creation cap for an org.

`GET /orgs/{org}/interaction-limits/pulls/creation-cap`

- Flags: read-only
- A step that uses it is safe: yes

### `interactions_update_pull_request_creation_cap_for_org(org: str, body: dict[str, typing.Any]) -> Any`

Update pull request creation cap for an org.

`PATCH /orgs/{org}/interaction-limits/pulls/creation-cap`

- Flags: neither
- A step that uses it is safe: no

### `interactions_get_restrictions_for_repo(owner: str, repo: str) -> Any`

Get interaction restrictions for a repository.

`GET /repos/{owner}/{repo}/interaction-limits`

- Flags: read-only
- A step that uses it is safe: yes

### `interactions_set_restrictions_for_repo(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Set interaction restrictions for a repository.

`PUT /repos/{owner}/{repo}/interaction-limits`

- Flags: idempotent
- A step that uses it is safe: yes

### `interactions_remove_restrictions_for_repo(owner: str, repo: str) -> Any`

Remove interaction restrictions for a repository.

`DELETE /repos/{owner}/{repo}/interaction-limits`

- Flags: idempotent
- A step that uses it is safe: yes

### `interactions_get_pull_request_bypass_list_for_repo(owner: str, repo: str) -> Any`

Get pull request creation cap bypass list for a repository.

`GET /repos/{owner}/{repo}/interaction-limits/pulls/bypass-list`

- Flags: read-only
- A step that uses it is safe: yes

### `interactions_set_pull_request_bypass_list_for_repo(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Add users to the pull request creation cap bypass list for a repository.

`PUT /repos/{owner}/{repo}/interaction-limits/pulls/bypass-list`

- Flags: idempotent
- A step that uses it is safe: yes

### `interactions_remove_pull_request_bypass_list_for_repo(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Remove users from the pull request creation cap bypass list for a repository.

`DELETE /repos/{owner}/{repo}/interaction-limits/pulls/bypass-list`

- Flags: idempotent
- A step that uses it is safe: yes

### `interactions_get_pull_request_creation_cap_for_repo(owner: str, repo: str) -> Any`

Get pull request creation cap for a repository.

`GET /repos/{owner}/{repo}/interaction-limits/pulls/creation-cap`

- Flags: read-only
- A step that uses it is safe: yes

### `interactions_update_pull_request_creation_cap_for_repo(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Update pull request creation cap for a repository.

`PATCH /repos/{owner}/{repo}/interaction-limits/pulls/creation-cap`

- Flags: neither
- A step that uses it is safe: no

### `interactions_get_restrictions_for_authenticated_user() -> Any`

Get interaction restrictions for your public repositories.

`GET /user/interaction-limits`

- Flags: read-only
- A step that uses it is safe: yes

### `interactions_set_restrictions_for_authenticated_user(body: dict[str, typing.Any]) -> Any`

Set interaction restrictions for your public repositories.

`PUT /user/interaction-limits`

- Flags: idempotent
- A step that uses it is safe: yes

### `interactions_remove_restrictions_for_authenticated_user() -> Any`

Remove interaction restrictions from your public repositories.

`DELETE /user/interaction-limits`

- Flags: idempotent
- A step that uses it is safe: yes
