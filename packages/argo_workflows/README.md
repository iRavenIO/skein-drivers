<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-argo-workflows

The `argo_workflows` driver for Skein calls an Argo Workflows server: workflows, templates, cron workflows, events and the archive.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver argo_workflows=fake:fakes/argoworkflows.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       0.8 s
         the status is 200

passed   1 line in 0.8 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054805-4d7b
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.argo_workflows]
use = "skein_drivers_argo_workflows:ArgoWorkflowsApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"argo_workflows": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.argo_workflows.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/argoworkflows.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-argo-workflows @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/argo_workflows"
```

## Settings

The token comes from the environment: `SKEIN_DRIVERS__ARGO_WORKFLOWS__TOKEN`. `base_url` has no default. See [docs/argo-workflows.md](../../docs/argo-workflows.md#settings).

For a test, `use = "skein_drivers_argo_workflows:ScriptedArgoWorkflows"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_argo_workflows/](src/skein_drivers_argo_workflows/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | the description, and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## A new description

Put the new file in `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name argo_workflows --url <address> --fetched <day>
```

Then change the table in `tests/test_flags.py`, and read the diff.

## Test it

```console
uv run pytest packages/argo_workflows -q
```

## Not finished

- It was not tried against a real server.
- The calls that watch, and the logs of event sources and sensors, are left out: they never end.
- The content of an artifact is held in memory, not written to a file.

## Documents

[docs/argo-workflows.md](../../docs/argo-workflows.md) explains the driver in full. [driver-argo_workflows](../../wiki/driver-argo_workflows.md) is the generated page of its capabilities and settings.
