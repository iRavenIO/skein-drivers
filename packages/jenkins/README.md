<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-jenkins

The `jenkins` driver for Skein starts and watches the builds of a Jenkins server.

```skein
FLOW: Start a build

  THEN the job {input.job} is started
    AS [queued]
```

```text
$ skein run flows/build.skein --input job=team/app --driver jenkins=skein_drivers_jenkins:ScriptedJenkins
flows/build.skein  1 line

ok       line 3  the job {input.job} is started                            1.2 s
         the build waits as number 25

passed   1 line in 1.2 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055057-256e
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.jenkins]
use = "skein_drivers_jenkins:JenkinsApi"
```

`steps/builds.py` has the step. The core never repeats this call, because a second one starts a second build:

```python
from skein import Result, then


@then(
    "the job {path} is started",
    drivers={"jenkins": ["start"]},
    outputs={"queue_id": int},
)
def start(ctx, path):
    """Start one build. `queue_id` tells which build came of it."""
    started = ctx.drivers.jenkins.start(path)
    ctx.log.info("the build waits as number %s", started["queue_id"])
    return Result(0, outputs={"queue_id": started["queue_id"]})
```

The command names `ScriptedJenkins`, a fake that comes with the package. It has recorded answers and sends nothing. To start a real build, leave out `--driver` and set the address, the user and the token ([Settings](#settings)). The driver also reads jobs, builds and logs, stops a build, and reads any other page with `api_get`.

## Install

```console
uv add skein-drivers-jenkins
```

or `pip install skein-drivers-jenkins`.

## Settings

```yaml
# config/drivers/jenkins.yaml
base_url: "https://ci.example.com"
user: "mia"
```

`base_url` and `user` stand in `config/drivers/jenkins.yaml`; the token comes from the environment: `SKEIN_DRIVERS__JENKINS__TOKEN`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the service, for example https://api.example.com | none, needed |
| `token` | Secret. The API token of the user | none, needed |
| `auth` | basic: the user and the API token | `basic` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-jenkins/<version>` |
| `user` | The name of the user | none, needed |
| `builds` | Builds that `job` gives, the newest first | `10` |
| `max_log` | Signs of a log at most: its end is kept | `100000` |

## What each call does

| Call | What it does |
|---|---|
| `job(path)` | A job with its last builds, or a folder with its jobs. |
| `build(path, number)` | One build. `building` is true and `result` is null until it ends. |
| `build_log(path, number)` | The console output of a build: `text`, its end when it is long, `size` in signs, and `truncated`. |
| `queue_item(id)` | A start that waits. When the build began, `executable` has its number. |
| `start(path, parameters=)` | Start a build, with `parameters` when the job has them: an empty object takes their defaults. It gives `queue_id` for `queue_item`. Doing it twice starts two. |
| `stop(path, number)` | Stop a build. |

The raw calls `api_download`, `api_get`, `api_head`, `api_post` reach any other path below `base_url`.

## When it fails

| What you see | What to do |
|---|---|
| `auth` (401 or 403) | The token is wrong or has no right to do this |
| `not_found` (404) | The thing is not there, or the token may not see it |
| `rate_limit` (429) | Wait. The error carries the wait that the service asks for |
| `unavailable` (5xx, or no connection) | Check `base_url` and the service. For a certificate of your own authority, set `ca_file` |
| `timeout` | Raise `timeout` |
| An answer is refused as too large | Raise `max_answer_mb`, or save the file with `api_download` |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_jenkins/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/jenkins/src/skein_drivers_jenkins/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/jenkins/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/jenkins/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/jenkins -q
```

## Not finished

- It was not tried with a real service.
- It does not send a file as a parameter of a build.

## Documents

[docs/jenkins.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/jenkins.md) explains the driver in full. [driver-jenkins](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-jenkins.md) is the generated page of its capabilities and settings.
