<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-mattermost

The `mattermost` driver for Skein posts and reads messages on a Mattermost server.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver mattermost=fake:fakes/mattermost.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.0 s
         the status is 200

passed   1 line in 1.0 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055137-abbb
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.mattermost]
use = "skein_drivers_mattermost:MattermostApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which the driver has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"mattermost": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.mattermost.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/mattermost.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-mattermost @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/mattermost"
```

## Settings

`base_url` is your server, without `/api/v4`. It has no default. The token of a bot, or a personal access token, comes from the environment: `SKEIN_DRIVERS__MATTERMOST__TOKEN`.

For a test, `use = "skein_drivers_mattermost:ScriptedMattermost"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_mattermost/](src/skein_drivers_mattermost/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`.

## Test it

```console
uv run pytest packages/mattermost -q
```

## Not finished

- It was not tried against a server.
- `ONCE` sends no key: the API reference names none.

## Documents

[docs/mattermost.md](../../docs/mattermost.md) explains the driver in full. [driver-mattermost](../../wiki/driver-mattermost.md) is the generated page of its capabilities and settings.
