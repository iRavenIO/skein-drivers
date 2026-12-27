# The `mcp` driver

Package `skein-drivers-mcp`, import `skein_drivers_mcp`. It uses the tools of a server that speaks the [Model Context Protocol](https://modelcontextprotocol.io) (MCP). The server is a command that the driver starts, or an address.

## Use it

```toml
# skein.toml
[drivers.mcp]
use = "skein_drivers_mcp:McpClient"
```

A server that is a command:

```yaml
# config/drivers/mcp.yaml
command: uvx
args: [mcp-server-time, --local-timezone, Europe/Berlin]
env: [PATH, HOME]
```

A server with an address:

```yaml
# config/drivers/mcp.yaml
url: https://mcp.example.com/mcp
```

```python
from skein import Result, when


@when("the time in {zone} is read", drivers={"mcp": ["call_read"]}, outputs={"time": str})
def read_time(ctx, zone):
    """Ask the server for the time."""
    found = ctx.drivers.mcp.call_read("get_current_time", {"timezone": zone})
    return Result(0, outputs={"time": found["text"]})
```

This step works when the server marks the tool as read-only. For any other tool, use `call`. A second server is a second binding.

## Capabilities

| Capability | Flag | What it does |
|---|---|---|
| `tools()` | `read_only`: may be repeated, and runs in a dry run | gives every tool as the server describes it: `name`, `description`, `inputSchema`, `annotations` and more |
| `call_read(tool, arguments)` | `read_only` | calls a tool that the server marks as read-only, and refuses any other |
| `call(tool, arguments)` | none: never repeated | calls any tool |

- `arguments` map names to values that JSON can hold. Without them the tool gets an empty object.
- A tool is read-only when its `annotations` hold `readOnlyHint: true`. Without the mark it is not.
- **The mark is the word of the server.** The core repeats `call_read` and runs it in a dry run, so use it only with a server you trust.
- `call_read` reads the list of tools once for each job, and again after `tools()`.

### The result

Both calls give the same three fields:

| Field | What it holds |
|---|---|
| `text` | every text block of the answer, one after another, with a line break between them |
| `data` | the structured answer (`structuredContent`), or `None` when the tool gives none |
| `content` | every block as the server sent it, also images, sounds and links |

The driver does not compare `data` with the `outputSchema` of the tool.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `command` | The command that starts the server: a name on `PATH`, or an absolute path | empty |
| `args` | Its arguments, a list | empty |
| `url` | The address of a server, in place of `command` | empty |
| `env` | The variables the command gets: `NAME` or `NAME:secret` | empty: none |
| `timeout` | Seconds to wait for one answer of the server | 60 |
| `max_answer_mb` | An answer over HTTP above this many MB is refused | 64 |
| `headers` | Headers with a secret, from the environment | none |

A binding has either `command` or `url`. `args` and `env` belong to `command`, `headers` to `url`.

## A server that is a command

- It starts at the first call, in the root of the project, and lives for one job. Calls of one step reach the same process.
- No shell starts it. `;`, `$(…)` and `*` are plain letters in an argument.
- At the end of the job the driver closes the input of the server. After two seconds it sends `SIGTERM`, and two seconds later `SIGKILL`.
- When the server ends during a call, that call fails. The next call starts it again.
- A command that downloads its server first, such as `npx` or `uvx`, does so in the job. The download counts for `timeout`.

### The environment

The server gets the variables in `env` and no others. That holds for `PATH` and `HOME` too: `npx` and `uvx` need both.

The core reads this list and brings the variables to the worker, so a step does not name them. They are for the server: the step does not see them in `ctx.env`. For example:

```yaml
env: [PATH, HOME, "NOTES_KEY:secret"]
```

A variable that is not set stops the run before it starts, with the problem `P017`. For a secret, `skein check` and `skein plan` only warn.

Do not write a secret in `args` or in `url`: they are in the configuration, for everybody to read.

## A server with an address

The driver speaks streamable HTTP. It does not follow a redirect, so give the final address. A server that has only the old transport of 2024-11-05 (HTTP with a second address for events) does not work.

For a server that wants a token, set `headers` in the environment, one header on each line:

```console
export SKEIN_DRIVERS__MCP__HEADERS="Authorization: Bearer <token>"
```

When the variable is not set, the driver sends no headers of its own, and a server that wants a token refuses with 401 (kind `auth`). The driver has no login of its own (OAuth): it sends the token that you give it.

## Secrets

A value of `headers`, the token after `Bearer`, and a variable with `:secret` are masked in every answer and every error: as they are, in base64, in an address, in JSON, and each line of 8 or more characters. A secret of fewer than 4 characters is not masked. An error and a call record never hold the arguments of a call.

## Versions of the protocol

Written against the specification of **2026-07-28**, read on 23 December 2026.

| Version | How the driver speaks it |
|---|---|
| 2026-07-28 | without a handshake; the version goes with every request |
| 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05 | with the handshake `initialize`, and with a session over HTTP when the server wants one. 2024-11-05 only for a command |

The driver finds the version itself. It asks `server/discover` first; a server that does not know the question gets the handshake. A process that says nothing for five seconds gets it too, and an answer that comes late still counts. This happens once for each job.

The driver uses tools only. It offers the server nothing in return: no questions to a person, no model and no folders. A tool that wants such input fails with `invalid_request`.

Over HTTP, a tool may ask for some arguments as headers (`x-mcp-header`). The driver sends them. It leaves out a tool whose request for a header breaks the rules of the protocol, and the log says so.

## Errors

A call that fails is a `DriverError` of the core, with facts in `data`. **`sent: False` in `data` means that the tool was not called.** Without it, nobody knows: a line with `ONCE` and a value then fails with `interrupted`, and no later run calls the tool ([core docs/20](https://github.com/iRavenIO/Skein/blob/main/docs/20-language.md#a-lost-answer)).

| What happened | Kind | `data` |
|---|---|---|
| the tool ran and says that it failed (`isError`) | `invalid_request` | `text`, `data` and `content` of the answer |
| `call_read` on a tool that is not marked read-only | `invalid_request` | `sent: False` |
| the command cannot start | `invalid_request` | `sent: False` |
| no version that both speak | `invalid_request` | `sent: False` |
| the server refuses the request, for example an unknown tool | `invalid_request` | `code`, and `data` when the server gives some |
| an internal error of the server (code -32603) | `unavailable` | `code` |
| the process ended during the call | `unavailable` | empty; the message has its last words |
| the process had ended before the call; the next call starts a new one | `unavailable` | `sent: False` |
| no connection, or a proxy refused to make it | `unavailable` | `sent: False` |
| status 401 or 403 | `auth` | `status` |
| status 404 | `not_found` | `status` |
| status 429 | `rate_limit`, with the wait the server asks for | `status` |
| status 408 | `timeout` | `status` |
| status 500 and above | `unavailable` | `status` |
| any other status that is no success | `invalid_request` | `status` |
| no answer in time | `timeout` | empty: the tool may have done its work |

- A problem before the call, such as a failed handshake, always adds `sent: False`.
- Arguments that JSON cannot hold are refused before the call, in a fake too, with `sent: False`.
- After a timeout the driver tells the server to stop the tool. Whether it does is up to the server.
- Some servers report an unknown tool as a failure of the tool.

## The record of a call

Each call record holds `tool`, the name of the tool, and `protocol`, the version of the protocol.

## Tests

The tests run a server of their own on this machine, over stdio and over HTTP, in the new version and in the older ones. By hand, the driver was tried with servers built on the official Python package (2.4.1, and the last 1.x), over stdio and HTTP, and with the example server of the protocol over stdio. No service on the internet was tried. Linux was not tried, and Windows is not supported.

A step's test uses the fake: `fake(Mcp, answers={"call": {"text": "done", "data": None, "content": []}})`.
