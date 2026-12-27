<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-teams

The `teams` driver for Skein posts to channels of Microsoft Teams and reads them.

```skein
FLOW: Tell the channel

  THEN {input.text} is posted to the channel
```

```text
$ skein run flows/tell.skein --input text=Ready --driver teams=skein_drivers_teams:ScriptedTeams
flows/tell.skein  1 line

ok       line 3  {input.text} is posted to the channel                     0.5 s
         Teams took it: True

passed   1 line in 0.5 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055402-8cec
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.teams]
use = "skein_drivers_teams:TeamsApi"
```

`steps/channel.py` has the step:

```python
from skein import then


@then("{text} is posted to the channel", drivers={"teams": ["post_webhook"]})
def post(ctx, text):
    """Post one message. A second call posts a second one."""
    sent = ctx.drivers.teams.post_webhook(text)
    ctx.log.info("Teams took it: %s", sent["accepted"])
```

The command names `ScriptedTeams`, a fake that comes with the package. It has recorded answers and sends nothing. To post for real, leave out `--driver` and set the address of the webhook.

## Install

```console
uv add skein-drivers-teams
```

or `pip install skein-drivers-teams`.

## Settings

The address of the webhook is a secret and comes from the environment: `SKEIN_DRIVERS__TEAMS__WEBHOOK_URL`. To read channels, set `tenant`, `client_id` and `SKEIN_DRIVERS__TEAMS__CLIENT_SECRET`.

A setting goes in `config/drivers/teams.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of Microsoft Graph | `https://graph.microsoft.com/v1.0` |
| `token` | Secret. An access token of a person, to post and read | none |
| `auth` | `bearer`, `basic`, `header:<name>` or `none` | `bearer` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-teams/<version>` |
| `webhook_url` | Secret. The whole address of a webhook of the Workflows app | none |
| `tenant` | The tenant of the app, with client_secret | none |
| `client_id` | The id of the app, with client_secret | none |
| `client_secret` | Secret. The secret of the app | none |
| `max_pages` | Pages of one list at most | `100` |

## What each call does

| Call | What it does |
|---|---|
| `post_webhook(card)` | Post to the channel of the webhook: a plain text, or an Adaptive Card. `accepted` means that Teams took the request, not that the message is there. |
| `post_message(team, channel, text)` | Post a plain text to a channel, with the token of a person. |
| `reply(team, channel, message, text)` | Answer a message in its thread, with the token of a person. |
| `messages(team, channel, limit=)` | The messages that start a thread, `limit` at most: `messages` and `truncated`. It gives no replies. The order is that of the last change of the thread, a reply included, not of the day of the message. |
| `channels(team)` | The channels of a team: `channels` and `truncated`. |

The raw calls `api_download`, `api_get`, `api_post` reach any other path below `base_url`.

## When it fails

| What you see | What to do |
|---|---|
| `post_webhook needs webhook_url` | Set `SKEIN_DRIVERS__TEAMS__WEBHOOK_URL` |
| `Graph needs token, or tenant, client_id and client_secret` | A call that reads or posts as a person needs one of the two |
| `auth` (401 or 403) | The token is wrong or has no right to do this |
| `not_found` (404) | The thing is not there, or the token may not see it |
| `rate_limit` (429) | Wait. The error carries the wait that the service asks for |
| `unavailable` (5xx, or no connection) | Check `base_url` and the service. For a certificate of your own authority, set `ca_file` |
| `timeout` | Raise `timeout` |
| An answer is refused as too large | Raise `max_answer_mb`, or save the file with `api_download` |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_teams/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/teams/src/skein_drivers_teams/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/teams/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/teams/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/teams -q
```

## Not finished

- It was not tried with a real service.
- It does not send files and has no capability that reads the chats of persons. `api_get` reads those.

## Documents

[docs/teams.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/teams.md) explains the driver in full. [driver-teams](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-teams.md) is the generated page of its capabilities and settings.
