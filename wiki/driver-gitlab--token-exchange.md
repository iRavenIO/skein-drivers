# Driver `gitlab`: Token exchange

[All groups](driver-gitlab.md)

## Capabilities

### `post_token_exchange(body: dict[str, typing.Any] | None = None) -> Any`

Issue a short-lived JWT for a single modular-service audience.

`POST /api/v4/token_exchange`

- Flags: neither
- A step that uses it is safe: no
