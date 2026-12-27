<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-http

The `http` driver for Skein sends one request to any REST API, for a service that has no driver of its own.

```skein
FLOW: Save a note

  THEN the note {input.text} is saved
    AS [note]
```

```text
$ skein run flows/note.skein --input text="Buy bread." --driver http=fake:fakes/http.yaml
flows/note.skein  1 line

ok       line 3  the note {input.text} is saved                            0.8 s
         the note has the number 8

passed   1 line in 0.8 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055049-63a4
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.http]
use = "skein_drivers_http:HttpApi"
```

`steps/notes.py` has the step. It asks for the capability `post`, which the core never repeats:

```python
from skein import Result, then


@then("the note {text} is saved", drivers={"http": ["post"]}, outputs={"id": int})
def save_note(ctx, text):
    """Save a note."""
    note = ctx.drivers.http.post("/notes", body={"text": text})
    ctx.log.info("the note has the number %d", note["id"])
    return Result(0, outputs={"id": note["id"]})
```

`fakes/http.yaml` answers in place of the service. To ask the real one, leave out `--driver` and write the address of your service in `config/drivers/http.yaml`:

```yaml
answers:
  post: {id: 8, text: "Buy bread."}
```

## Install

```console
uv add skein-drivers-http
```

## Settings

Write settings in `config/drivers/http.yaml`, or as variables such as `SKEIN_DRIVERS__HTTP__TIMEOUT`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `base_url` | required | The address of the API. The path of a call comes after it. |
| `token` (secret) | none | The token. With `basic`: `name:password`. |
| `auth` | `bearer` | `bearer`, `basic`, `header:<name>` or `none` |
| `ca_file` | none | A file with certificates that are trusted beside the public ones. |
| `client_certificate` | none | A file with the client certificate. |
| `client_key` (secret) | none | The key of `client_certificate`, as text. Empty: the key is in that file. |
| `timeout` | 30.0 | Seconds without an answer before a request gives up. |
| `max_answer_mb` | 64 | A larger answer is refused. |
| `user_agent` | `skein-drivers-http/0.1.1` | The `User-Agent` header. |
| `allowed_hosts` | `[]` | Other hosts that may be asked, as `name` or `name:port`. They never get the token. |

The token variable is `SKEIN_DRIVERS__HTTP__TOKEN`.

```yaml
# config/drivers/http.yaml
base_url: "https://api.example.com/v1"
```

## Methods

Every method takes `path`, `params`, `headers` and `full`. `put`, `post`, `patch` and `delete` also take `body`.

| Capability | What it does |
|---|---|
| `get(path)` | Reads what is at an address. Repeatable. |
| `head(path)` | The status and the headers. Repeatable. |
| `put(path, body=...)` | Puts data in place of what is there. |
| `post(path, body=...)` | Sends data. |
| `patch(path, body=...)` | Changes a part. |
| `delete(path)` | Deletes what is there. |

The core never repeats `put`, `delete`, `post` or `patch`.

## Limits

- One call is one request: it does not follow pages.

## When it fails

| Message | What to do |
|---|---|
| `auth bearer needs a token` | Set the token variable, or set `auth: none`. |
| `cannot connect to <host>` | Check `base_url` and the network. For a certificate of your own authority, set `ca_file`. |
| `no answer in time` | Raise `timeout`. |
| `the token holds a character no header may have` | Remove the line break or other control character from the variable. |
| `is neither the host of base_url nor one of allowed_hosts` | Add the host to `allowed_hosts`. |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_http/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/http/src/skein_drivers_http/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/http/fixtures/README.md) | example answers for a fake of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/http/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` (the runtime) and `httpx2`.

## Test it

```console
uv run pytest packages/http -q
```

## Not finished

- A body is always sent as JSON. There are no forms and no file uploads.

## Documents

[docs/http.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/http.md) explains the driver in full. [driver-http](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-http.md) is the generated page of its capabilities and settings.
