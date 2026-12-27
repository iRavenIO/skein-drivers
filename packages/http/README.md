<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add "skein-drivers-http @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/http"
```

## Settings

```yaml
# config/drivers/http.yaml
base_url: "https://api.example.com/v1"
```

`base_url` is the address of the API; the path of a call comes after it. The token comes from the environment: `SKEIN_DRIVERS__HTTP__TOKEN`. For a service without a token, set `auth` to `none`. All settings: [the table](../../docs/http.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_http/](src/skein_drivers_http/README.md) | the code |
| [fixtures/](fixtures/README.md) | example answers for a fake of the driver |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` (the runtime) and `httpx2`.

## Test it

```console
uv run pytest packages/http -q
```

## Not finished

- A body is always sent as JSON. There are no forms and no files.

## Documents

[docs/http.md](../../docs/http.md) explains the driver in full. [driver-http](../../wiki/driver-http.md) is the generated page of its capabilities and settings.
