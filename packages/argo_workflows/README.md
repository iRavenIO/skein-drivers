<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add skein-drivers-argo-workflows
```

or `pip install skein-drivers-argo-workflows`.

## Settings

The token comes from the environment: `SKEIN_DRIVERS__ARGO_WORKFLOWS__TOKEN`. `base_url` has no default.

For a test, `use = "skein_drivers_argo_workflows:ScriptedArgoWorkflows"` answers without the service.

A setting goes in `config/drivers/argo_workflows.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the Argo server, such as https://argo:2746 | none, needed |
| `token` | Secret. The token. With `auth: basic`: `name:password` | none |
| `auth` | `bearer`, `basic`, `header:<name>` or `none` | `bearer` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-openapi/<version>` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |

## What each call does

There is one capability for each operation of the description: 67 of them, 28 of which are `GET`. A capability is named after its operation and takes its parameters. [The generated page](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-argo_workflows.md) lists them all.

These have a recorded answer in the fake:

| Capability | What it does |
|---|---|
| `workflow_service_get_workflow` | Workflow service get workflow. |
| `workflow_service_list_workflows` | Workflow service list workflows. |
| `workflow_service_submit_workflow` | Workflow service submit workflow. |

The raw calls reach any path below `base_url`:

| Call | What it does |
|---|---|
| `api_get(path, params=)` | Send one `GET` request to any path. |
| `api_head(path, params=)` | Send one `HEAD` request to any path. |
| `api_put(path, params=, body=)` | Send one `PUT` request to any path. |
| `api_delete(path, params=, body=)` | Send one `DELETE` request to any path. |
| `api_post(path, params=, body=)` | Send one `POST` request to any path. |
| `api_patch(path, params=, body=)` | Send one `PATCH` request to any path. |
| `api_download(path, to, query=, sha256=)` | Save what `api_get` would read into the file `to`, and give its `path`, `size` and `sha256`. A relative `to` stays in the project's folder. |

## When it fails

| What you see | What to do |
|---|---|
| `auth`, and a web page came back | A proxy in front of the server shows its sign-in |
| `api_get` refuses a path | Paths below `/api/v1/stream/` and `/api/v1/workflow-events/` never end |
| The step stops before any request and asks for a token | No token is set. Set the environment variable, or `auth: none` where the service needs none |
| `auth` (401 or 403) | The token is wrong or has no right to do this |
| `not_found` (404) | The thing is not there, or the token may not see it |
| `rate_limit` (429) | Wait. The error carries the wait that the service asks for |
| `unavailable` (5xx, or no connection) | Check `base_url` and the service. For a certificate of your own authority, set `ca_file` |
| `timeout` | Raise `timeout` |
| An answer is refused as too large | Raise `max_answer_mb`, or save the file with `api_download` |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_argo_workflows/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/argo_workflows/src/skein_drivers_argo_workflows/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/argo_workflows/fixtures/README.md) | the answers of the fake |
| `vendor/` | the description, and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/argo_workflows/tests/README.md) | the tests |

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

- It was not tried with a real service.
- The calls that watch, and the logs of event sources and sensors, are left out: they never end.
- The content of an artifact is held in memory, not written to a file.

## Documents

[docs/argo-workflows.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/argo-workflows.md) explains the driver in full. [driver-argo_workflows](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-argo_workflows.md) is the generated page of its capabilities and settings.
