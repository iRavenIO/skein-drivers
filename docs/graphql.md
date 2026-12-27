# The `graphql` driver

Package `skein-drivers-graphql`, import `skein_drivers_graphql`. Queries and mutations of any GraphQL API over HTTP.

## Use it

```toml
# skein.toml
[drivers.graphql]
use = "skein_drivers_graphql:GraphQLApi"
```

```yaml
# config/drivers/graphql.yaml
base_url: https://api.example.com/graphql
```

The token comes from the environment: `SKEIN_DRIVERS__GRAPHQL__TOKEN`.

```python
from skein import Result, given

BOOK = "query Book($id: ID!) { book(id: $id) { title } }"


@given("the book {id}", drivers={"graphql": ["query"]}, outputs={"title": str})
def book(ctx, id):
    """The title of a book."""
    found = ctx.drivers.graphql.query(BOOK, {"id": id})
    return Result(0, outputs={"title": found["book"]["title"]})
```

Give values in `variables`, never by putting text into the document.

## Capabilities

| Capability | Flag | What it does |
|---|---|---|
| `query(document, variables)` | `read_only` | gives the `data` of the answer |
| `mutate(document, variables)` | none | runs a mutation and gives the `data` of the answer |

The core may repeat a query, and never a mutation. The driver therefore reads the document before the call, in a fake too, and refuses with `invalid_request`:

- a document with a mutation in `query`, also when it holds queries as well;
- a document with a subscription;
- a document without an operation, with a bracket or a text that is not closed, or that begins with something else. The service checks everything else.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the GraphQL API, with its path, or `unix:///path/to/socket` | none, needed |
| `token` | A secret, from the environment. With `basic`: `name:password` | none; needed unless `auth` is `none` |
| `auth` | `bearer`, `basic`, `header:<name>` (the token in that header) or `none` | `bearer` |
| `timeout` | Seconds without an answer before a request gives up | 30 |
| `user_agent` | The name the service sees | `skein-drivers-graphql/<version>` |
| `ca_file`, `client_certificate`, `client_key` | A certificate authority of your own, and a client certificate ([openapi.md](openapi.md#certificates-and-sockets)) | none |

For a service without a token, say `auth: none`. With any other `auth` and no token, the step stops before a request.

## Errors

A GraphQL API often answers with status 200 and a list of `errors`. That is a `DriverError` here. Its `data` has `status`, `errors`, and `data` when the service answered a part. After a mutation, that part may have been done.

GraphQL has no standard for the kind of an error. The driver takes it from `extensions.code` or `type` of the first error that has a known one:

| Code | Kind |
|---|---|
| `UNAUTHENTICATED`, `UNAUTHORIZED`, `FORBIDDEN`, `INSUFFICIENT_SCOPES` | `auth` |
| `RATE_LIMITED`, `RATELIMITED`, `RATE_LIMIT`, `THROTTLED` | `rate_limit` |
| `NOT_FOUND` | `not_found` |
| `TIMEOUT` | `timeout` |
| `INTERNAL_SERVER_ERROR`, `SERVICE_UNAVAILABLE` | `unavailable` |
| anything else | `invalid_request` |

A document that the driver refuses is `invalid_request` with `sent: False`: nothing went out. An answer that is not GraphQL is `unavailable`. Any other status, and a connection that fails, are the errors of the generated drivers: [openapi.md · Errors](openapi.md#errors).

## Tests

The driver was tested against a server on this machine, not against a real service. A step's test uses the fake: `fake(GraphQL, answers={"query": {"book": {"title": "Moby-Dick"}}})`.
