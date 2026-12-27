# Driver `github`: markdown

[All groups](driver-github.md)

## Capabilities

### `markdown_render(body: dict[str, typing.Any]) -> Any`

Render a Markdown document.

`POST /markdown`

- Flags: neither
- A step that uses it is safe: no

### `markdown_render_raw(body: bytes | str | None = None) -> Any`

Render a Markdown document in raw mode.

`POST /markdown/raw`

- Flags: neither
- A step that uses it is safe: no
