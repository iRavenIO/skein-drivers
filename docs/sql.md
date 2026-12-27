# The contract `Sql`

The package `skein-drivers-sql` holds what every SQL database driver does. It has no database yet: each one will be a module with an extra of the same name. The SQL text is yours, so the dialect is that of your database. The driver never rewrites it.

## Capabilities

| Capability | Flag | Gives |
|---|---|---|
| `query(text, params=None, limit=0)` | `read_only` | `columns`, `rows` as a list of dicts, and `truncated` when `limit` cut it |
| `rows(text, params=None)` | `read_only` | one row at a time, without loading all of them |
| `execute(text, params=None)` | none | the number of rows that changed; 0 for a statement such as `CREATE TABLE` |
| `execute_many(text, rows)` | none | the same for many rows, in one transaction where the database has them |

- `query` and `rows` cannot change anything. The database makes sure of it where it can.
- One call runs one statement. A second statement is refused.
- Loop over `rows`. It gives no list, so do not ask for its length.

## Values

Put values in `params`, never into the text. A marker has the form of the database's own client, such as `?`, `%s` or `:name`. The page of each database says which.

A table or a column cannot be a parameter. When a step takes such a name from outside, check it against a list:

```python
TABLES = {"orders", "invoices"}
if table not in TABLES:
    return Result(1, message=f"unknown table {table!r}")
found = ctx.drivers.sql.query(f"SELECT * FROM {table} WHERE id = ?", [number])
```

A value that JSON does not have comes back by one rule for all databases:

| Value | Comes back as |
|---|---|
| date, time, date and time | text in ISO 8601 |
| span of time | ISO 8601, in days and seconds, such as `P1DT30S` |
| decimal | text |
| bytes | base64 |
| UUID | text |
| whole number | a whole number, exact |
| `NaN` and the infinities | the texts `NaN`, `Infinity`, `-Infinity` |

Two columns with the same name are an error. Give one another name with `AS`.

## Errors and repeats

- An empty text, or `params` that are neither a list nor a dict, is `invalid_request` with `sent: False`.
- After a statement was sent, a lost connection has no `sent: False`, also when it breaks at the `COMMIT`. Nobody knows whether it was done.
- The driver never tries again by itself. The core does.
- The call record has the text without the values, and the number of rows (`rows` in `extra`; `rows` calls have no number). A text with values written into it is recorded as it is, and an error message of a database can name a value.

## Tests of an implementation

`skein_drivers_sql.testing.sql_contract` gives the suite. It needs `pytest`.

```python
TestScripted = sql_contract(scripted=lambda: cast(Sql, fake(Sql, from_yaml=FIXTURE)))
TestMine = sql_contract(make=database)  # database(folder) -> Database(driver, Statements(...))
```

`Statements` holds the statements in the dialect of the database; `refused`, `two` and `makes` must not be empty. A `Database` also says how to lose the connection after a statement and at the commit, or why that cannot be done; the skipped test shows the reason. An implementation uses `refuse`, `column_names`, `table` and `plain` of the package, so the rules above are written once.

Its own tests add what the suite cannot make for every database: a lost connection before the statement, and the ways to log in.
