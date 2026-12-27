<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-discord

The `discord` driver for Skein posts and reads messages on Discord as a bot, and calls every operation of the API.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver discord=fake:fakes/discord.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       1.7 s
         the status is 200

passed   1 line in 1.7 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054918-22f4
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.discord]
use = "skein_drivers_discord:DiscordApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"discord": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.discord.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/discord.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add skein-drivers-discord
```

or `pip install skein-drivers-discord`.

## Settings

The token of a bot comes from the environment: `SKEIN_DRIVERS__DISCORD__TOKEN`. Only a call of a webhook works without it.

For a test, `use = "skein_drivers_discord:ScriptedDiscord"` answers without the service.

A setting goes in `config/drivers/discord.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the API | `https://discord.com/api/v10` |
| `token` | Secret. The token of the bot. Not needed for a webhook | none |
| `auth` | bot, bearer or none | `bot` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `DiscordBot (https://github.com/iRavenIO/skein-drivers, <version>)` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |

## What each call does

There is one capability for each operation of the description: 249 of them, 107 of which are `GET`. A capability is named after its operation and takes its parameters. [The generated page](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-discord.md) lists them all.

These have a recorded answer in the fake:

| Capability | What it does |
|---|---|
| `create_message` | Create message. |
| `create_thread` | Create thread. |
| `execute_webhook` | Execute webhook. |
| `list_guild_channels` | List guild channels. |
| `list_messages` | List messages. |
| `update_message` | Update message. |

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
| A call asks for a token | Only a webhook call works without the token of the bot |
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
| [src/skein_drivers_discord/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/discord/src/skein_drivers_discord/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/discord/fixtures/README.md) | the answers of the fake |
| `vendor/` | Discord's description of its API (MIT), and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/discord/tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi`.

## A new description

Put the new file in `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name discord --url <address> --fetched <day>
```

Then change the table in `tests/test_flags.py`, and read the diff.

## Test it

```console
uv run pytest packages/discord -q
```

## Not finished

- It was not tried with a real service.

## Documents

[docs/discord.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/discord.md) explains the driver in full. [driver-discord](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-discord.md) is the generated page of its capabilities and settings.
