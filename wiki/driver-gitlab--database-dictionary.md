# Driver `gitlab`: Database dictionary

[All groups](driver-gitlab.md)

## Capabilities

### `get_databases_dictionary_tables(database_name: str, table_size: str | None = None) -> Any`

List dictionary tables.

`GET /api/v4/databases/{database_name}/dictionary/tables`

- Flags: read-only
- A step that uses it is safe: yes

### `get_admin_databases_dictionary_tables_by_table_name(database_name: str, table_name: str) -> Any`

Retrieve dictionary details.

`GET /api/v4/admin/databases/{database_name}/dictionary/tables/{table_name}`

- Flags: read-only
- A step that uses it is safe: yes
