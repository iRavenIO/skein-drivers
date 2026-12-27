<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-sentry

The `sentry` driver for Skein calls every operation of the public Sentry API: issues, events, releases and more.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver sentry=fake:fakes/sentry.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       0.8 s
         the status is 200

passed   1 line in 0.8 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055324-df76
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.sentry]
use = "skein_drivers_sentry:SentryApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"sentry": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.sentry.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/sentry.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-sentry @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/sentry"
```

## Settings

A token comes from the environment: `SKEIN_DRIVERS__SENTRY__TOKEN`. `base_url` is the region `us` unless you set another, such as `https://de.sentry.io/api/0` or the `/api/0` of your own server.

For a test, `use = "skein_drivers_sentry:ScriptedSentry"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_sentry/](src/skein_drivers_sentry/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | the facts of Sentry's description of its API, and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`.

## A new description

Cut the new file with `scripts/facts.py` of this repository into `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name sentry --url <address> --fetched <day>
```

Then change the table in `tests/test_flags.py`, and read the diff.

## Test it

```console
uv run pytest packages/sentry -q
```

## Not finished

- It was not tried with a token.
- Sending errors to Sentry is the work of its SDK, not of this driver.

## Documents

[docs/sentry.md](../../docs/sentry.md) explains the driver in full. [driver-sentry](../../wiki/driver-sentry.md) is the generated page of its capabilities and settings.
