# `skein_drivers_mcp`

The importable code of [`skein-drivers-mcp`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Mcp`: `tools`, `call_read` and `call`, and the check before a call |
| [driver.py](driver.py) | `McpClient`: the settings, the result as data, the secrets |
| [client.py](client.py) | The protocol: which version a server speaks, the list of tools, a call |
| [transport.py](transport.py) | What the protocol needs of a connection |
| [stdio.py](stdio.py) | A connection to a process |
| [http.py](http.py) | A connection over streamable HTTP |
| [headers.py](headers.py) | The secret headers, and the arguments that a tool wants as headers |
| [errors.py](errors.py) | The kind of each failure |
| [masking.py](masking.py) | Takes secrets out of an answer |
| `py.typed` | Says that the package ships type hints |

## Rules here

- `call_read` calls a tool only when the server marks it with exactly `readOnlyHint: true`.
- A tool call is sent a second time only when the server refused the first one before it did anything: a session it no longer knows, or headers that do not fit.
- `sent: False` is in an error only when the tool was not called. When in doubt, leave it away.
- Mask a text first, then cut it.
- `finalize` in `driver.py` stops the process when the driver goes away. Nothing in a transport may therefore point back to the driver.

## Test

```console
uv run pytest packages/mcp -q
```

See [docs/mcp.md](../../../../docs/mcp.md).
