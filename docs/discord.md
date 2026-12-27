# The `discord` driver

Package `skein-drivers-discord`, import `skein_drivers_discord`. It posts and reads messages on Discord as a bot, and has every operation of version 10 of the API, with a raw call for the rest. The contract is made from [Discord's own description](https://github.com/discord/discord-api-spec) (MIT), which calls itself a preview; how such a driver works, its settings, pages and errors, is in [openapi.md](openapi.md). This page holds what is special to Discord.

## Use it

```toml
# skein.toml
[drivers.discord]
use = "skein_drivers_discord:DiscordApi"
```

The token of the bot comes from the environment: `SKEIN_DRIVERS__DISCORD__TOKEN`. It is sent as `Authorization: Bot <token>`.

```python
from skein import Result, then


@then(
    "{text} is posted to the channel {channel}",
    drivers={"discord": ["create_message"]},
)
def post(ctx, text, channel):
    """Post a message to a channel, given as its id."""
    ctx.drivers.discord.create_message(channel, {"content": text})
    return Result(0)
```

`list_guild_channels` finds the id of a channel. For a test, `use = "skein_drivers_discord:ScriptedDiscord"` answers from `packages/discord/fixtures/`.

## Settings

Those of [openapi.md](openapi.md#settings). `auth` is `bot` here, and `base_url` is `https://discord.com/api/v10`. Without a token the driver starts, and only calls of a webhook work.

## Webhooks

`execute_webhook` posts without a bot. The token of a webhook is part of its address, so it is an argument of the call. Use the bot when you can. When you use a webhook, a step takes the token from the environment as a secret; never write it in a flow. The driver also tells Skein that it is a secret, so that records and messages hide it. The webhook in the format of Slack is left out: it cannot be told to mention nobody.

## Nobody is called by accident

A text from outside can say `@everyone`. So the driver sends `allowed_mentions` with an empty list, unless the step gives it: in a message, a change of a message, a webhook, the first message of a forum thread and the answer to an interaction. Raw calls of these paths get it too.

## ONCE

A line with `ONCE` sends a `nonce` of 25 characters with `create_message`, and `enforce_nonce`. Discord then gives the first message back and makes no second one. It looks back a few minutes only: after that a repeat posts again.

## Pages

`list_messages` gives the newest first, 100 messages for a page. It reads back from `before`, or on from `after`. `limit` is the number of messages that you want in all; without it you get all of them, at most `max_pages` pages. `around` is one request of 100 at most. A cut list gives a warning. Take one of `before`, `after` and `around`.

## Good to know

A rate limit is a `429`. The error carries the wait that Discord names, with its fraction of a second.

## Flags

A `GET` is `read_only`, a `PUT` and a `DELETE` are `idempotent`, with these exceptions, which have no flag:

| Capability | Why |
|---|---|
| `create_pin`, `deprecated_create_pin` | pinning posts a notice in the channel; it is not certain that it does so only once |
| `join_thread`, `add_thread_member`, `add_group_dm_user` | the same for a thread and a group |
| `sync_guild_template` | it copies the server as it is now, which can differ the second time |
| `create_or_join_lobby` | it creates a lobby when there is none, and one can end between two calls |

## Answers

The token of a webhook or a login in an answer that gives one is told to Skein, and no message or record shows the token of a webhook address.

A list other than `list_messages` is one request. Without `limit` the driver asks for the most that Discord gives, and warns when there may be more.

## Tried live

Nothing was tried against Discord.
