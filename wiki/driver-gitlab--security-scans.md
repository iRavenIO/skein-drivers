# Driver `gitlab`: Security scans

[All groups](driver-gitlab.md)

## Capabilities

### `post_projects_security_scans_sast_by_sast_endpoint(id: str | int, sast_endpoint: str, body: dict[str, typing.Any]) -> Any`

Scan a file for vulnerabilities.

`POST /api/v4/projects/{id}/security_scans/sast/{sast_endpoint}`

- Flags: neither
- A step that uses it is safe: no
