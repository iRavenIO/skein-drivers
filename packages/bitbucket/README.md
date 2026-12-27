<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-bitbucket

The `bitbucket` driver for Skein calls every operation of the REST API 2.0 of Bitbucket Cloud: repositories, pull requests, pipelines and the rest.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver bitbucket=fake:fakes/bitbucket.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.8 s
         the status is 200

passed   1 line in 1.9 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054837-efbb
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.bitbucket]
use = "skein_drivers_bitbucket:BitbucketApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"bitbucket": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.bitbucket.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/bitbucket.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-bitbucket @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/bitbucket"
```

## Settings

The token comes from the environment: `SKEIN_DRIVERS__BITBUCKET__TOKEN`. By default it is an access token of a repository, a project or a workspace (`auth: bearer`). For the API token of a person, set `auth: basic` and `email`. See [docs/bitbucket.md](../../docs/bitbucket.md#settings).

For a test, `use = "skein_drivers_bitbucket:ScriptedBitbucket"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_bitbucket/](src/skein_drivers_bitbucket/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | the facts of Atlassian's description of the API, and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi` and `httpx2`.

## A new description

Cut the new file with `scripts/facts.py` of this repository into `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name bitbucket --url <address> --fetched <day>
```

Read the diff of `generated.py`. Then change the counts and the exceptions in `tests/test_flags.py`.

## Test it

```console
uv run pytest packages/bitbucket -q
```

## Not finished

- It was not tried against Bitbucket, with a token or without.
- Bitbucket Data Center has another API and is not covered.

## Documents

[docs/bitbucket.md](../../docs/bitbucket.md) explains the driver in full. [driver-bitbucket](../../wiki/driver-bitbucket.md) is the generated page of its capabilities and settings.
