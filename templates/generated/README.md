<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-bookshop

The `bookshop` driver for Skein calls every operation in the OpenAPI description of the service.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver bookshop=fake:fakes/bookshop.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.1 s
         the status is 200

passed   1 line in 1.1 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055436-7965
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.bookshop]
use = "skein_drivers_bookshop:BookshopApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"bookshop": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.bookshop.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/bookshop.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

Do not install this package. Make your own with `uv run python scripts/new.py driver <name> --generated <description>`.

## Settings

The token comes from the environment: `SKEIN_DRIVERS__BOOKSHOP__TOKEN`. The address is the setting `base_url`; without it the one of the description is used.

For a test, `use = "skein_drivers_bookshop:ScriptedBookshop"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_bookshop/](https://github.com/iRavenIO/skein-drivers/blob/main/templates/generated/src/skein_drivers_bookshop/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/templates/generated/fixtures/README.md) | the answers of the fake |
| `vendor/` | the description, and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/templates/generated/tests/README.md) | the tests |

It needs `skein-core` and `skein-drivers-openapi`.

## A new description

Put the new file in `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name bookshop --url <address> --fetched <day>
```

Then change the table in `tests/test_flags.py`, and read the diff.

## Test it

```console
uv run pytest templates/generated -q
```

## Not finished

- Write here what the driver does not do, and what was not tried.

## Documents

[docs/openapi.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/openapi.md) explains what all generated drivers share. Step 9 of [CONTRIBUTING.md](https://github.com/iRavenIO/skein-drivers/blob/main/CONTRIBUTING.md) writes the page of its capabilities and settings, [driver-bookshop](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-bookshop.md).
