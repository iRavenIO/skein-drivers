<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-graphql

The `graphql` driver for Skein sends queries and mutations to any GraphQL API.

```skein
FLOW: Look up a book

  GIVEN the book {input.id}
    AS [book]
```

```text
$ skein run flows/book.skein --input id=7 --driver graphql=fake:fakes/graphql.yaml
flows/book.skein  1 line

ok       line 3  the book {input.id}                                       0.9 s
         the title is Moby-Dick

passed   1 line in 0.9 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055041-b453
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.graphql]
use = "skein_drivers_graphql:GraphQLApi"
```

`steps/books.py` has the step. `query` only reads, and refuses a document with a mutation:

```python
from skein import Result, given

BOOK = "query Book($id: ID!) { book(id: $id) { title } }"


@given("the book {id}", drivers={"graphql": ["query"]}, outputs={"title": "required"})
def read_book(ctx, id):
    """Read the title of a book."""
    title = ctx.drivers.graphql.query(BOOK, {"id": id})["book"]["title"]
    ctx.log.info("the title is %s", title)
    return Result(0, outputs={"title": title})
```

`fakes/graphql.yaml` answers in place of the service. To ask the real one, leave out `--driver` and write the address of your service in `config/drivers/graphql.yaml`:

```yaml
answers:
  query:
    book: {title: "Moby-Dick"}
```

## Install

```console
uv add skein-drivers-graphql
```

## Settings

Write settings in `config/drivers/graphql.yaml`, or as variables such as `SKEIN_DRIVERS__GRAPHQL__TIMEOUT`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `base_url` | required | The address of the API, with its path. |
| `token` (secret) | none | The token. With `basic`: `name:password`. |
| `auth` | `bearer` | `bearer`, `basic`, `header:<name>` or `none` |
| `ca_file` | none | A file with certificates that are trusted beside the public ones. |
| `client_certificate` | none | A file with the client certificate. |
| `client_key` (secret) | none | The key of `client_certificate`, as text. Empty: the key is in that file. |
| `timeout` | 30.0 | Seconds without an answer before a request gives up. |
| `max_answer_mb` | 64 | A larger answer is refused. |
| `user_agent` | `skein-drivers-graphql/0.1.1` | The `User-Agent` header. |

The token variable is `SKEIN_DRIVERS__GRAPHQL__TOKEN`.

```yaml
# config/drivers/graphql.yaml
base_url: "https://api.example.com/graphql"
```

## Methods

| Capability | What it does |
|---|---|
| `query(document, variables=None)` | The `data` of the answer to a query. A document with a mutation is refused. Repeatable. |
| `mutate(document, variables=None)` | Runs a mutation and returns its `data`. The core never repeats it. |

## Limits

- No subscriptions, uploads or persisted queries.

## When it fails

| Message | What to do |
|---|---|
| `the document holds a mutation` | Call `mutate`. |
| `the GraphQL document cannot be used` | Correct the brackets or quotes of the document. |
| `auth bearer needs a token` | Set the token variable, or set `auth: none`. |
| `cannot connect to <host>` | Check `base_url` and the network. For a certificate of your own authority, set `ca_file`. |
| `no answer in time` | Raise `timeout`. |
| `the token holds a character no header may have` | Remove the line break or other control character from the variable. |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_graphql/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/graphql/src/skein_drivers_graphql/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/graphql/fixtures/README.md) | example answers for a fake of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/graphql/tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi` (the runtime).

## Test it

```console
uv run pytest packages/graphql -q
```

## Not finished

Nothing beyond [Limits](#limits).

## Documents

[docs/graphql.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/graphql.md) explains the driver in full. [driver-graphql](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-graphql.md) is the generated page of its capabilities and settings.
