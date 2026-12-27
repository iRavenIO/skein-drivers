<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add "skein-drivers-sonarqube @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/sonarqube"
```

## Settings

`base_url` is your server, or `https://sonarcloud.io` for the Cloud. It has no default. A token comes from the environment: `SKEIN_DRIVERS__SONARQUBE__TOKEN`.

For a test, `use = "skein_drivers_sonarqube:ScriptedSonarQube"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_sonarqube/](src/skein_drivers_sonarqube/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`.

## Test it

```console
uv run pytest packages/sonarqube -q
```

## Not finished

- It was not tried against a server.
- Version 2 of the Web API is reached with the raw calls only.

## Documents

[docs/sonarqube.md](../../docs/sonarqube.md) explains the driver in full. [driver-sonarqube](../../wiki/driver-sonarqube.md) is the generated page of its capabilities and settings.
