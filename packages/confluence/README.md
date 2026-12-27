<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-confluence

The `confluence` driver for Skein calls every operation of the REST API v2 of Confluence Cloud, and by the raw calls version 1 too.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver confluence=fake:fakes/confluence.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.4 s
         the status is 200

passed   1 line in 1.5 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054851-9d77
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.confluence]
use = "skein_drivers_confluence:ConfluenceApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"confluence": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.confluence.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/confluence.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-confluence @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/confluence"
```

## Settings

`base_url` is your site, and `email` the account that the API token belongs to. The token comes from the environment: `SKEIN_DRIVERS__CONFLUENCE__TOKEN`. See [docs/confluence.md](../../docs/confluence.md#settings).

For a test, `use = "skein_drivers_confluence:ScriptedConfluence"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_confluence/](src/skein_drivers_confluence/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | the facts of Atlassian's description of version 2 of the API, and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi` and `httpx2`.

## A new description

Cut the new file with `scripts/facts.py` of this repository into `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name confluence --url <address> --fetched <day>
```

Read the diff of `generated.py`. Then change the counts and the exceptions in `tests/test_flags.py`.

## Test it

```console
uv run pytest packages/confluence -q
```

## Not finished

- It was not tried with a real token.
- Version 1 has no capability of its own: the search with CQL goes through `api_get`.
- Uploading a file, which only version 1 does, is not there: a raw call sends JSON.
- Confluence Data Center has another API and is not covered.

## Documents

[docs/confluence.md](../../docs/confluence.md) explains the driver in full. [driver-confluence](../../wiki/driver-confluence.md) is the generated page of its capabilities and settings.
