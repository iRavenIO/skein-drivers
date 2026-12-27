# `skein_drivers_http`

The importable code of [`skein-drivers-http`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Http`: `get`, `head`, `put`, `delete`, `post`, `patch` |
| [driver.py](driver.py) | `HttpApi`, its settings, and the check of the host and of a step's headers |
| `py.typed` | Says that the package ships type hints |

## Rules here

- A request goes to the host of `base_url` or to one of `allowed_hosts`. Every address is checked before a request goes there, the target of a redirect too.
- The token goes to the host of `base_url` only.
- A step gives headers for one request, but never the one with the token.
- The flag of a capability follows from its HTTP method.

## Test

```console
uv run pytest packages/http -q
```

See [docs/http.md](../../../../docs/http.md).
