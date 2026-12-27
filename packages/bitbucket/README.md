<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-bitbucket

The `bitbucket` driver for Skein calls every operation of the REST API 2.0 of Bitbucket Cloud: repositories, pull requests, pipelines and the rest.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver bitbucket=fake:fakes/bitbucket.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.8 s
         the status is 200

passed   1 line in 1.9 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054837-efbb
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.bitbucket]
use = "skein_drivers_bitbucket:BitbucketApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"bitbucket": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.bitbucket.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/bitbucket.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add skein-drivers-bitbucket
```

or `pip install skein-drivers-bitbucket`.

## Settings

The token comes from the environment: `SKEIN_DRIVERS__BITBUCKET__TOKEN`. By default it is an access token of a repository, a project or a workspace (`auth: bearer`). For the API token of a person, set `auth: basic` and `email`.

For a test, `use = "skein_drivers_bitbucket:ScriptedBitbucket"` answers without the service.

A setting goes in `config/drivers/bitbucket.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the API of Bitbucket Cloud | `https://api.bitbucket.org/2.0` |
| `token` | Secret. The token. With `auth: basic`: `name:password` | none |
| `auth` | bearer (an access token of a repository, project or workspace, or an OAuth token), basic (email and API token) or none | `bearer` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-bitbucket/<version>` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |
| `email` | The account of an API token. Needed with auth basic | none |

## What each call does

There is one capability for each operation of the description: 298 of them, 158 of which are `GET`. A capability is named after its operation and takes its parameters. [The generated page](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-bitbucket.md) lists them all.

These have a recorded answer in the fake:

| Capability | What it does |
|---|---|
| `get_repositories_pullrequests` | List pull requests. |
| `get_repositories_pullrequests_by_pull_request_id` | Get a pull request. |
| `get_repositories_pullrequests_diff` | List changes in a pull request. |
| `get_repositories_pullrequests_statuses` | List commit statuses for a pull request. |
| `get_repositories_src_by_path` | Get file or directory contents. |
| `post_repositories_pipelines` | Run a pipeline. |
| `post_repositories_pullrequests` | Create a pull request. |
| `post_repositories_pullrequests_comments` | Create a comment on a pull request. |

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
| `auth` with an API token of a person | Set `auth: basic` and `email` |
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
| [src/skein_drivers_bitbucket/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/bitbucket/src/skein_drivers_bitbucket/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/bitbucket/fixtures/README.md) | the answers of the fake |
| `vendor/` | the facts of Atlassian's description of the API, and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/bitbucket/tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi` and `httpx2`.

## A new description

Cut the new file with `scripts/facts.py` of this repository into `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name bitbucket --url <address> --fetched <day>
```

Read the diff of `generated.py`. Then change the counts and the exceptions in `tests/test_flags.py`.

## Test it

```console
uv run pytest packages/bitbucket -q
```

## Not finished

- It was not tried with a real service.
- Bitbucket Data Center has another API and is not covered.

## Documents

[docs/bitbucket.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/bitbucket.md) explains the driver in full. [driver-bitbucket](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-bitbucket.md) is the generated page of its capabilities and settings.
