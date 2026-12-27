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
