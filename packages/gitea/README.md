<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-gitea

The `gitea` driver for Skein calls every operation of the Gitea API, on a Gitea or a Forgejo server.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver gitea=fake:fakes/gitea.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.3 s
         the status is 200

passed   1 line in 1.3 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055011-5818
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.gitea]
use = "skein_drivers_gitea:GiteaApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"gitea": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.gitea.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/gitea.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add "skein-drivers-gitea @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/gitea"
```

## Settings

`base_url` is the API of your server, with `/api/v1`, such as `https://git.example.com/api/v1`. It has no default. A personal access token comes from the environment: `SKEIN_DRIVERS__GITEA__TOKEN`.

For a test, `use = "skein_drivers_gitea:ScriptedGitea"` answers without the service.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_gitea/](src/skein_drivers_gitea/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | Gitea's description of its API (MIT), and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`.

## A new description

Put the new file in `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name gitea --url <address> --fetched <day>
```

Then change the table in `tests/test_flags.py`, and read the diff.

## Test it

```console
uv run pytest packages/gitea -q
```

## Not finished

- It was not tried with a token, and no change was tried on a server.
- Operations that only Forgejo has are reached with the raw calls.

## Documents

[docs/gitea.md](../../docs/gitea.md) explains the driver in full. [driver-gitea](../../wiki/driver-gitea.md) is the generated page of its capabilities and settings.
