# `packages/mcp/tests`

The tests of [`skein-drivers-mcp`](../README.md).

## Contents

| File | What it is |
|---|---|
| [test_mcp.py](test_mcp.py) | The contract suite on the fake, the flags, tools and results on every kind of server, the life of the process, the versions, HTTP, errors, secrets and settings |
| [test_headers.py](test_headers.py) | Arguments as headers, with the values of the specification |
| [tool_server.py](tool_server.py) | An MCP server for the tests: a script over stdio, a thread over HTTP. `pythonpath` in the root `pyproject.toml` makes it importable |

## Rules here

- No network: the server listens on 127.0.0.1.
- The server shares no code with the driver, so a mistake in one shows.
- No real secret.

## Test

```console
uv run pytest packages/mcp -q
```
