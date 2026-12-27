# The `notion` driver

Package `skein-drivers-notion`, import `skein_drivers_notion`. 67 of the 70 operations in Notion's description of its API, and a raw call for the rest. `create_a_token`, `revoke_token` and `introspect_token` are left out: they need the client id and secret of an OAuth app, which this driver does not have, and their answers hold tokens. The contract is made from [that description](https://developers.notion.com/openapi.json); how such a driver works is in [openapi.md](openapi.md). This page holds what is special to Notion. It was not tried against the service.

## Use it

```toml
# skein.toml
[drivers.notion]
use = "skein_drivers_notion:NotionApi"
```

```python
from skein import Result, given


@given(
    "the page {id}",
    drivers={"notion": ["retrieve_page_markdown"]},
    outputs={"text": "required"},
)
def read_page(ctx, id):
    """A page as Markdown."""
    return Result(0, outputs={"text": ctx.drivers.notion.retrieve_page_markdown(id)["markdown"]})
```

## Settings

Those of [openapi.md](openapi.md#settings). These are different:

| Setting | Default | What it is |
|---|---|---|
| `base_url` | `https://api.notion.com` | The API |
| `api_version` | `2026-12-01` | A date. Sent in the header `Notion-Version` with every request |

The token of an integration is the secret `token`: `SKEIN_DRIVERS__NOTION__TOKEN`. Share a page with the integration, or Notion answers 404 (`not_found`).

## Pages

A list read with `GET` sends `next_cursor` back in `start_cursor`, until `has_more` is false. It asks for `page_size` entries, 100 at most. A list read with `POST`, such as `post_search` and `post_database_query`, is one page for each call.

## Flags

`GET` is `read_only`, `DELETE` is `idempotent`, `POST` and `PATCH` have no flag. So a search and the query of a data source have none although they only read, and a dry run skips them.

Notion takes no key against doing a thing twice: its description names the error `idempotency_key_reused`, but no operation has a header or a field for a key.

## Tried live

Nothing.
