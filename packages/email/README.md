<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add "skein-drivers-email @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/email"
```

## Settings

The server and the sender:

```yaml
# config/drivers/email.yaml
host: "smtp.example.com"
from_address: "Support <support@example.com>"
username: support   # only for a server that asks for a login
```

The password comes from the environment: `SKEIN_DRIVERS__EMAIL__PASSWORD`. All settings: [the table](../../docs/email.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_email/](src/skein_drivers_email/README.md) | the code |
| [fixtures/](fixtures/README.md) | example answers for a fake of the driver |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) only.

## Test it

```console
uv run pytest packages/email -q
```

## Not finished

- It cannot read a mailbox.
- It was not tried against a real mail service.

## Documents

[docs/email.md](../../docs/email.md) explains the driver in full. [driver-email](../../wiki/driver-email.md) is the generated page of its capabilities and settings.
