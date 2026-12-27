<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-confluence

The `confluence` driver for Skein calls every operation of the REST API v2 of Confluence Cloud, and by the raw calls version 1 too.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver confluence=fake:fakes/confluence.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.4 s
         the status is 200

passed   1 line in 1.5 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054851-9d77
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.confluence]
use = "skein_drivers_confluence:ConfluenceApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"confluence": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.confluence.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/confluence.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add skein-drivers-confluence
```

or `pip install skein-drivers-confluence`.

## Settings

`base_url` is your site, and `email` the account that the API token belongs to. The token comes from the environment: `SKEIN_DRIVERS__CONFLUENCE__TOKEN`.

For a test, `use = "skein_drivers_confluence:ScriptedConfluence"` answers without the service.

A setting goes in `config/drivers/confluence.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the site: https://your-site.atlassian.net. With an OAuth token or a token with scopes: https://api.atlassian.com/ex/confluence/<cloud id> | none, needed |
| `token` | Secret. The token. With `auth: basic`: `name:password` | none |
| `auth` | basic (email and API token), bearer (an OAuth token) or none | `basic` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-confluence/<version>` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |
| `email` | The account of the API token. Needed with auth basic | none |

## What each call does

There is one capability for each operation of the description: 260 of them, 150 of which are `GET`. A capability is named after its operation and takes its parameters. [The generated page](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-confluence.md) lists them all.

These have a recorded answer in the fake:

| Capability | What it does |
|---|---|
| `create_footer_comment` | Create footer comment. |
| `create_page` | Create page. |
| `get_page_by_id` | Get page by id. |
| `get_page_footer_comments` | Get footer comments for page. |
| `get_pages` | Get pages. |
| `get_spaces` | Get spaces. |
| `update_page` | Update page. |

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
| [src/skein_drivers_confluence/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/confluence/src/skein_drivers_confluence/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/confluence/fixtures/README.md) | the answers of the fake |
| `vendor/` | the facts of Atlassian's description of version 2 of the API, and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/confluence/tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi` and `httpx2`.

## A new description

Cut the new file with `scripts/facts.py` of this repository into `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name confluence --url <address> --fetched <day>
```

Read the diff of `generated.py`. Then change the counts and the exceptions in `tests/test_flags.py`.

## Test it

```console
uv run pytest packages/confluence -q
```

## Not finished

- It was not tried with a real service.
- Version 1 has no capability of its own: the search with CQL goes through `api_get`.
- Uploading a file, which only version 1 does, is not there: a raw call sends JSON.
- Confluence Data Center has another API and is not covered.

## Documents

[docs/confluence.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/confluence.md) explains the driver in full. [driver-confluence](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-confluence.md) is the generated page of its capabilities and settings.
