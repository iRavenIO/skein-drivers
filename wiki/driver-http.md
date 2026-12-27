# Driver `http`

Send one request to any REST API.

Package `skein-drivers-http` · interface 1

## How to use

```toml
# skein.toml
[drivers.http]
use = "skein_drivers_http:HttpApi"
```

```yaml
# config/drivers/http.yaml
base_url: https://api.example.com/v1
```

The token comes from the environment: `SKEIN_DRIVERS__HTTP__TOKEN`. Addresses, hosts and errors: [docs/http.md](../docs/http.md).

## About

`headers` go with this request only. With `full` the answer is
`{"status": …, "headers": {…}, "body": …}`, and without it the body alone.

## Capabilities

### `get(path: str, params: dict[str, typing.Any] | None = None, headers: dict[str, str] | None = None, full: bool = False) -> Any`

Read what is at an address: a path below `base_url`, or a whole address.

- Flags: read-only
- A step that uses it is safe: yes

### `head(path: str, params: dict[str, typing.Any] | None = None, headers: dict[str, str] | None = None, full: bool = False) -> Any`

The status and the headers of an address: `{"status": …, "headers": {…}}`. With
`full` there is a `body` too, which is always None.

- Flags: read-only
- A step that uses it is safe: yes

### `put(path: str, params: dict[str, typing.Any] | None = None, body: Any = None, headers: dict[str, str] | None = None, full: bool = False) -> Any`

Put data at an address, in place of what is there. `body` is sent as JSON.

- Flags: idempotent
- A step that uses it is safe: yes

### `delete(path: str, params: dict[str, typing.Any] | None = None, body: Any = None, headers: dict[str, str] | None = None, full: bool = False) -> Any`

Delete what is at an address.

- Flags: idempotent
- A step that uses it is safe: yes

### `post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None, headers: dict[str, str] | None = None, full: bool = False) -> Any`

Send data to an address. Sending it twice can do the thing twice.

- Flags: neither
- A step that uses it is safe: no

### `patch(path: str, params: dict[str, typing.Any] | None = None, body: Any = None, headers: dict[str, str] | None = None, full: bool = False) -> Any`

Change a part of what is at an address.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `HttpApi`

Calls a REST API.

```toml
[drivers.http]
use = "skein_drivers_http.driver:HttpApi"
```

Install: `uv add "skein-drivers-http @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/http"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the service, for example https://api.example.com. | `base_url` | `SKEIN_DRIVERS__HTTP__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__HTTP__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__HTTP__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__HTTP__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__HTTP__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__HTTP__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__HTTP__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__HTTP__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-http/0.1.1" | no | The name the service sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__HTTP__USER_AGENT` |
| `allowed_hosts` | list[str] | [] | no | Hosts that may be asked beside the one of base_url, as name or name:port. They never get the token. | `allowed_hosts` | `SKEIN_DRIVERS__HTTP__ALLOWED_HOSTS` |

## Example fake script

```yaml
# A fake script for the Http contract: scripted answers, no network.
answers:
  get:
    $sequence:
      - {id: 7, text: "Bring the book back."}
      - []
  head:
    status: 200
    headers: {content-type: application/json}
  put: {id: 7, text: "Bring both books back."}
  delete: null
  post: {id: 8, text: "Buy bread."}
  patch: {id: 7, text: "Bring the book back today."}
```
