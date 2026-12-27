# Driver `sql`

Ask a SQL database, and change it. The SQL text is the user's, so the dialect is that of
the database, and the driver never rewrites it.

Package `skein-drivers-sql` · interface 1

## Capabilities

### `query(text: 'str', params: 'Any' = None, limit: 'int' = 0) -> 'Table'`

Ask with one statement. `params` are the values of its markers, a list or a dict.
With a `limit` above 0 no more rows are given. It cannot change anything.

- Flags: read-only
- A step that uses it is safe: yes

### `rows(text: 'str', params: 'Any' = None) -> 'Iterable[dict[str, Any]]'`

The rows of one statement, one at a time, without loading all of them. It cannot
change anything.

- Flags: read-only
- A step that uses it is safe: yes

### `execute(text: 'str', params: 'Any' = None) -> 'int'`

Run one statement that may change something. Gives the number of rows that changed,
0 for a statement that changes no rows.

- Flags: neither
- A step that uses it is safe: no

### `execute_many(text: 'str', rows: 'list[Any]') -> 'int'`

Run one statement for each of the rows, in one transaction where the database has
them. Gives the number of rows that changed.

- Flags: neither
- A step that uses it is safe: no

## Implementations

None in this package.

## Example fake script

```yaml
# A fake script for the Sql contract: scripted answers, no database.
answers:
  query:
    columns: [id, name]
    rows:
      - {id: 1, name: Ada}
      - {id: 2, name: Grace}
    truncated: false
  rows:
    - {id: 1, name: Ada}
    - {id: 2, name: Grace}
  execute: 1
  execute_many: 2
samples:
  execute_many: {rows: [[1, Ada]]}
```
