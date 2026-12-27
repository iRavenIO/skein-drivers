# `skein_drivers_email`

The importable code of [`skein-drivers-email`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Email`: `send`, and the check before a call |
| [addresses.py](addresses.py) | Reads one address from one text |
| [smtp.py](smtp.py) | `SmtpEmail`: its settings, the message, the conversation with the server and its errors |
| `py.typed` | Says that the package ships type hints |

## Rules here

- One text is one address. An address or a subject from outside can add neither a recipient nor a header.
- A message goes to every recipient or to none.
- `sent: False` is in an error only when the message has not gone out. When in doubt, leave it away.
- No password without TLS.

## Test

```console
uv run pytest packages/email -q
```

See [docs/email.md](../../../../docs/email.md).
