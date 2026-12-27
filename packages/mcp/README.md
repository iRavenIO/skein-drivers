<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add skein-drivers-mcp
```

## Settings

Write settings in `config/drivers/mcp.yaml`, or as variables such as `SKEIN_DRIVERS__MCP__TIMEOUT`. Secrets come only from the environment.
A binding has either `command` or `url`.

| Setting | Default | Meaning |
|---|---|---|
| `command` | empty | The command that starts the server: a name or an absolute path. |
| `args` | `[]` | The arguments of the command. |
| `env` | `[]` | The variables that the command gets, by name. `NAME:secret` is masked in the answers. |
| `url` | empty | The address of a server over HTTP. |
| `headers` (secret) | none | Headers for `url`, one on each line: `Authorization: Bearer <token>`. |
| `timeout` | 60.0 | Seconds to wait for one answer. |
| `max_answer_mb` | 64 | A larger answer over HTTP is refused. |

```yaml
# config/drivers/mcp.yaml
command: uvx
args: [mcp-server-time, --local-timezone, Europe/Berlin]
env: [PATH, HOME]
```

For a server with an address:

```yaml
# config/drivers/mcp.yaml
url: "https://mcp.example.com/mcp"
```

Put a key into `headers`, not into `url`: a message of the driver shows the path of the address. The `httpx2` and `httpcore2` loggers show a request to the server without its address, and no setting turns the address on.

## Methods

| Capability | What it does |
|---|---|
| `tools()` | Every tool as the server describes it. Repeatable. |
| `call_read(tool, arguments=None)` | Calls a tool that the server marks as read-only and returns `text`, `data` and `content`. Repeatable. |
| `call(tool, arguments=None)` | Calls any tool. It may change something, so the core never repeats it. |

## Limits

- Tools only: no resources and no prompts. No OAuth login.
- A broken answer over HTTP is not resumed: the call fails.
- Windows is not supported.

## When it fails

| Message | What to do |
|---|---|
| `a binding has either command or url` | Set one of the two. |
| `there is no such command on PATH` | Give an absolute path, or put `PATH` into `env`. |
| `no answer in <n> s` | Raise `timeout`. |
| `the server refused` | Read the message of the server after the colon. |
| `the answer is above max_answer_mb` | Ask the tool for less, or raise `max_answer_mb`. |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_mcp/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/mcp/src/skein_drivers_mcp/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/mcp/fixtures/README.md) | example answers for a fake of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/mcp/tests/README.md) | the tests |

It needs the core (`skein`) and `httpx2`.

## Test it

```console
uv run pytest packages/mcp -q
```

## Not finished

- It was not tested on Linux or against a public service.

## Documents

[docs/mcp.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/mcp.md) explains the driver in full. [driver-mcp](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-mcp.md) is the generated page of its capabilities and settings.
