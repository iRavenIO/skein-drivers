<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-slack

The `slack` driver for Skein sends messages and files to Slack, and reads channels and threads.

```skein
FLOW: Tell a channel that the report is ready

  THEN the message The report is ready. is posted to {input.channel}
    AS [message]
```

```text
$ skein run flows/report.skein --input channel=C123ABC456 --driver slack=skein_drivers_slack:ScriptedSlack
flows/report.skein  1 line

ok       line 3  the message The report is ready. is posted                0.8 s
                 to {input.channel}
         the message 1503435956.000247 is in C123ABC456

passed   1 line in 0.8 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055338-abbb
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.slack]
use = "skein_drivers_slack:SlackApi"
```

`steps/messages.py` has the step. The core never repeats this call, because posting twice shows the message twice:

```python
from skein import Result, then


@then(
    "the message {text} is posted to {channel}",
    drivers={"slack": ["chat_post_message"]},
    outputs={"ts": "required"},
)
def post(ctx, text, channel):
    """Post one message. Its time, `ts`, is also its id."""
    sent = ctx.drivers.slack.chat_post_message(channel, text)
    ctx.log.info("the message %s is in %s", sent["ts"], sent["channel"])
    return Result(0, outputs={"ts": sent["ts"]})
```

The command names `ScriptedSlack`, a fake that comes with the package. It has recorded answers and sends nothing. To post for real, leave out `--driver` and set the token of your app ([Settings](#settings)). The driver also changes a message and finds a user by email. A raw call reaches every other method.

## Install

```console
uv add "skein-drivers-slack @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/slack"
```

## Settings

The token comes from the environment: `SKEIN_DRIVERS__SLACK__TOKEN`. The other settings have a default: [the table](../../docs/slack.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_slack/](src/skein_drivers_slack/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/slack -q
```

## Not finished

- It was not tried with a real token, so no message and no file was sent to a real workspace.
- It receives nothing from Slack: no events, no slash commands.

## Documents

[docs/slack.md](../../docs/slack.md) explains the driver in full. [driver-slack](../../wiki/driver-slack.md) is the generated page of its capabilities and settings.
