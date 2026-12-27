<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add skein-drivers-slack
```

## Settings

Write settings in `config/drivers/slack.yaml`, or as variables such as `SKEIN_DRIVERS__SLACK__TIMEOUT`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `base_url` | `https://slack.com/api` | The address of the Web API. |
| `token` (secret) | required | The token. With `basic`: `name:password`. |
| `auth` | `bearer` | `bearer`, `basic`, `header:<name>` or `none` |
| `ca_file` | none | A file with certificates that are trusted beside the public ones. |
| `client_certificate` | none | A file with the client certificate. |
| `client_key` (secret) | none | The key of `client_certificate`, as text. Empty: the key is in that file. |
| `timeout` | 30.0 | Seconds without an answer before a request gives up. |
| `max_answer_mb` | 64 | A larger answer is refused. |
| `user_agent` | `skein-drivers-slack/0.1.1` | The `User-Agent` header. |
| `page_size` | 200 | Entries of one page of a list. 0: as the service likes. |
| `max_pages` | 100 | Pages of one list at most. More are left out. |

The token variable is `SKEIN_DRIVERS__SLACK__TOKEN`: the token of your app, `xoxb-...` for a bot. `page_size` is at most 999.

## Methods

| Capability | What it does |
|---|---|
| `chat_post_message` | Posts a message. |
| `chat_update` | Changes a message. |
| `files_upload` | Uploads a file. |
| `conversations_history` | The messages of a channel. Repeatable. |
| `conversations_replies` | The messages of a thread. Repeatable. |
| `conversations_list` | The channels. Repeatable. |
| `users_lookup_by_email` | The user with an address. Repeatable. |
| `api_get` | Any method that only reads. Repeatable. |
| `api_post` | Any method. |
| `api_download` | Saves what `api_get` would read into a file. |

The arguments and the scope that each method needs are in [docs/slack.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/slack.md#the-capabilities).

## Limits

- It receives nothing from Slack: no events and no slash commands.
- The `httpx2` and `httpcore2` loggers show the upload of a file without its address, and no setting turns the address on. The address alone is enough to send a file.

## When it fails

| Message | What to do |
|---|---|
| `not_in_channel` | Invite the app to the channel. |
| `missing_scope` | Add the scope to the app and install it again. |
| `invalid_auth`, `not_authed` | Check the token. |
| `ratelimited` | Wait. The error holds the time that Slack asks for. |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_slack/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/slack/src/skein_drivers_slack/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/slack/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/slack/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/slack -q
```

## Not finished

- It was not tested against a real workspace.

## Documents

[docs/slack.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/slack.md) explains the driver in full. [driver-slack](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-slack.md) is the generated page of its capabilities and settings.
