# Driver `gitlab`: Data management

[All groups](driver-gitlab.md)

## Capabilities

### `get_admin_data_management_by_record_identifier(model_name: str, record_identifier: int | str) -> Any`

Retrieve information about a model record.

`GET /api/v4/admin/data_management/{model_name}/{record_identifier}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_data_management_by_model_name_by_record_identifier_checksum(model_name: str, record_identifier: int) -> Any`

Recalculate the checksum of a model record.

`PUT /api/v4/admin/data_management/{model_name}/{record_identifier}/checksum`

- Flags: idempotent
- A step that uses it is safe: yes

### `get_admin_data_management_by_model_name(model_name: str, page: int | None = None, per_page: int | None = None, identifiers: list[int] | list[str] | None = None, checksum_state: str | None = None, cursor: str | None = None, sort: str | None = None) -> Any`

Retrieve model information.

`GET /api/v4/admin/data_management/{model_name}`

- Flags: read-only
- A step that uses it is safe: yes

### `put_admin_data_management_by_model_name_checksum(model_name: str, body: dict[str, typing.Any] | None = None) -> Any`

Recalculate checksums for model records.

`PUT /api/v4/admin/data_management/{model_name}/checksum`

- Flags: idempotent
- A step that uses it is safe: yes
