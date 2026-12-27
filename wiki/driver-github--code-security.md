# Driver `github`: code-security

[All groups](driver-github.md)

## Capabilities

### `code_security_get_configurations_for_enterprise(enterprise: str, per_page: int | None = None, before: str | None = None, after: str | None = None) -> Any`

Get code security configurations for an enterprise.

`GET /enterprises/{enterprise}/code-security/configurations`

- Flags: read-only
- A step that uses it is safe: yes

### `code_security_create_configuration_for_enterprise(enterprise: str, body: dict[str, typing.Any]) -> Any`

Create a code security configuration for an enterprise.

`POST /enterprises/{enterprise}/code-security/configurations`

- Flags: neither
- A step that uses it is safe: no

### `code_security_get_default_configurations_for_enterprise(enterprise: str) -> Any`

Get default code security configurations for an enterprise.

`GET /enterprises/{enterprise}/code-security/configurations/defaults`

- Flags: read-only
- A step that uses it is safe: yes

### `code_security_get_single_configuration_for_enterprise(enterprise: str, configuration_id: int) -> Any`

Retrieve a code security configuration of an enterprise.

`GET /enterprises/{enterprise}/code-security/configurations/{configuration_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `code_security_update_enterprise_configuration(enterprise: str, configuration_id: int, body: dict[str, typing.Any]) -> Any`

Update a custom code security configuration for an enterprise.

`PATCH /enterprises/{enterprise}/code-security/configurations/{configuration_id}`

- Flags: neither
- A step that uses it is safe: no

### `code_security_delete_configuration_for_enterprise(enterprise: str, configuration_id: int) -> Any`

Delete a code security configuration for an enterprise.

`DELETE /enterprises/{enterprise}/code-security/configurations/{configuration_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `code_security_attach_enterprise_configuration(enterprise: str, configuration_id: int, body: dict[str, typing.Any]) -> Any`

Attach an enterprise configuration to repositories.

`POST /enterprises/{enterprise}/code-security/configurations/{configuration_id}/attach`

- Flags: neither
- A step that uses it is safe: no

### `code_security_set_configuration_as_default_for_enterprise(enterprise: str, configuration_id: int, body: dict[str, typing.Any]) -> Any`

Set a code security configuration as a default for an enterprise.

`PUT /enterprises/{enterprise}/code-security/configurations/{configuration_id}/defaults`

- Flags: idempotent
- A step that uses it is safe: yes

### `code_security_get_repositories_for_enterprise_configuration(enterprise: str, configuration_id: int, per_page: int | None = None, before: str | None = None, after: str | None = None, status: str | None = None) -> Any`

Get repositories associated with an enterprise code security configuration.

`GET /enterprises/{enterprise}/code-security/configurations/{configuration_id}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `code_security_get_configurations_for_org(org: str, target_type: str | None = None, per_page: int | None = None, before: str | None = None, after: str | None = None) -> Any`

Get code security configurations for an organization.

`GET /orgs/{org}/code-security/configurations`

- Flags: read-only
- A step that uses it is safe: yes

### `code_security_create_configuration(org: str, body: dict[str, typing.Any]) -> Any`

Create a code security configuration.

`POST /orgs/{org}/code-security/configurations`

- Flags: neither
- A step that uses it is safe: no

### `code_security_get_default_configurations(org: str) -> Any`

Get default code security configurations.

`GET /orgs/{org}/code-security/configurations/defaults`

- Flags: read-only
- A step that uses it is safe: yes

### `code_security_detach_configuration(org: str, body: dict[str, typing.Any]) -> Any`

Detach configurations from repositories.

`DELETE /orgs/{org}/code-security/configurations/detach`

- Flags: idempotent
- A step that uses it is safe: yes

### `code_security_get_configuration(org: str, configuration_id: int) -> Any`

Get a code security configuration.

`GET /orgs/{org}/code-security/configurations/{configuration_id}`

- Flags: read-only
- A step that uses it is safe: yes

### `code_security_update_configuration(org: str, configuration_id: int, body: dict[str, typing.Any]) -> Any`

Update a code security configuration.

`PATCH /orgs/{org}/code-security/configurations/{configuration_id}`

- Flags: neither
- A step that uses it is safe: no

### `code_security_delete_configuration(org: str, configuration_id: int) -> Any`

Delete a code security configuration.

`DELETE /orgs/{org}/code-security/configurations/{configuration_id}`

- Flags: idempotent
- A step that uses it is safe: yes

### `code_security_attach_configuration(org: str, configuration_id: int, body: dict[str, typing.Any]) -> Any`

Attach a configuration to repositories.

`POST /orgs/{org}/code-security/configurations/{configuration_id}/attach`

- Flags: neither
- A step that uses it is safe: no

### `code_security_set_configuration_as_default(org: str, configuration_id: int, body: dict[str, typing.Any]) -> Any`

Set a code security configuration as a default for an organization.

`PUT /orgs/{org}/code-security/configurations/{configuration_id}/defaults`

- Flags: idempotent
- A step that uses it is safe: yes

### `code_security_get_repositories_for_configuration(org: str, configuration_id: int, per_page: int | None = None, before: str | None = None, after: str | None = None, status: str | None = None) -> Any`

Get repositories associated with a code security configuration.

`GET /orgs/{org}/code-security/configurations/{configuration_id}/repositories`

- Flags: read-only
- A step that uses it is safe: yes

### `code_security_get_configuration_for_repository(owner: str, repo: str) -> Any`

Get the code security configuration associated with a repository.

`GET /repos/{owner}/{repo}/code-security-configuration`

- Flags: read-only
- A step that uses it is safe: yes
