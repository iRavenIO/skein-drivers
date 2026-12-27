# Driver `gitlab`: GLQL

[All groups](driver-gitlab.md)

## Capabilities

### `post_glql(body: dict[str, typing.Any]) -> Any`

Execute a GLQL query.

`POST /api/v4/glql`

- Flags: neither
- A step that uses it is safe: no

### `get_glql_schema() -> Any`

Retrieve the GLQL schema.

`GET /api/v4/glql/schema`

- Flags: read-only
- A step that uses it is safe: yes
