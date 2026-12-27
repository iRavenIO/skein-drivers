<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-gitlab

The `gitlab` driver for Skein calls every operation of the GitLab REST API, and GraphQL.

```skein
FLOW: List the open merge requests

  GIVEN the open merge requests of {input.project}
    AS [open]
```

```text
$ skein run flows/requests.skein --input project=my-group/my-project --driver gitlab=skein_drivers_gitlab:ScriptedGitLab
flows/requests.skein  1 line

ok       line 3  the open merge requests of {input.project}                2.2 s
         !1 test1
         !2 test2

passed   1 line in 2.2 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055032-32b9
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.gitlab]
use = "skein_drivers_gitlab:GitLabApi"
```

`steps/requests.py` has the step. The name of a capability comes from the method and the path of the operation:

```python
from skein import Result, given


@given(
    "the open merge requests of {project}",
    drivers={"gitlab": ["get_projects_merge_requests"]},
    outputs={"numbers": list},
)
def open_requests(ctx, project):
    """The numbers of the open merge requests."""
    found = ctx.drivers.gitlab.get_projects_merge_requests(project, state="opened")
    for request in found:
        ctx.log.info("!%d %s", request["iid"], request["title"])
    return Result(0, outputs={"numbers": [request["iid"] for request in found]})
```

The command names `ScriptedGitLab`, a fake that comes with the package. It has recorded answers and sends nothing. To ask GitLab, leave out `--driver` and set the token ([Settings](#settings)). A raw call reaches what GitLab's description lacks.

## Install

```console
uv add "skein-drivers-gitlab @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/gitlab"
```

## Settings

The token comes from the environment: `SKEIN_DRIVERS__GITLAB__TOKEN`. For an instance of your own, `base_url` is its address. All settings: [the table](../../docs/gitlab.md#settings).

## Start a flow from GitLab CI

The package also has the trigger writer `gitlab-ci`. It writes the jobs of GitLab CI that start the flows of a project ([how](../../docs/gitlab.md#start-flows-from-gitlab-ci)).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_gitlab/](src/skein_drivers_gitlab/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | the facts of GitLab's description of its API, and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`, which asks for the core at 0.10.0 or newer.

## A new description

Cut the new file with `scripts/facts.py` of this repository into `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/openapi_v3.yaml --package . --name gitlab --url <address> --fetched <day>
```

Read the diff of `generated.py`: a new operation can change the name of another one ([docs/gitlab.md](../../docs/gitlab.md#the-names)). The tests then name what else must change: the number of operations in `docs/gitlab.md` and in `tests/test_flags.py`. Compare the table `KEYSET` in `driver.py` with GitLab's list of keyset pages.

## Test it

```console
uv run pytest packages/gitlab -q
```

## Not finished

- It was not tried with a real token or on an instance other than gitlab.com.
- The jobs of the trigger writer were not tried in a real pipeline.

## Documents

[docs/gitlab.md](../../docs/gitlab.md) explains the driver in full. [driver-gitlab](../../wiki/driver-gitlab.md) is the generated page of its capabilities and settings, and [trigger-gitlab-ci](../../wiki/trigger-gitlab-ci.md) the one of the trigger writer.
