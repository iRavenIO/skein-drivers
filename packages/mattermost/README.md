<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-mattermost

The `mattermost` driver for Skein posts and reads messages on a Mattermost server.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver mattermost=fake:fakes/mattermost.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.0 s
         the status is 200

passed   1 line in 1.0 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055137-abbb
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.mattermost]
use = "skein_drivers_mattermost:MattermostApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which the driver has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"mattermost": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.mattermost.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/mattermost.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add skein-drivers-mattermost
```

or `pip install skein-drivers-mattermost`.

## Settings

`base_url` is your server, without `/api/v4`. It has no default. The token of a bot, or a personal access token, comes from the environment: `SKEIN_DRIVERS__MATTERMOST__TOKEN`.

For a test, `use = "skein_drivers_mattermost:ScriptedMattermost"` answers without the service.

A setting goes in `config/drivers/mattermost.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the server, such as https://chat.example.com, without /api/v4 | none, needed |
| `token` | Secret. The token. With `auth: basic`: `name:password` | none |
| `auth` | `bearer`, `basic`, `header:<name>` or `none` | `bearer` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-mattermost/<version>` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |
| `mentions` | Whether @all, @channel and @here in a text call people | `false` |

## What each call does

| Call | What it does |
|---|---|
| `create_post(channel_id, message, root_id=, file_ids=, props=)` | Post a message to a channel. With `root_id` it is a reply. `file_ids` come from `upload_file`. Sending it twice posts it twice. |
| `get_posts_for_channel(channel_id, page=, per_page=, since=, before=, after=)` | The posts of a channel: `order` has their ids, the newest first, and `posts` the posts by id. All pages, or one with `page` (from 0). `since` is a time in milliseconds. |
| `get_post_thread(post_id)` | A post and its replies, as `order` and `posts`. |
| `get_channel_by_name(team_id, channel_name)` | A channel of a team, for its id. `channel_name` is the name in the address. |
| `get_user_by_email(email)` | The user with an address. |
| `upload_file(channel_id, file=, content=, filename=)` | Upload the file at the path `file`, or the text `content` with a `filename`, for a post in a channel. The answer has `file_infos`; give an id of it to `create_post`. |

The raw calls `api_download`, `api_get`, `api_head`, `api_put`, `api_delete`, `api_post`, `api_patch` reach any other path below `base_url`.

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
| [src/skein_drivers_mattermost/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/mattermost/src/skein_drivers_mattermost/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/mattermost/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/mattermost/tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`.

## Test it

```console
uv run pytest packages/mattermost -q
```

## Not finished

- It was not tried with a real service.
- `ONCE` sends no key: the API reference names none.

## Documents

[docs/mattermost.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/mattermost.md) explains the driver in full. [driver-mattermost](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-mattermost.md) is the generated page of its capabilities and settings.
