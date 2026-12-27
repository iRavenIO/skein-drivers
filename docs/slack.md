# The `slack` driver

Package `skein-drivers-slack`, import `skein_drivers_slack`. It sends messages and files to Slack, reads channels and threads, and finds a user by email. A raw call reaches every other method of [Slack's Web API](https://docs.slack.dev/reference/methods). Settings, pages and errors that are not named here are those of [openapi.md](openapi.md).

The contract is written by hand. Slack's own description of the Web API is archived: its last change is from 2021, and it lacks the present upload of files.

## Use it

```toml
# skein.toml
[drivers.slack]
use = "skein_drivers_slack:SlackApi"
```

The token of the app comes from the environment: `SKEIN_DRIVERS__SLACK__TOKEN`. For a bot it begins with `xoxb-`.

```python
from skein import Result, given


@given("{text} is posted to {channel}", drivers={"slack": ["chat_post_message"]}, outputs={"ts": str})
def posted(ctx, text, channel):
    """Post a message and give its `ts`, which names it."""
    answer = ctx.drivers.slack.chat_post_message(channel, text)
    return Result(0, outputs={"ts": answer["ts"]})
```

For a test, `use = "skein_drivers_slack:ScriptedSlack"` answers from `packages/slack/fixtures/` without a request.

## Settings

Those of [openapi.md](openapi.md#settings). These are different:

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the Web API | `https://slack.com/api` |
| `token` | The token of the app, a secret | none, needed |
| `page_size` | Entries of one page of a list, at most 999 | 200 |

## The capabilities

| Capability | Method of Slack | Scope of the app | Flag |
|---|---|---|---|
| `chat_post_message` | `chat.postMessage` | `chat:write` | none |
| `chat_update` | `chat.update` | `chat:write` | none |
| `files_upload` | the three steps of an upload, see below | `files:write` | none |
| `conversations_history` | `conversations.history` | `channels:history`, `groups:history`, `im:history` or `mpim:history` | `read_only` |
| `conversations_replies` | `conversations.replies` | the same | `read_only` |
| `conversations_list` | `conversations.list` | `channels:read`, `groups:read`, `im:read` or `mpim:read` | `read_only` |
| `users_lookup_by_email` | `users.lookupByEmail` | `users:read.email` | `read_only` |
| `api_get` | any method that only reads | see its page | `read_only` |
| `api_post` | any method | see its page | none |

An argument has the name it has in Slack's reference, and an answer is the one Slack gives. The [wiki page](../wiki/driver-slack.md) lists all arguments.

## The raw calls

```python
found = ctx.drivers.slack.api_get("/pins.list", {"channel": "C123ABC456"})
ctx.drivers.slack.api_post("/reactions.add", body={"channel": "C123ABC456", "timestamp": ts, "name": "eyes"})
```

- `api_get` takes only a method whose name says that it reads, such as `.list`, `.info` or `.history`. Slack would do any method for a `GET`, and the core may repeat a call that reads. Call every other method with `api_post`.
- A raw call is one request and follows no pages.
- Arguments go to Slack as a form, which every method takes. A list of names becomes one text with commas; any other list or object becomes JSON.

## Messages

- **Channel.** `channel` is an id such as `C123ABC456`. `conversations_list` gives the id for a name. For a message to a person, give the id of the user.
- **The app must be in the channel**, or Slack says `not_in_channel`.
- **`ts`** names a message in its channel. It is a text: do not make a number of it, which loses digits. With `thread_ts`, a new message is a reply.
- **Text from outside.** Slack reads `<!channel>` in a text as a call to everybody. Replace `&`, `<` and `>` with `&amp;`, `&lt;` and `&gt;` in a text that you did not write.
- **Long texts.** Slack cuts a text at 40,000 characters. The driver writes the warning of Slack to the log.
- **Twice.** Slack documents no idempotency key, so nothing is sent for `ONCE`. The core does not repeat a message by itself.

## Files

```python
ctx.drivers.slack.files_upload("out/report.pdf", channel="C123ABC456", initial_comment="The report")
ctx.drivers.slack.files_upload(content=text, filename="notes.txt")
```

`file` is a path in the project; `content` is a text and needs a `filename`. The driver asks Slack for an address, sends the file there without the token, and then asks Slack to show it. Without a `channel`, only the app sees the file. When one of the first two steps fails, the error has `sent: False`: Slack throws the file away. When the last one fails, nobody knows whether the file is shown.

The driver reads the whole file into memory. An empty file is refused.

## Pages

`conversations_history`, `conversations_replies` and `conversations_list` give all entries, up to `max_pages` pages.

- With `limit` the answer is one page of at most so many entries: `conversations_history(channel, limit=20)` gives the newest 20 messages.
- To go on by hand, give `response_metadata.next_cursor` of the answer as `cursor`. That is one page too.
- `oldest` and `latest` take a `ts` and keep an answer small.

Slack can allow an app much less: since 29 May 2025, a new app that is sold outside the Slack Marketplace gets one request a minute and 15 messages for each request for history and replies. An app that a workspace made for itself has the usual limits.

## Errors

Slack answers with status 200 also when a call fails, with `ok: false` and a code in `error`. The driver makes a `DriverError` of it. Its `data` has the `status`, the code as `error`, and `needed` (a scope) or `arg` when Slack names one.

| Kind | Codes |
|---|---|
| `auth` | `invalid_auth`, `not_authed`, `missing_scope`, `not_in_channel`, `token_revoked` and others about rights |
| `not_found` | every code that ends in `_not_found` |
| `rate_limit` | `ratelimited`, `rate_limited`, and the status 429. The wait is the one in `Retry-After` |
| `timeout` | `request_timeout` |
| `unavailable` | `internal_error`, `fatal_error`, `service_unavailable`, and an answer that is not from Slack |
| `invalid_request` | every other code |

After `internal_error` or `fatal_error`, Slack may have done a part of the call. So the error does not say `sent: False`, and neither does any other answer of Slack. A connection that was never made and a call that the driver refuses do say it.

## Tried live

On 23 December 2026, without a real token: Slack refuses a wrong token, and a method that does not exist. With a token nothing was tried: there was no workspace for tests. So no message and no file was sent.

```console
uv run pytest packages/slack -m live -q      # SKEIN_SLACK_TEST_TOKEN: the token of an app in your workspace
```
