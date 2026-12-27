<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-example

The `example` driver for Skein is the template for a new driver package.

```skein
FLOW: Say it again

  THEN {input.text} is said again
    AS [echo]
```

```text
$ skein run flows/echo.skein --input text="Good morning"
flows/echo.skein  1 line

ok       line 3  {input.text} is said again                                0.7 s
         [example] echo
         Good morning

passed   1 line in 0.7 s
         metrics: driver_calls 1, example_calls 1
         see it with: skein show 20261225-055428-48b6
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.example]
use = "skein_drivers_example:LocalExample"
```

`steps/echo.py` has the step:

```python
from skein import Result, then


@then("{text} is said again", drivers={"example": ["echo"]}, outputs={"answer": str})
def say_again(ctx, text):
    """Ask the driver for the same text."""
    answer = ctx.drivers.example.echo(text)
    ctx.log.info("%s", answer)
    return Result(0, outputs={"answer": answer})
```

## Install

Do not install this package. Copy it with `uv run python scripts/new.py driver <name>`.

## Settings

`prefix` is a text that stands in front of every answer. There is no secret.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_example/](https://github.com/iRavenIO/skein-drivers/blob/main/templates/driver/src/skein_drivers_example/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/templates/driver/fixtures/README.md) | example answers for a fake of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/templates/driver/tests/README.md) | the tests |

It needs `skein-core` only.

## Test it

```console
uv run pytest templates/driver -q
```

## Not finished

- Write here what the driver does not do, and what was not tried.

## Documents

Step 9 of [CONTRIBUTING.md](https://github.com/iRavenIO/skein-drivers/blob/main/CONTRIBUTING.md) writes the page of its capabilities and settings, [driver-example](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-example.md).
