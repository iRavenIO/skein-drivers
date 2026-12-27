<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add skein-drivers-azure-devops
```

or `pip install skein-drivers-azure-devops`.

## Settings

The personal access token comes from the environment: `SKEIN_DRIVERS__AZURE_DEVOPS__TOKEN`.

For a test, `use = "skein_drivers_azure_devops:ScriptedAzureDevops"` answers without the service.

A setting goes in `config/drivers/azure_devops.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of Azure DevOps | `https://dev.azure.com` |
| `token` | Secret. The token. With `auth: basic`: `name:password` | none |
| `auth` | basic: a personal access token. bearer: a token of Microsoft Entra | `basic` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-openapi/<version>` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |
| `api_version` | The version of the API, sent as api-version | `7.1` |

## What each call does

There is one capability for each operation of the description: 207 of them, 117 of which are `GET`. A capability is named after its operation and takes its parameters. [The generated page](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-azure_devops.md) lists them all.

These have a recorded answer in the fake:

| Capability | What it does |
|---|---|
| `pull_requests_get_pull_requests` | Retrieve all pull requests matching a specified criteria. |
| `runs_get` | Gets a run for a particular pipeline. |
| `work_items_create` | Creates a single work item. |
| `work_items_get_work_item` | Returns a single work item. |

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
| `auth` with status 203 or a redirect | The token is not valid |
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
| [src/skein_drivers_azure_devops/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/azure_devops/src/skein_drivers_azure_devops/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/azure_devops/fixtures/README.md) | the answers of the fake |
| `vendor/` | the description, and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/azure_devops/tests/README.md) | the tests |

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

- It was not tried with a real service.
- The other areas, such as build and release, have no capability. `api_get` and the other raw calls reach them.
- A change of a work item is a JSON Patch: give the body as a list of changes.
- A download is held in memory, not written to a file.
- The driver does not sign in to Microsoft Entra itself.

## Documents

[docs/azure-devops.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/azure-devops.md) explains the driver in full. [driver-azure_devops](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-azure_devops.md) is the generated page of its capabilities and settings.
