# The `youtrack` driver

Package `skein-drivers-youtrack`, import `skein_drivers_youtrack`. Issues, comments, commands and articles of JetBrains YouTrack, in the cloud or on one's own server, and raw calls for the rest. It was not tried against the service.

**Ask for `fields`.** YouTrack gives only `id` and `$type` of a thing unless the argument `fields` names more, such as `idReadable,summary,description`.

## Why written by hand

JetBrains publishes an OpenAPI description of the API. It names the "YouTrack license", the agreement for the product, which gives no right to pass the file on. So no copy stands in `vendor/`, and the seven capabilities are written by hand from the [reference](https://www.jetbrains.com/help/youtrack/devportal/youtrack-rest-api.html). They have the names that the generator would give. The runtime of [openapi.md](openapi.md) does the requests, pages and errors.

## Use it

```toml
# skein.toml
[drivers.youtrack]
use = "skein_drivers_youtrack:YouTrackApi"
```

`config/drivers/youtrack.yaml` has the settings of the driver:

```yaml
base_url: "https://example.youtrack.cloud"
```

```python
from skein import Result, given


@given(
    "the issues matching {query}",
    drivers={"youtrack": ["get_issues"]},
    outputs={"titles": list},
)
def issues_matching(ctx, query):
    """The titles of the issues that a query finds."""
    found = ctx.drivers.youtrack.get_issues(query, fields="summary")
    return Result(0, outputs={"titles": [issue["summary"] for issue in found]})
```

## Capabilities

| Capability | Flag | What it does |
|---|---|---|
| `get_issues` | `read_only` | The issues that match `query` |
| `get_issues_by_id` | `read_only` | One issue |
| `get_issues_comments` | `read_only` | The comments of an issue |
| `post_issues` | none | Opens an issue |
| `post_issues_comments` | none | Comments on an issue |
| `post_commands` | none | Runs a command, such as `State Fixed` |
| `get_articles` | `read_only` | The articles of the knowledge base |
| `api_get`, `api_head` | `read_only` | Reads a path |
| `api_post` | none | Creates or changes: YouTrack changes with `POST` |
| `api_delete` | `idempotent` | Deletes |

## Settings

Those of [openapi.md](openapi.md#settings). `base_url` has no default. It is the address of the installation without `/api`, such as `https://example.youtrack.cloud`; an older one in the cloud ends in `/youtrack`. A path of a raw call starts with `/api`. The secret `token` is a [permanent token](https://www.jetbrains.com/help/youtrack/devportal/Manage-Permanent-Token.html): `SKEIN_DRIVERS__YOUTRACK__TOKEN`.

## Pages

A list is asked with `$top` (the setting `page_size`) and `$skip`, until a page is empty or shorter than the first. With the argument `top` or `skip`, a call gives one page.

## Tried live

Nothing.
