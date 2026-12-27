<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-azure-devops

The `azure_devops` driver for Skein calls Azure DevOps: Git repositories and pull requests, work items, and pipelines and their runs.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver azure_devops=fake:fakes/azuredevops.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.1 s
         the status is 200

passed   1 line in 1.1 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054825-fdcc
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.azure_devops]
use = "skein_drivers_azure_devops:AzureDevopsApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"azure_devops": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.azure_devops.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/azuredevops.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-azure-devops @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/azure_devops"
```

## Settings

The personal access token comes from the environment: `SKEIN_DRIVERS__AZURE_DEVOPS__TOKEN`. See [docs/azure-devops.md](../../docs/azure-devops.md#settings).

For a test, `use = "skein_drivers_azure_devops:ScriptedAzureDevops"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_azure_devops/](src/skein_drivers_azure_devops/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | the description, and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## A new description

Put the new file in `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/git.json vendor/workItemTracking.json vendor/pipelines.json --package . --name azure_devops
```

With a new file, give `--url` once for each file, and `--fetched`.

Then change the table in `tests/test_flags.py`, and read the diff.

## Test it

```console
uv run pytest packages/azure_devops -q
```

## Not finished

- It was not tried with a real token.
- The other areas, such as build and release, are not there; `api_get` and the other raw calls reach them.
- A change of a work item is a JSON Patch: give the body as a list of changes.
- A download is held in memory, not written to a file.

## Documents

[docs/azure-devops.md](../../docs/azure-devops.md) explains the driver in full. [driver-azure_devops](../../wiki/driver-azure_devops.md) is the generated page of its capabilities and settings.
