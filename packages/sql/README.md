<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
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

This package has no database yet. It has the contract, the scripted fake and the tests that each database must pass. Each database will be a module with an extra of its name.

## Install

```console
uv add "skein-drivers-sql @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/sql"
```

## Settings

There are none yet. A database brings its own, with an optional secret `password`.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_sql/](src/skein_drivers_sql/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs only the core (`skein`).

## Test it

```console
uv run pytest packages/sql -q
```

## Not finished

- No database has a module yet. PostgreSQL, MySQL, SQLite, ClickHouse and DuckDB are planned.
- Nothing was tried with a real database server.

## Documents

[docs/sql.md](../../docs/sql.md) describes the contract. [driver-sql](../../wiki/driver-sql.md) is the generated page of its capabilities.
