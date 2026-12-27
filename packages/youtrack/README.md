<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-youtrack

The `youtrack` driver for Skein reads and opens issues of JetBrains YouTrack, comments on them, and reads articles.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver youtrack=fake:fakes/youtrack.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.0 s
         the status is 200

passed   1 line in 1.0 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055420-a4fe
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.youtrack]
use = "skein_drivers_youtrack:YouTrackApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"youtrack": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.youtrack.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/youtrack.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-youtrack @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/youtrack"
```

## Settings

```yaml
# config/drivers/youtrack.yaml
base_url: "https://example.youtrack.cloud"
```

`base_url` is the address of your installation, without `/api`. It has no default. The permanent token comes from the environment: `SKEIN_DRIVERS__YOUTRACK__TOKEN`. YouTrack gives only `id` and `$type` of a thing unless `fields` names more. See [docs/youtrack.md](../../docs/youtrack.md).

For a test, `use = "skein_drivers_youtrack:ScriptedYouTrack"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_youtrack/](src/skein_drivers_youtrack/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`. There is no `vendor/`: the contract is written by hand ([why](../../docs/youtrack.md#why-written-by-hand)).

## Test it

```console
uv run pytest packages/youtrack -q
```

## Not finished

- It was not tried against YouTrack, with a token or without.
- Only seven operations have a capability. The raw calls reach the rest.

## Documents

[docs/youtrack.md](../../docs/youtrack.md) explains the driver in full. [driver-youtrack](../../wiki/driver-youtrack.md) is the generated page of its capabilities and settings.
