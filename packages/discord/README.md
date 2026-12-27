<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-discord

The `discord` driver for Skein posts and reads messages on Discord as a bot, and calls every operation of the API.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver discord=fake:fakes/discord.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.7 s
         the status is 200

passed   1 line in 1.7 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054918-22f4
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.discord]
use = "skein_drivers_discord:DiscordApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"discord": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.discord.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/discord.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-discord @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/discord"
```

## Settings

The token of a bot comes from the environment: `SKEIN_DRIVERS__DISCORD__TOKEN`. Only a call of a webhook works without it.

For a test, `use = "skein_drivers_discord:ScriptedDiscord"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_discord/](src/skein_drivers_discord/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | Discord's description of its API (MIT), and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`.

## A new description

Put the new file in `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name discord --url <address> --fetched <day>
```

Then change the table in `tests/test_flags.py`, and read the diff.

## Test it

```console
uv run pytest packages/discord -q
```

## Not finished

- It was not tried with a token.
- Sending files was not tried.

## Documents

[docs/discord.md](../../docs/discord.md) explains the driver in full. [driver-discord](../../wiki/driver-discord.md) is the generated page of its capabilities and settings.
