# The `http` driver

Package `skein-drivers-http`, import `skein_drivers_http`. One request to any REST API, with a capability for each HTTP method. Use it for a service that has no driver of its own. For a service with an OpenAPI description, make a driver from it instead ([openapi.md](openapi.md)).

## Use it

```toml
# skein.toml
[drivers.http]
use = "skein_drivers_http:HttpApi"
```

```yaml
# config/drivers/http.yaml
base_url: https://api.example.com/v1
```

The token comes from the environment: `SKEIN_DRIVERS__HTTP__TOKEN`. A step declares the methods it needs:

```python
from skein import Result, then


@then("the note {text} is saved", drivers={"http": ["post"]}, outputs={"id": int})
def save_note(ctx, text):
    """Save a note."""
    note = ctx.drivers.http.post("/notes", body={"text": text})
    return Result(0, outputs={"id": note["id"]})
```

## Capabilities

| Capability | Flag | What the core may do |
|---|---|---|
| `get(path, params, headers, full)`, `head(path, params, headers, full)` | `read_only` | try again, and run in a dry run |
| `put(path, params, body, headers, full)`, `delete(path, params, body, headers, full)` | `idempotent` | try again |
| `post(path, params, body, headers, full)`, `patch(path, params, body, headers, full)` | none | nothing: the call is made once |

- `path` is a path below `base_url`, such as `/notes/7`. It can also be a whole address, such as a link in an earlier answer.
- `params` is the query. A parameter that is `None` is not sent. The query of a whole address stays, and `params` come after it.
- `body` is data and is sent as JSON.
- `headers` go with this request only ([below](#headers-for-one-request)).
- With `full=True` the answer has the status and the headers too ([below](#the-whole-answer)).
- The answer is data: JSON as it is, a text as `str`, anything else as `bytes`, and `None` when the service sends nothing. `head` gives `{"status": …, "headers": {…}}`.
- A call is one request. It does not follow the pages of a list.

In Python code outside a step, `driver.api("GET", "/path")` picks the capability.

## Headers for one request

```python
http.post("/notes", body={"text": "Buy bread."}, headers={"Prefer": "return=minimal"})
```

- A header takes the place of one that the driver sends itself, such as `User-Agent` or `Content-Type`. Capitals make no difference. The body stays JSON, whatever `Content-Type` says; `application/merge-patch+json` is a use of it.
- A header that is `None` is not sent.
- **The header with the token stays the driver's**: `Authorization`, or the one that `auth: header:<name>` names. `Host`, `Connection`, `Content-Length` and `Transfer-Encoding` stay its own too. A step that gives one of them gets an `invalid_request`, and nothing is sent. The same goes for a name or a value that no header may have.
- A redirect to another host leaves the headers of the step behind, like the token.
- Never put a secret in a header here. A secret belongs in the setting `token`.

## The whole answer

```python
answer = http.post("/notes", body={"text": "Buy bread."}, full=True)
answer["status"]                      # 201
answer["headers"]["content-type"]     # application/json
answer["body"]                        # {"id": 8}
```

- The names of the headers are in small letters. A header that came twice is one text with a comma between the values.
- `body` is what the call gives without `full`. For `head` it is `None`.
- A status of 400 or more is an error with `full` too; the status is then in `error.data["status"]`.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the service, or `unix:///path/to/socket` | none, needed |
| `token` | A secret, from the environment. With `basic`: `name:password` | none; needed unless `auth` is `none` |
| `auth` | `bearer`, `basic`, `header:<name>` (the token in that header) or `none` | `bearer` |
| `timeout` | Seconds without an answer before a request gives up | 30 |
| `user_agent` | The name the service sees | `skein-drivers-http/<version>` |
| `allowed_hosts` | More hosts that may be asked. Not with a socket | empty: the host of `base_url` only |
| `ca_file`, `client_certificate`, `client_key` | A certificate authority of your own, and a client certificate ([openapi.md](openapi.md#certificates-and-sockets)) | none |

For a service without a token, say `auth: none`. With any other `auth` and no token, the step stops before a request.

## Hosts

A request goes to the host of `base_url`, with the same scheme and port, or to a host in `allowed_hosts`:

```yaml
allowed_hosts: [files.example.com, "localhost:8080"]
```

- An entry is a whole host name, with a port when it is not 80 or 443. There are no patterns, and `example.com` does not allow `api.example.com`.
- A request to any other host is refused before it is sent. The error has `sent: False` in its data.
- The target of a redirect is checked the same way. `get` and `head` follow up to five redirects; the other methods follow none.
- **The token goes to the host of `base_url` only.** For a second service with a token, make a second binding.

## Errors

The kinds and the data are those of the generated drivers: [openapi.md · Errors](openapi.md#errors). An address or a header that is refused is `invalid_request`, with `sent: False`.

## Tests

The driver was tested against a server on this machine, not against a real service. A step's test uses the fake: `fake(Http, answers={"post": {"id": 8}})`. The fake gives the answer as it is written, so a step that says `full=True` needs the whole one: `{"post": {"status": 201, "headers": {}, "body": {"id": 8}}}`.
