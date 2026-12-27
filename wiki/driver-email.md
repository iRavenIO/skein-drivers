# Driver `email`

Send email.

Package `skein-drivers-email` · interface 1

## How to use

```toml
# skein.toml
[drivers.email]
use = "skein_drivers_email:SmtpEmail"
```

```yaml
# config/drivers/email.yaml
host: smtp.example.com
username: support
from_address: Support <support@example.com>
```

The password comes from the environment: `SKEIN_DRIVERS__EMAIL__PASSWORD`. Addresses, security and errors: [docs/email.md](../docs/email.md).

## Capabilities

### `send(to: str | list[str], subject: str, body: str, cc: str | list[str] | None = None, bcc: str | list[str] | None = None, html: str | None = None, attachments: list[str] | None = None, reply_to: str | None = None) -> dict[str, str]`

Send a message and give its `id`. `attachments` are paths of files. Sending it twice
delivers it twice.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `SmtpEmail`

Sends over SMTP.

```toml
[drivers.email]
use = "skein_drivers_email.smtp:SmtpEmail"
```

Install: `uv add "skein-drivers-email @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/email"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `host` | str | required | no | The mail server, for example smtp.example.com. | `host` | `SKEIN_DRIVERS__EMAIL__HOST` |
| `port` | int \| None | null | no | Its port. Without it: 587 for starttls, 465 for tls, 25 for none. | `port` | `SKEIN_DRIVERS__EMAIL__PORT` |
| `username` | str | "" | no | The name for the login. Empty: no login. | `username` | `SKEIN_DRIVERS__EMAIL__USERNAME` |
| `password` | str \| None | null | yes | The password for the login. Without a login: not needed. | none: environment only | `SKEIN_DRIVERS__EMAIL__PASSWORD` |
| `from_address` | str | required | no | The sender: support@example.com, or Support <support@example.com>. | `from_address` | `SKEIN_DRIVERS__EMAIL__FROM_ADDRESS` |
| `security` | str | "starttls" | no | starttls, tls (from the first byte) or none (no login then). | `security` | `SKEIN_DRIVERS__EMAIL__SECURITY` |
| `timeout` | float | 30.0 | no | Seconds without an answer before the driver gives up. | `timeout` | `SKEIN_DRIVERS__EMAIL__TIMEOUT` |

## Example fake script

```yaml
# A fake script for the Email contract: scripted answers, no message is sent.
samples:
  send:
    to: ann@example.com
    reply_to: help@example.com
    cc: [ben@example.com]
    bcc: []
answers:
  send: {id: "<20261223.1@example.com>"}
```
