# Driver `gitlab`: Software composition analysis

[All groups](driver-gitlab.md)

## Capabilities

### `post_jobs_sbom_scans_authorize(id: int, body: dict[str, typing.Any] | None = None) -> Any`

Authorize SBOM file upload.

`POST /api/v4/jobs/{id}/sbom_scans/authorize`

- Flags: neither
- A step that uses it is safe: no

### `post_jobs_sbom_scans(id: int, body: dict[str, typing.Any]) -> Any`

Upload an SBOM file.

`POST /api/v4/jobs/{id}/sbom_scans`

- Flags: neither
- A step that uses it is safe: no

### `post_jobs_sbom_scans_by_sbom_digest(id: int, sbom_digest: str, body: dict[str, typing.Any]) -> Any`

Reuse SBOM scan results.

`POST /api/v4/jobs/{id}/sbom_scans/{sbom_digest}`

- Flags: neither
- A step that uses it is safe: no

### `get_jobs_sbom_scans_by_sbom_digest(id: int, sbom_digest: int) -> Any`

Download an SBOM scan result.

`GET /api/v4/jobs/{id}/sbom_scans/{sbom_digest}`

- Flags: read-only
- A step that uses it is safe: yes
