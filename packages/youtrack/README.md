<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-youtrack

The `youtrack` driver for Skein reads and opens issues of JetBrains YouTrack, comments on them, and reads articles.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver youtrack=fake:fakes/youtrack.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.0 s
         the status is 200

passed   1 line in 1.0 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055420-a4fe
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.youtrack]
use = "skein_drivers_youtrack:YouTrackApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"youtrack": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.youtrack.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/youtrack.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add skein-drivers-youtrack
```

or `pip install skein-drivers-youtrack`.

## Settings

```yaml
# config/drivers/youtrack.yaml
base_url: "https://example.youtrack.cloud"
```

`base_url` is the address of your installation, without `/api`. It has no default. The permanent token comes from the environment: `SKEIN_DRIVERS__YOUTRACK__TOKEN`. YouTrack gives only `id` and `$type` of a thing unless `fields` names more.

For a test, `use = "skein_drivers_youtrack:ScriptedYouTrack"` answers without the service.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the installation, without /api: https://example.youtrack.cloud, or one that ends in /youtrack | none, needed |
| `token` | Secret. The token. With `auth: basic`: `name:password` | none |
| `auth` | `bearer`, `basic`, `header:<name>` or `none` | `bearer` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-youtrack/<version>` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |

## What each call does

| Call | What it does |
|---|---|
| `get_issues(query=, fields=, skip=, top=)` | The issues that match `query`, written as in the search field of YouTrack. All of them; with `skip` or `top` one page. |
| `get_issues_by_id(id, fields=)` | One issue. `id` is such as `EX-1`. |
| `get_issues_comments(id, fields=, skip=, top=)` | The comments of an issue. |
| `post_issues(body, fields=)` | Open an issue: `{"project": {"id": "0-1"}, "summary": "..."}`. |
| `post_issues_comments(id, body, fields=)` | Comment on an issue: `{"text": "..."}`. |
| `post_commands(body, fields=)` | Run a command, such as `{"query": "State Fixed", "issues": [{"idReadable": "EX-1"}]}`. |
| `get_articles(fields=, skip=, top=)` | The articles of the knowledge base. |

The raw calls `api_download`, `api_get`, `api_head`, `api_post`, `api_delete` reach any other path below `base_url`.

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
| [src/skein_drivers_youtrack/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/youtrack/src/skein_drivers_youtrack/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/youtrack/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/youtrack/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`. There is no `vendor/`: the contract is written by hand ([why](https://github.com/iRavenIO/skein-drivers/blob/main/docs/youtrack.md#why-written-by-hand)).

## Test it

```console
uv run pytest packages/youtrack -q
```

## Not finished

- It was not tried with a real service.
- Only seven operations have a capability. The raw calls reach the rest.

## Documents

[docs/youtrack.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/youtrack.md) explains the driver in full. [driver-youtrack](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-youtrack.md) is the generated page of its capabilities and settings.
