# Driver `github`: gitignore

[All groups](driver-github.md)

## Capabilities

### `gitignore_get_all_templates() -> Any`

Get all gitignore templates.

`GET /gitignore/templates`

- Flags: read-only
- A step that uses it is safe: yes

### `gitignore_get_template(name: str) -> Any`

Get a gitignore template.

`GET /gitignore/templates/{name}`

- Flags: read-only
- A step that uses it is safe: yes
