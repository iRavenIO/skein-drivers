<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-sql

The `sql` contract for Skein asks a SQL database and changes it.

```skein
FLOW: Count the open orders

  THEN the orders with the state {input.state} are counted
    AS [orders]
```

```text
$ skein run flows/orders.skein --input state=open
flows/orders.skein  1 line

ok       line 3  the orders with the state {input.state} are counted       0.5 s
         2 orders are open

passed   1 line in 0.5 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055357-ff3b
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.sql]
contract = "skein_drivers_sql:Sql"
use = "fake:fakes/sql.yaml"
```

`steps/orders.py` has the step. The value goes in `params`, never into the text:

```python
from skein import Result, then


@then(
    "the orders with the state {state} are counted",
    drivers={"sql": ["query"]},
    outputs={"count": int},
)
def count(ctx, state):
    """Ask for the orders of one state."""
    found = ctx.drivers.sql.query("SELECT id FROM orders WHERE state = ?", [state])
    ctx.log.info("%d orders are %s", len(found.rows), state)
    return Result(0, outputs={"count": len(found.rows)})
```

`fakes/sql.yaml` answers in place of a database:

```yaml
answers:
  query:
    columns: [id]
    rows: [{id: 7}, {id: 9}]
    truncated: false
```

## Install

```console
uv add skein-drivers-sql
```

or `pip install skein-drivers-sql`.

## Settings

There are none yet. A database brings its own, with an optional secret `password`.

## What each call does

| Call | What it does |
|---|---|
| `query(text, params=, limit=)` | Ask with one statement. `params` are the values of its markers, a list or a dict. With a `limit` above 0 no more rows are given. It cannot change anything. |
| `rows(text, params=)` | The rows of one statement, one at a time, without loading all of them. It cannot change anything. |
| `execute(text, params=)` | Run one statement that may change something. Gives the number of rows that changed, 0 for a statement that changes no rows. |
| `execute_many(text, rows)` | Run one statement for each of the rows, in one transaction where the database has them. Gives the number of rows that changed. |

## When it fails

| What you see | What to do |
|---|---|
| `invalid_request` with `sent: False` | The text is empty, or `params` is neither a list nor a dict |
| A connection is lost after a statement went out | Nobody knows whether it was done. Look in the database before you run it again |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_sql/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/sql/src/skein_drivers_sql/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/sql/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/sql/tests/README.md) | the tests |

It needs only the core (`skein`).

## Test it

```console
uv run pytest packages/sql -q
```

## Not finished

- It was not tried with a real service.
- No database has a module: the package holds the contract, the scripted fake and the tests that a database must pass.

## Documents

[docs/sql.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/sql.md) describes the contract. [driver-sql](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-sql.md) is the generated page of its capabilities.
