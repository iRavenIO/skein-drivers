# Driver `gitlab`: Metadata

[All groups](driver-gitlab.md)

## Capabilities

### `get_metadata() -> Any`

Retrieve metadata information for this GitLab instance.

`GET /api/v4/metadata`

- Flags: read-only
- A step that uses it is safe: yes

### `get_version() -> Any`

Retrieves version information for the GitLab instance.

`GET /api/v4/version`

- Flags: read-only
- A step that uses it is safe: yes
