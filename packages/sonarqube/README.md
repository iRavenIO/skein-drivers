<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-sonarqube

The `sonarqube` driver for Skein reads the quality gate, issues and measures of SonarQube Server and SonarQube Cloud.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver sonarqube=fake:fakes/sonarqube.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       0.6 s
         the status is 200

passed   1 line in 0.6 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055351-dc45
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.sonarqube]
use = "skein_drivers_sonarqube:SonarQubeApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which the driver has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"sonarqube": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.sonarqube.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/sonarqube.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add skein-drivers-sonarqube
```

or `pip install skein-drivers-sonarqube`.

## Settings

`base_url` is your server, or `https://sonarcloud.io` for the Cloud. It has no default. A token comes from the environment: `SKEIN_DRIVERS__SONARQUBE__TOKEN`.

For a test, `use = "skein_drivers_sonarqube:ScriptedSonarQube"` answers without the service.

A setting goes in `config/drivers/sonarqube.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the server; https://sonarcloud.io for SonarQube Cloud | none, needed |
| `token` | Secret. The token. With `auth: basic`: `name:password` | none |
| `auth` | `bearer`, `basic`, `header:<name>` or `none` | `bearer` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-sonarqube/<version>` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |

## What each call does

| Call | What it does |
|---|---|

The raw calls `api_qualitygates_project_status`, `api_issues_search`, `api_measures_component`, `api_hotspots_search`, `api_ce_task`, `api_issues_add_comment`, `api_issues_do_transition`, `api_download`, `api_get`, `api_head`, `api_put`, `api_delete`, `api_post`, `api_patch` reach any other path below `base_url`.

## When it fails

| What you see | What to do |
|---|---|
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
| [src/skein_drivers_sonarqube/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/sonarqube/src/skein_drivers_sonarqube/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/sonarqube/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/sonarqube/tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`.

## Test it

```console
uv run pytest packages/sonarqube -q
```

## Not finished

- It was not tried with a real service.
- Version 2 of the Web API is reached with the raw calls only.

## Documents

[docs/sonarqube.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/sonarqube.md) explains the driver in full. [driver-sonarqube](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-sonarqube.md) is the generated page of its capabilities and settings.
