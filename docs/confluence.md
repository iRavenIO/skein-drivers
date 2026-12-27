# The `confluence` driver

Package `skein-drivers-confluence`, import `skein_drivers_confluence`. Every operation of the REST API v2 of Confluence Cloud (260), and raw calls for the rest, version 1 included. The contract is made from [Atlassian's description](https://dac-static.atlassian.com/cloud/confluence/openapi-v2.v3.json); how such a driver works is in [openapi.md](openapi.md). This page holds what is special to Confluence. It was not tried against the service.

## Use it

```toml
# skein.toml
[drivers.confluence]
use = "skein_drivers_confluence:ConfluenceApi"
```

`config/drivers/confluence.yaml` has the settings of the driver:

```yaml
base_url: "https://your-site.atlassian.net"
email: "you@example.com"
```

```python
from skein import Result, given


@given(
    "the page {id}",
    drivers={"confluence": ["get_page_by_id"]},
    outputs={"title": "required", "text": "required"},
)
def read_page(ctx, id):
    """The title and the text of a page, in Confluence's storage format."""
    page = ctx.drivers.confluence.get_page_by_id(id, body_format="storage")
    return Result(0, outputs={"title": page["title"], "text": page["body"]["storage"]["value"]})
```

A search with CQL is version 1: `api_get("/wiki/rest/api/search", {"cql": "type = page"})`. A raw call gives one page.

## Settings

Those of [openapi.md](openapi.md#settings). These are different:

| Setting | Default | What it is |
|---|---|---|
| `base_url` | none | The site, without `/wiki`. With an OAuth token or a token with scopes: `https://api.atlassian.com/ex/confluence/<cloud id>` |
| `auth` | `basic` | `basic`: `email` and an API token. `bearer`: an OAuth token. `none` |
| `email` | empty | The account of the API token |

The token is the secret `token`: `SKEIN_DRIVERS__CONFLUENCE__TOKEN` ([basic auth](https://developer.atlassian.com/cloud/confluence/basic-auth-for-rest-apis/)).

## Texts

The text of a page is in the storage format, a kind of XML, or in the Atlassian Document Format. A step that has plain text escapes it and puts it into one of them, such as `<p>...</p>`.

## Change a page

`update_page` needs the next number of the version: read the page, add 1. It has the flag `idempotent`. When the first try worked and only its answer was lost, the second one gets status 409, an error of the kind `invalid_request`. A step then reads the page: when it holds the text already, the step is done. When it holds another text, somebody else changed it.

## Pages

Confluence puts the address of the next page in `_links.next`. The driver follows it and joins `results`. It asks for `page_size` entries, 250 at most. An address on another host is refused.

`list_space_permission_combinations` gives its next cursor in the field `cursor`, and the driver follows it. The ancestors of a page, database, folder, whiteboard or embed have no next page: when an answer is as long as its limit, the driver says that it may be cut short.

## Flags

`GET` is `read_only`, `PUT` and `DELETE` are `idempotent`, `POST` has no flag. Two have no flag although they are `PUT`:

| Capability | Why |
|---|---|
| `update_page_title` | It names no version, so each call may make a new one |
| `update_space_role` | It starts a task that moves people to other roles |

## Tried live

Nothing.
