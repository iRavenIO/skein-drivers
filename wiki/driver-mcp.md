# Driver `mcp`

Use the tools of an MCP server.

Package `skein-drivers-mcp` · interface 1

## How to use

```toml
# skein.toml
[drivers.mcp]
use = "skein_drivers_mcp:McpClient"
```

```yaml
# config/drivers/mcp.yaml
command: uvx
args: [mcp-server-time, --local-timezone, Europe/Berlin]
env: [PATH, HOME]
```

Or `url: https://mcp.example.com/mcp` in place of the three lines. Read-only tools, secrets, versions and errors: [docs/mcp.md](../docs/mcp.md).

## Capabilities

### `tools() -> list[dict[str, typing.Any]]`

Every tool, as the server describes it: `name`, `description`, `inputSchema`,
`annotations` and more.

- Flags: read-only
- A step that uses it is safe: yes

### `call_read(tool: str, arguments: dict[str, typing.Any] | None = None) -> dict[str, typing.Any]`

Call a tool that the server marks as read-only, and give `text`, `data` and
`content`. Any other tool is refused, because this call may be repeated.

- Flags: read-only
- A step that uses it is safe: yes

### `call(tool: str, arguments: dict[str, typing.Any] | None = None) -> dict[str, typing.Any]`

Call a tool and give `text`, `data` and `content`. It may change something, so it
is never repeated.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `McpClient`

Talks to a server over stdio or over streamable HTTP.

```toml
[drivers.mcp]
use = "skein_drivers_mcp.driver:McpClient"
```

Install: `uv add skein-drivers-mcp`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `command` | str | "" | no | The command that starts the server: a name or an absolute path. | `command` | `SKEIN_DRIVERS__MCP__COMMAND` |
| `args` | list[str] | [] | no | The arguments of the command. | `args` | `SKEIN_DRIVERS__MCP__ARGS` |
| `url` | str | "" | no | The address of a server over HTTP, in place of `command`. | `url` | `SKEIN_DRIVERS__MCP__URL` |
| `env` | list[str] | [] | no | The variables the command gets, by name; NAME:secret is masked in the answers. | `env` | `SKEIN_DRIVERS__MCP__ENV` |
| `headers` | str \| None | null | yes | Headers for a server with a `url`, one on each line: Authorization: Bearer <token>. | none: environment only | `SKEIN_DRIVERS__MCP__HEADERS` |
| `timeout` | float | 60.0 | no | Seconds to wait for one answer of the server. | `timeout` | `SKEIN_DRIVERS__MCP__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer over HTTP above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__MCP__MAX_ANSWER_MB` |

## Example fake script

```yaml
# A fake script for the Mcp contract: scripted answers, no server is asked.
answers:
  tools:
    - name: get_weather
      description: The weather in a city.
      inputSchema:
        type: object
        properties: {city: {type: string}}
        required: [city]
      annotations: {readOnlyHint: true}
  call_read:
    text: '{"temperature": 21}'
    data: {temperature: 21}
    content: [{type: text, text: '{"temperature": 21}'}]
  call:
    text: The note is saved.
    data: null
    content: [{type: text, text: The note is saved.}]
```
