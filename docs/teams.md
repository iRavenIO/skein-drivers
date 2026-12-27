# The `teams` driver

Package `skein-drivers-teams`, import `skein_drivers_teams`. It posts to channels of Microsoft Teams and reads them through [Microsoft Graph](https://learn.microsoft.com/en-us/graph/api/resources/teams-api-overview). Settings and errors that are not named here are those of [openapi.md](openapi.md).

The contract is written by hand, as for `slack`. The official description of Graph has 45 MB, too large to keep, and a part of it is no longer the provider's file.

## Use it

```toml
# skein.toml
[drivers.teams]
use = "skein_drivers_teams:TeamsApi"
```

`config/drivers/teams.yaml` has the settings of the driver:

```yaml
tenant: "acme.example"
client_id: "00000000-0000-0000-0000-000000000000"
```

For a test, `use = "skein_drivers_teams:ScriptedTeams"` answers from `packages/teams/fixtures/` without a request.

## Who asks

Every secret is optional. A capability that lacks its own stops before a request and names the setting.

| Way | Settings | What it can do |
|---|---|---|
| A webhook of the Workflows app | `webhook_url`, the whole address | `post_webhook` |
| The token of a person | `token` | everything of Graph that the person may |
| An app with its own rights | `tenant`, `client_id`, `client_secret` | reading; not posting |

Graph does not let a program post to a channel with its own rights. Such a `post_message` or `reply` is an `auth` error that names the webhook. When both `token` and `client_secret` are set, `token` is used. The older webhooks of Office 365 connectors ended in May 2026.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of Graph | `https://graph.microsoft.com/v1.0` |
| `webhook_url` | The address of a webhook, a secret | none |
| `token` | A token of a person, a secret | none |
| `tenant`, `client_id` | The app | none |
| `client_secret` | The secret of the app | none |
| `max_pages` | Pages of one list at most | 100 |
| `timeout` | Seconds without an answer | 30 |

The secrets come from the environment, such as `SKEIN_DRIVERS__TEAMS__WEBHOOK_URL`.

## The capabilities

| Capability | What it does | Flag |
|---|---|---|
| `post_webhook(card)` | a plain text, or an Adaptive Card, to the channel of the webhook | none |
| `post_message(team, channel, text)` | a plain text to a channel | none |
| `reply(team, channel, message, text)` | an answer in a thread | none |
| `messages(team, channel, limit)` | the messages that start a thread: `messages`, `truncated` | `read_only` |
| `channels(team)` | `channels`, `truncated` | `read_only` |
| `api_get(path, params)` | read anything of Graph, one page | `read_only` |
| `api_post(path, params, body)` | any `POST` of Graph | none |

- `messages` gives the messages that start a thread, and no replies. Graph sorts them by the last change of the thread, a reply included, so an old message with a new reply comes first.
- `post_webhook` answers `accepted`. A 202 means that Teams took the request, not that the message is there.
- A text is never read as HTML or Markdown. A card that you give as an object is sent as it is: escape what comes from outside yourself.
- A list follows `@odata.nextLink`, only on the host of `base_url`. A `/delta` path through `api_get` is one page.
- `api_get` refuses the passwords and keys of devices. A secret that Graph makes in an answer is masked.

## Tried live

Nothing was tried with a real tenant or a real webhook. The [live test](../packages/teams/tests/test_live.py) was not run. The form of the body of the webhook follows the Adaptive Card of a workflow; it was not tried.
