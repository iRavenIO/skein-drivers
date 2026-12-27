# Driver `gitlab`: Attestations

[All groups](driver-gitlab.md)

## Capabilities

### `get_projects_attestations_signing_certificates(id: str | int, page: int | None = None, per_page: int | None = None) -> Any`

List all signing certificates for a project.

`GET /api/v4/projects/{id}/attestations/signing_certificates`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_attestations_by_subject_digest(id: str | int, subject_digest: str) -> Any`

List all attestations for a project.

`GET /api/v4/projects/{id}/attestations/{subject_digest}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_projects_attestations_download(id: str | int, attestation_iid: str | int) -> Any`

Retrieve an attestation bundle.

`GET /api/v4/projects/{id}/attestations/{attestation_iid}/download`

- Flags: read-only
- A step that uses it is safe: yes
