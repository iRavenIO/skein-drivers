<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add "skein-drivers-graphql @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/graphql"
```

## Settings

```yaml
# config/drivers/graphql.yaml
base_url: "https://api.example.com/graphql"
```

`base_url` is the address of the API, with its path. The token comes from the environment: `SKEIN_DRIVERS__GRAPHQL__TOKEN`. For a service without a token, set `auth` to `none`. All settings: [the table](../../docs/graphql.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_graphql/](src/skein_drivers_graphql/README.md) | the code |
| [fixtures/](fixtures/README.md) | example answers for a fake of the driver |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) and `skein-drivers-openapi` (the runtime).

## Test it

```console
uv run pytest packages/graphql -q
```

## Not finished

- Subscriptions, uploads and persisted queries are not there.

## Documents

[docs/graphql.md](../../docs/graphql.md) explains the driver in full. [driver-graphql](../../wiki/driver-graphql.md) is the generated page of its capabilities and settings.
