<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add "skein-drivers-teams @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/teams"
```

## Settings

The address of the webhook is a secret and comes from the environment: `SKEIN_DRIVERS__TEAMS__WEBHOOK_URL`. To read channels, set `tenant`, `client_id` and `SKEIN_DRIVERS__TEAMS__CLIENT_SECRET`. The other settings have a default: [the table](../../docs/teams.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_teams/](src/skein_drivers_teams/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/teams -q
```

## Not finished

- It was not tried with a real tenant or webhook.
- It does not send files and does not read chats of persons as a capability; `api_get` reads those.

## Documents

[docs/teams.md](../../docs/teams.md) explains the driver in full. [driver-teams](../../wiki/driver-teams.md) is the generated page of its capabilities and settings.
