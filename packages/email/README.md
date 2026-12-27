<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-email

The `email` driver for Skein sends a message over SMTP, with TLS, HTML and attachments.

```skein
FLOW: Tell a person that the report is ready

  THEN {input.to} is told that the report is ready
    AS [mail]
```

```text
$ skein run flows/tell.skein --input to=ann@example.com --driver email=fake:fakes/email.yaml
flows/tell.skein  1 line

ok       line 3  {input.to} is told that the report is ready               1.3 s
         the message <20261223.1@example.com> is on its way to ann@example.com

passed   1 line in 1.4 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054935-cd0c
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.email]
use = "skein_drivers_email:SmtpEmail"
```

`steps/mail.py` has the step. The core never repeats `send`, because sending twice delivers twice:

```python
from skein import Result, then


@then("{to} is told that the report is ready", drivers={"email": ["send"]}, outputs={"id": str})
def tell(ctx, to):
    """Send one message."""
    sent = ctx.drivers.email.send(to, "The report is ready", "You find it in the shared folder.")
    ctx.log.info("the message %s is on its way to %s", sent["id"], to)
    return Result(0, outputs={"id": sent["id"]})
```

`fakes/email.yaml` answers in place of the service. To ask the real one, leave out `--driver` and write your mail server in `config/drivers/email.yaml`:

```yaml
answers:
  send: {id: "<20261223.1@example.com>"}
```

## Install

```console
uv add skein-drivers-email
```

## Settings

Write settings in `config/drivers/email.yaml`, or as variables such as `SKEIN_DRIVERS__EMAIL__HOST`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `host` | required | The mail server. |
| `from_address` | required | The sender: `support@example.com` or `Support <support@example.com>`. |
| `port` | by `security` | 587 for `starttls`, 465 for `tls`, 25 for `none`. |
| `username` | empty | The name for the login. Empty: no login. |
| `password` (secret) | none | `SKEIN_DRIVERS__EMAIL__PASSWORD`. |
| `security` | `starttls` | `starttls`, `tls` (from the first byte) or `none` (no login then). |
| `timeout` | 30.0 | Seconds without an answer before the driver gives up. |

```yaml
# config/drivers/email.yaml
host: "smtp.example.com"
from_address: "Support <support@example.com>"
username: support
```

## Methods

| Capability | What it does |
|---|---|
| `send(to, subject, body, cc=None, bcc=None, html=None, attachments=None, reply_to=None)` | Sends a message and returns its `id`. `to`, `cc` and `bcc` take an address or a list. `attachments` are file paths. The core never repeats it. |

## Limits

- The subject is one line.

## When it fails

| Message | What to do |
|---|---|
| `which is not one address` | Give several addresses as a list, not as one text. |
| `a login needs a password` | Set the password variable, or leave `username` empty. |
| `with security none the password would be sent in the clear` | Use `starttls` or `tls`, or leave `username` empty. |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_email/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/email/src/skein_drivers_email/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/email/fixtures/README.md) | example answers for a fake of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/email/tests/README.md) | the tests |

It needs the core (`skein`) only.

## Test it

```console
uv run pytest packages/email -q
```

## Not finished

- It cannot read a mailbox.
- It was not tested against a public mail service.

## Documents

[docs/email.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/email.md) explains the driver in full. [driver-email](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-email.md) is the generated page of its capabilities and settings.
