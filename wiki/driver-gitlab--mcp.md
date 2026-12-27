# Driver `gitlab`: MCP

[All groups](driver-gitlab.md)

## Capabilities

### `post_mcp(body: dict[str, typing.Any]) -> Any`

Create MCP request handler.

`POST /api/v4/mcp`

- Flags: neither
- A step that uses it is safe: no

### `get_mcp() -> Any`

Get MCP response listener.

`GET /api/v4/mcp`

- Flags: read-only
- A step that uses it is safe: yes
