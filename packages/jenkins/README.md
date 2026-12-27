<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add "skein-drivers-jenkins @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/jenkins"
```

## Settings

```yaml
# config/drivers/jenkins.yaml
base_url: "https://ci.example.com"
user: "mia"
```

`base_url` and `user` stand in `config/drivers/jenkins.yaml`; the token comes from the environment: `SKEIN_DRIVERS__JENKINS__TOKEN`. The other settings have a default: [the table](../../docs/jenkins.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_jenkins/](src/skein_drivers_jenkins/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/jenkins -q
```

## Not finished

- It was not tried with a real server.
- It does not send a file as a parameter of a build.

## Documents

[docs/jenkins.md](../../docs/jenkins.md) explains the driver in full. [driver-jenkins](../../wiki/driver-jenkins.md) is the generated page of its capabilities and settings.
