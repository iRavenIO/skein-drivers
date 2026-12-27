# Driver `github`: other

[All groups](driver-github.md)

## Capabilities

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Send one `GET` request to any path.

- Flags: read-only
- A step that uses it is safe: yes

### `api_head(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Send one `HEAD` request to any path.

- Flags: read-only
- A step that uses it is safe: yes

### `api_put(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `PUT` request to any path.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_delete(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `DELETE` request to any path.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `POST` request to any path.

- Flags: neither
- A step that uses it is safe: no

### `api_patch(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Send one `PATCH` request to any path.

- Flags: neither
- A step that uses it is safe: no

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `graphql(query: str, variables: dict[str, typing.Any] | None = None) -> Any`

Send one GraphQL document and give the `data` of the answer. It may hold a mutation, so
the call is not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `graphql_read(query: str, variables: dict[str, typing.Any] | None = None) -> Any`

Send one GraphQL query and give the `data` of the answer. A document with a mutation is
refused.

- Flags: read-only
- A step that uses it is safe: yes
