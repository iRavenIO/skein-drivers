# The `linear` driver

Package `skein-drivers-linear`, import `skein_drivers_linear`. It reads, opens and changes the issues of [Linear](https://linear.app/developers/graphql), and comments on them. Two GraphQL capabilities reach everything else. Settings, pages and errors that are not named here are those of [openapi.md](openapi.md).

The contract is written by hand, because Linear has only GraphQL and the generator reads OpenAPI. There is no `api_get` or `api_post`: Linear has one address.

## Use it

```toml
# skein.toml
[drivers.linear]
use = "skein_drivers_linear:LinearApi"
```

The key comes from the environment: `SKEIN_DRIVERS__LINEAR__TOKEN`.

For a test, `use = "skein_drivers_linear:ScriptedLinear"` answers from `packages/linear/fixtures/` without a request.

## Settings

Those of [openapi.md](openapi.md#settings). These are different:

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the API | `https://api.linear.app` |
| `token` | A personal API key, or an OAuth token; a secret | none, needed |
| `auth` | `header:Authorization` sends a key as it is. `bearer` is for an OAuth token | `header:Authorization` |
| `page_size` | Issues of one page | 50 |

## The capabilities

| Capability | What it does | Flag |
|---|---|---|
| `issue(id)` | one issue, by id or identifier such as `ENG-123` | `read_only` |
| `issues(filter, limit)` | the issues that match Linear's `IssueFilter` | `read_only` |
| `create_issue(team, title, ...)` | open an issue | none |
| `update_issue(id, changes)` | change the fields of `IssueUpdateInput`, such as `stateId` | none |
| `create_comment(issue, body)` | post a comment in Markdown | none |
| `graphql_read(query, variables)` | a document that only reads | `read_only` |
| `graphql(query, variables)` | any document | none |

- `team` is the key of a team, such as `ENG`, or its id. For a key, the driver first asks Linear for the id.
- `graphql_read` refuses a document with a mutation before anything is sent, in the fake too. More in [openapi.md](openapi.md#graphql).
- `issues` follows the pages up to `max_pages`, of 250 issues at most each. With `limit` it stops as soon as it has enough.
- A line with `ONCE` sends an id of its own to `create_issue` and `create_comment`, a UUID made from the key of the line. Linear should refuse a second one with the same id; this was not tried with the real service.
- `create_issue`, `update_issue` and `create_comment` give the issue or the comment. An answer with `success: false` is an error.

## Errors

Linear reports errors in `errors`, with status 200 or 400.

| What Linear says | Kind |
|---|---|
| the message begins with `Entity not found` | `not_found` |
| `AUTHENTICATION_ERROR`, `FORBIDDEN` | `auth` |
| `RATELIMITED` | `rate_limit`, with the wait from the reset header |
| anything else | `invalid_request`, or the kind of the status |

`data` holds the status, the errors, and the part of the answer that Linear could give.

## The schema

The tests check every document of the driver against Linear's own [schema](../packages/linear/tests/data/README.md). A field that Linear renames then fails a test, not a run.

## Tried live

Nothing was tried with a real key. The [live tests](../packages/linear/tests/test_live.py) were not run.
