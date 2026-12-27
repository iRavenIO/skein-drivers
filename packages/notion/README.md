<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-notion

The `notion` driver for Skein calls the operations in the OpenAPI description of Notion, without the three of OAuth: pages, blocks, data sources, comments and the rest.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver notion=fake:fakes/notion.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.0 s
         the status is 200

passed   1 line in 1.0 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055236-f8ab
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.notion]
use = "skein_drivers_notion:NotionApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"notion": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.notion.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/notion.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-notion @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/notion"
```

## Settings

The token of an integration comes from the environment: `SKEIN_DRIVERS__NOTION__TOKEN`. A page must be shared with the integration, or Notion answers that it is not there. See [docs/notion.md](../../docs/notion.md#settings).

For a test, `use = "skein_drivers_notion:ScriptedNotion"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_notion/](src/skein_drivers_notion/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | the facts of Notion's description of the API, and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi` and `httpx2`.

## A new description

Cut the new file with `scripts/facts.py` of this repository into `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name notion --url <address> --fetched <day>
```

Read the diff of `generated.py`, and the default of `api_version` in `driver.py`. Then change the counts in `tests/test_flags.py`.

## Test it

```console
uv run pytest packages/notion -q
```

## Not finished

- It was not tried with a real token.
- A list that is read with `POST`, such as a search, gives one page for each call.

## Documents

[docs/notion.md](../../docs/notion.md) explains the driver in full. [driver-notion](../../wiki/driver-notion.md) is the generated page of its capabilities and settings.
