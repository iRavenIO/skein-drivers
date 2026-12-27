# Driver `gitlab`: Compliance policy settings

[All groups](driver-gitlab.md)

## Capabilities

### `patch_projects_compliance_external_controls_status(id: str | int, control_id: int, body: dict[str, typing.Any]) -> Any`

Set status of an external control.

`PATCH /api/v4/projects/{id}/compliance_external_controls/{control_id}/status`

- Flags: neither
- A step that uses it is safe: no

### `get_admin_security_compliance_policy_settings() -> Any`

Retrieve security policy settings.

`GET /api/v4/admin/security/compliance_policy_settings`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_security_compliance_policy_settings(body: dict[str, typing.Any]) -> Any`

Update security policy settings.

`PUT /api/v4/admin/security/compliance_policy_settings`

- Flags: idempotent
- A step that uses it is safe: yes
