<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-notion

The `notion` driver for Skein calls the operations in the OpenAPI description of Notion, without the three of OAuth: pages, blocks, data sources, comments and the rest.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver notion=fake:fakes/notion.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.0 s
         the status is 200

passed   1 line in 1.0 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055236-f8ab
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.notion]
use = "skein_drivers_notion:NotionApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"notion": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.notion.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/notion.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add skein-drivers-notion
```

or `pip install skein-drivers-notion`.

## Settings

The token of an integration comes from the environment: `SKEIN_DRIVERS__NOTION__TOKEN`. A page must be shared with the integration, or Notion answers that it is not there.

For a test, `use = "skein_drivers_notion:ScriptedNotion"` answers without the service.

A setting goes in `config/drivers/notion.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the API of Notion | `https://api.notion.com` |
| `token` | Secret. The token. With `auth: basic`: `name:password` | none |
| `auth` | `bearer`, `basic`, `header:<name>` or `none` | `bearer` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-notion/<version>` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |
| `api_version` | The version of the API, sent in the header Notion-Version | `2026-12-01` |

## What each call does

There is one capability for each operation of the description: 67 of them, 27 of which are `GET`. A capability is named after its operation and takes its parameters. [The generated page](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-notion.md) lists them all.

These have a recorded answer in the fake:

| Capability | What it does |
|---|---|
| `create_a_comment` | Create a comment. |
| `get_block_children` | Retrieve block children. |
| `patch_block_children` | Append block children. |
| `post_database_query` | Query a data source. |
| `post_page` | Create a page. |
| `post_search` | Search by title. |
| `retrieve_a_page` | Retrieve a page. |
| `retrieve_page_markdown` | Retrieve a page as markdown. |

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
| `not_found` for a page that exists | Share the page with the integration |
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
| [src/skein_drivers_notion/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/notion/src/skein_drivers_notion/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/notion/fixtures/README.md) | the answers of the fake |
| `vendor/` | the facts of Notion's description of the API, and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/notion/tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi` and `httpx2`.

## A new description

Cut the new file with `scripts/facts.py` of this repository into `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name notion --url <address> --fetched <day>
```

Read the diff of `generated.py`, and the default of `api_version` in `driver.py`. Then change the counts in `tests/test_flags.py`.

## Test it

```console
uv run pytest packages/notion -q
```

## Not finished

- It was not tried with a real service.
- A list that is read with `POST`, such as a search, gives one page for each call.

## Documents

[docs/notion.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/notion.md) explains the driver in full. [driver-notion](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-notion.md) is the generated page of its capabilities and settings.
