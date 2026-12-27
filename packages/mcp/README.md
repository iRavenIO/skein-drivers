<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-mcp

The `mcp` driver for Skein uses the tools of any MCP server, started as a command or reached at an address.

```skein
FLOW: Read the weather

  WHEN the weather in {input.city} is read
    AS [weather]
```

```text
$ skein run flows/weather.skein --input city=Paris --driver mcp=fake:fakes/mcp.yaml
flows/weather.skein  1 line

ok       line 3  the weather in {input.city} is read                       1.2 s
         Paris has 21 degrees

passed   1 line in 1.2 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055150-88cb
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.mcp]
use = "skein_drivers_mcp:McpClient"
```

`steps/weather.py` has the step. `call_read` refuses a tool that the server does not mark as read-only:

```python
from skein import Result, when


@when(
    "the weather in {city} is read",
    drivers={"mcp": ["call_read"]},
    outputs={"temperature": int},
)
def read_weather(ctx, city):
    """Ask a tool of the server."""
    found = ctx.drivers.mcp.call_read("get_weather", {"city": city})
    ctx.log.info("%s has %d degrees", city, found["data"]["temperature"])
    return Result(0, outputs={"temperature": found["data"]["temperature"]})
```

`fakes/mcp.yaml` answers in place of the service. To ask the real one, leave out `--driver` and name your server ([Settings](#settings)):

```yaml
answers:
  call_read:
    text: '{"temperature": 21}'
    data: {temperature: 21}
    content: [{type: text, text: '{"temperature": 21}'}]
```

## Install

```console
uv add "skein-drivers-mcp @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/mcp"
```

## Settings

A server that is a command:

```yaml
# config/drivers/mcp.yaml
command: uvx
args: [mcp-server-time, --local-timezone, Europe/Berlin]
env: [PATH, HOME]
```

A server with an address has the one setting `url` in their place:

```yaml
# config/drivers/mcp.yaml
url: "https://mcp.example.com/mcp"
```

For a server that wants a token, see [A server with an address](../../docs/mcp.md#a-server-with-an-address).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_mcp/](src/skein_drivers_mcp/README.md) | the code |
| [fixtures/](fixtures/README.md) | example answers for a fake of the driver |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `httpx2`.

## Test it

```console
uv run pytest packages/mcp -q
```

## Not finished

- Tools only: no resources and no prompts of a server. No login with OAuth.
- An answer over HTTP that breaks off is not taken up again; the call fails.
- No service on the internet and no Linux machine was tried. Windows is not supported.

## Documents

[docs/mcp.md](../../docs/mcp.md) explains the driver in full. [driver-mcp](../../wiki/driver-mcp.md) is the generated page of its capabilities and settings.
