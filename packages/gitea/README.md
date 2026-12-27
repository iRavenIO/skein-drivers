<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add skein-drivers-gitea
```

or `pip install skein-drivers-gitea`.

## Settings

`base_url` is the API of your server, with `/api/v1`, such as `https://git.example.com/api/v1`. It has no default. A personal access token comes from the environment: `SKEIN_DRIVERS__GITEA__TOKEN`.

For a test, `use = "skein_drivers_gitea:ScriptedGitea"` answers without the service.

A setting goes in `config/drivers/gitea.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the API of the server, such as https://git.example.com/api/v1 | none, needed |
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

There is one capability for each operation of the description: 537 of them, 261 of which are `GET`. A capability is named after its operation and takes its parameters. [The generated page](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-gitea.md) lists them all.

These have a recorded answer in the fake:

| Capability | What it does |
|---|---|
| `issue_create_comment` | Add a comment to an issue. |
| `issue_create_issue` | Create an issue. If using deadline only the date will be taken into account, and time of day ignored. |
| `issue_list_issues` | List a repository's issues. |
| `repo_create_pull_request` | Create a pull request. |
| `repo_create_status` | Create a commit status. |
| `repo_download_pull_diff_or_patch` | Get a pull request diff or patch. |
| `repo_get_pull_request` | Get a pull request. |
| `repo_list_pull_requests` | List a repo's pull requests. |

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
| [src/skein_drivers_gitea/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/gitea/src/skein_drivers_gitea/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/gitea/fixtures/README.md) | the answers of the fake |
| `vendor/` | Gitea's description of its API (MIT), and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/gitea/tests/README.md) | the tests |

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

- It was not tried with a real service.
- Operations that only Forgejo has are reached with the raw calls.

## Documents

[docs/gitea.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/gitea.md) explains the driver in full. [driver-gitea](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-gitea.md) is the generated page of its capabilities and settings.
