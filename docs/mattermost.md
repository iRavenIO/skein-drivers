# The `mattermost` driver

Package `skein-drivers-mattermost`, import `skein_drivers_mattermost`. It posts and reads messages on a Mattermost server, uploads files, and has a raw call for the rest.

The contract is written by hand. Mattermost puts its API reference under [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/), which forbids commercial use, so no copy is in this repository and nothing is generated. The requests, pages and errors are those of [openapi.md](openapi.md).

## Use it

```toml
# skein.toml
[drivers.mattermost]
use = "skein_drivers_mattermost:MattermostApi"
```

```yaml
# config/drivers/mattermost.yaml
base_url: https://chat.example.com
```

The token of a bot, or a [personal access token](https://docs.mattermost.com/developers/integrate/reference/personal-access-token), comes from the environment: `SKEIN_DRIVERS__MATTERMOST__TOKEN`. It is sent as `bearer`.

```python
from skein import Result, then


@then(
    "{text} is posted to the channel {channel}",
    drivers={"mattermost": ["create_post"]},
)
def post(ctx, text, channel):
    """Post a message to a channel, given as its id."""
    ctx.drivers.mattermost.create_post(channel, text)
    return Result(0)
```

For a test, `use = "skein_drivers_mattermost:ScriptedMattermost"` answers from `packages/mattermost/fixtures/` without a request.

## Capabilities

| Capability | Flag | What it does |
|---|---|---|
| `create_post` | none | a message, or a reply with `root_id` |
| `get_posts_for_channel` | `read_only` | the posts of a channel, all pages |
| `get_post_thread` | `read_only` | a post and its replies |
| `get_channel_by_name` | `read_only` | the id of a channel |
| `get_user_by_email` | `read_only` | a person |
| `upload_file` | none | a file for a post |

`upload_file` takes a path in `file`, or a text in `content` with a `filename`. It sends the file as the body of the request. A step that gets a path from outside can send any file that the run can read.

## Pages

`page` starts at 0, with `per_page` of at most 200. The driver reads all pages of `get_posts_for_channel` and joins both the list `order` and the object `posts`. With `page` or `since` a call is one request. `max_pages` ends it before.

## Nobody is called by accident

`@all`, `@channel` and `@here` call many people, and a text from outside can hold them. So the driver puts a space of no width after the `@` in `create_post` and in the body of a raw `POST`, `PUT` or `PATCH`. The text looks the same. To call people, set `mentions: true`.

## Raw calls

A raw path has `/api/v4` in it. `api_get` and `api_head` are `read_only`, `api_put` and `api_delete` are `idempotent`, `api_post` and `api_patch` have no flag.

## Answers

A new token or client secret in the answer of a raw call is told to Skein, so records hide it. The `id` of an incoming webhook is its secret: it is hidden too, and a call to `/hooks/<id>` is sent without your token. `upload_file` reads the file while it sends it. `get_post_thread` and a call with `since` warn when posts are left out.

## Tried live

Nothing was tried against a server.
