# `packages/email/tests`

The tests of [`skein-drivers-email`](../README.md).

## Contents

| File | What it is |
|---|---|
| [test_email.py](test_email.py) | The contract suite on the fake, the flag, messages, addresses, ids, TLS, refusals and dropped connections |
| [mail_server.py](mail_server.py) | An SMTP server on this machine, and a certificate made for the test. `pythonpath` in the root `pyproject.toml` makes it importable |

## Rules here

- No network: the server listens on 127.0.0.1.
- No real address and no real password. Use the domain `example.com`.

## Test

```console
uv run pytest packages/email -q
```
