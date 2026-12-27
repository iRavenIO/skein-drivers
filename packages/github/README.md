<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add skein-drivers-github
```

To work as a GitHub App, install the extra `app`: `skein-drivers-github[app]`.

## Settings

Write settings in `config/drivers/github.yaml`, or as variables such as `SKEIN_DRIVERS__GITHUB__TIMEOUT`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `base_url` | `https://api.github.com` | Enterprise Server: `https://<host>/api/v3`. |
| `token` (secret) | none | The token. With `basic`: `name:password`. |
| `auth` | `bearer` | `bearer` (a token), `app` (a GitHub App), `basic` or `none`. |
| `ca_file` | none | A file with certificates that are trusted beside the public ones. |
| `client_certificate` | none | A file with the client certificate. |
| `client_key` (secret) | none | The key of `client_certificate`, as text. Empty: the key is in that file. |
| `timeout` | 30.0 | Seconds without an answer before a request gives up. |
| `max_answer_mb` | 64 | A larger answer is refused. |
| `user_agent` | `skein-drivers-github/0.1.1` | The `User-Agent` header. |
| `page_size` | 100 | Entries of one page of a list. 0: as the service likes. |
| `max_pages` | 100 | Pages of one list at most. More are left out. |
| `app_id` | empty | The client id or app id of the GitHub App, as text. |
| `installation_id` | 0 | The installation that the app works for. |
| `private_key` (secret) | none | The text of the PEM file of the app. |
| `api_version` | `2026-03-10` | The API version to ask for. Empty: GitHub chooses. |

The token variable is `SKEIN_DRIVERS__GITHUB__TOKEN`.

## Methods

Each operation of the REST API is a capability with the name that GitHub gives it, such as `pulls_list`. `graphql_read` runs a query and `graphql` runs a mutation. `api_get`, `api_head`, `api_post`, `api_put`, `api_patch`, `api_delete` and `api_download` are the raw calls. A capability marked *repeatable* only reads: the core may try it again, and a dry run calls it. The core never repeats the others.

The [wiki](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-github.md) lists every capability.

## Limits

- A list stops after `max_pages` pages, with a warning in the log.
- A raw call does not follow pages.

## When it fails

| Message | What to do |
|---|---|
| `auth app needs app_id, installation_id and private_key` | Set all three. |
| `no token for the installation` | Check `app_id`, `installation_id` and the private key. |
| `auth bearer needs a token` | Set the token variable, or set `auth: none`. |
| `cannot connect to <host>` | Check `base_url` and the network. For a certificate of your own authority, set `ca_file`. |
| `no answer in time` | Raise `timeout`. |
| `the token holds a character no header may have` | Remove the line break or other control character from the variable. |

## Start a flow from GitHub Actions

The package also has the trigger writer `github-actions`. It writes the workflows that start the flows of a project ([how](https://github.com/iRavenIO/skein-drivers/blob/main/docs/github.md#start-flows-from-github-actions)).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_github/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/github/src/skein_drivers_github/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/github/fixtures/README.md) | the answers of the fake |
| `vendor/` | GitHub's description of its API (MIT licence), and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/github/tests/README.md) | the tests |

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

- It was not tested with a real token, GitHub App or Enterprise Server.
- The workflows of the trigger writer were not tested on GitHub.

## Documents

[docs/github.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/github.md) explains the driver in full. [driver-github](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-github.md) is the generated page of its capabilities and settings, and [trigger-github-actions](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/trigger-github-actions.md) the one of the trigger writer.
