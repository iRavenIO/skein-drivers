<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-snyk

The `snyk` driver for Skein calls every operation of the Snyk REST API: organisations, projects, issues, SBOM and the rest.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver snyk=fake:fakes/snyk.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       0.8 s
         the status is 200

passed   1 line in 0.8 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055345-9b1a
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.snyk]
use = "skein_drivers_snyk:SnykApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"snyk": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.snyk.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/snyk.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-snyk @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/snyk"
```

## Settings

The key comes from the environment: `SKEIN_DRIVERS__SNYK__TOKEN`. See [docs/snyk.md](../../docs/snyk.md#settings).

For a test, `use = "skein_drivers_snyk:ScriptedSnyk"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_snyk/](src/skein_drivers_snyk/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | the facts of Snyk's description, and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## A new description

Cut the new file with `scripts/facts.py` of this repository into `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name snyk --url <address> --fetched <day>
```

Then change the table in `tests/test_flags.py`, and read the diff.

## Test it

```console
uv run pytest packages/snyk -q
```

## Not finished

- It was not tried with a real key.
- Twelve lists of filter values and fields have no address of a next page: one request, at most 100 entries, with a warning when the answer is full.
- The description of Snyk names no licence.

## Documents

[docs/snyk.md](../../docs/snyk.md) explains the driver in full. [driver-snyk](../../wiki/driver-snyk.md) is the generated page of its capabilities and settings.
