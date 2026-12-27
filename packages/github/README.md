<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-github

The `github` driver for Skein calls every operation of the GitHub REST API, and GraphQL.

```skein
FLOW: List the open pull requests

  GIVEN the open pull requests of {input.repo}
    AS [open]
```

```text
$ skein run flows/pulls.skein --input repo=octocat/Hello-World --driver github=skein_drivers_github:ScriptedGitHub
flows/pulls.skein  1 line

ok       line 3  the open pull requests of {input.repo}                    2.1 s
         #1347 Amazing new feature
         #1346 Update the README with new information

passed   1 line in 2.1 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055020-7e0f
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.github]
use = "skein_drivers_github:GitHubApi"
```

`steps/pulls.py` has the step. Each operation of the API is a capability with the name that GitHub gives it:

```python
from skein import Result, given


@given(
    "the open pull requests of {repo}",
    drivers={"github": ["pulls_list"]},
    outputs={"numbers": list},
)
def open_pulls(ctx, repo):
    """The numbers of the open pull requests."""
    owner, name = repo.split("/")
    pulls = ctx.drivers.github.pulls_list(owner, name, state="open")
    for pull in pulls:
        ctx.log.info("#%d %s", pull["number"], pull["title"])
    return Result(0, outputs={"numbers": [pull["number"] for pull in pulls]})
```

The command names `ScriptedGitHub`, a fake that comes with the package. It has recorded answers and sends nothing. To ask GitHub, leave out `--driver` and set the token ([Settings](#settings)). A raw call reaches what GitHub's description lacks.

## Install

```console
uv add "skein-drivers-github @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/github"
```

To work as a GitHub App, install the extra `app`: `skein-drivers-github[app]`.

## Settings

The token comes from the environment: `SKEIN_DRIVERS__GITHUB__TOKEN`. For an Enterprise Server, `base_url` is the address of its API. All settings: [the table](../../docs/github.md#settings).

## Start a flow from GitHub Actions

The package also has the trigger writer `github-actions`. It writes the workflows that start the flows of a project ([how](../../docs/github.md#start-flows-from-github-actions)).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_github/](src/skein_drivers_github/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| `vendor/` | GitHub's description of its API (MIT licence), and where it came from (`VERSION`) |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`, which asks for the core at 0.10.0 or newer.

## A new description

Put the new file in `vendor/`, delete the old one, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name github --url <address> --fetched <day>
```

Read the diff of `generated.py`. The tests then name what else must change: the number of operations in `docs/github.md` and in `tests/test_flags.py`. When the date in the name of the file changed, change the default of `api_version` in `driver.py` too.

## Test it

```console
uv run pytest packages/github -q
```

## Not finished

- It was not tried with a real token, a real GitHub App or a real Enterprise Server.
- The workflows of the trigger writer were not tried on GitHub.

## Documents

[docs/github.md](../../docs/github.md) explains the driver in full. [driver-github](../../wiki/driver-github.md) is the generated page of its capabilities and settings, and [trigger-github-actions](../../wiki/trigger-github-actions.md) the one of the trigger writer.
