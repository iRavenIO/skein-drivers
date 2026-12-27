<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-argo-cd

The `argo_cd` driver for Skein calls an Argo CD server: applications, their sync, projects, clusters and repositories.

```skein
FLOW: Ask whether the service answers

  GIVEN the service answers
    AS [service]
```

```text
$ skein run flows/ask.skein --driver argo_cd=fake:fakes/argocd.yaml
flows/ask.skein  1 line

ok       line 3  the service answers                                       0.9 s
         the status is 200

passed   1 line in 0.9 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054756-8562
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.argo_cd]
use = "skein_drivers_argo_cd:ArgoCdApi"
```

`steps/ask.py` has the step. It uses the raw call `api_head`, which every driver of this kind has:

```python
from skein import Result, given


@given(
    "the service answers",
    drivers={"argo_cd": ["api_head"]},
    outputs={"status": int},
)
def ask(ctx):
    """Send one request that changes nothing."""
    status = ctx.drivers.argo_cd.api_head("/")["status"]
    ctx.log.info("the status is %d", status)
    return Result(0, outputs={"status": status})
```

`fakes/argocd.yaml` answers in place of the service. To ask the real one, leave out `--driver`:

```yaml
answers:
  api_head: {status: 200, headers: {}}
```

## Install

```console
uv add skein-drivers-argo-cd
```

or `pip install skein-drivers-argo-cd`.

## Settings

The token comes from the environment: `SKEIN_DRIVERS__ARGO_CD__TOKEN`. `base_url` has no default.

For a test, `use = "skein_drivers_argo_cd:ScriptedArgoCd"` answers without the service.

A setting goes in `config/drivers/argo_cd.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of Argo CD, such as https://argocd.example.com | none, needed |
| `token` | Secret. The token. With `auth: basic`: `name:password` | none |
| `auth` | `bearer`, `basic`, `header:<name>` or `none` | `bearer` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-openapi/<version>` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |

## What each call does

There is one capability for each operation of the description: 103 of them, 53 of which are `GET`. A capability is named after its operation and takes its parameters. [The generated page](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-argo_cd.md) lists them all.

These have a recorded answer in the fake:

| Capability | What it does |
|---|---|
| `application_service_get` | Get returns an application by name. |
| `application_service_list` | List returns list of applications. |
| `application_service_sync` | Sync syncs an application to its target state. |

The raw calls reach any path below `base_url`:

| Call | What it does |
|---|---|
| `api_get(path, params=)` | Send one `GET` request to any path. |
| `api_head(path, params=)` | Send one `HEAD` request to any path. |
| `api_put(path, params=, body=)` | Send one `PUT` request to any path. |
| `api_delete(path, params=, body=)` | Send one `DELETE` request to any path. |
| `api_post(path, params=, body=)` | Send one `POST` request to any path. |
| `api_patch(path, params=, body=)` | Send one `PATCH` request to any path. |
| `api_download(path, to, query=, sha256=)` | Save what `api_get` would read into the file `to`, and give its `path`, `size` and `sha256`. A relative `to` stays in the project's folder. |

## When it fails

| What you see | What to do |
|---|---|
| `auth`, and a web page came back | A proxy in front of Argo CD shows its sign-in. Give a `base_url` that reaches the API |
| 403 for an application that does not exist | Argo CD answers so when the token may not list all |
| The step stops before any request and asks for a token | No token is set. Set the environment variable, or `auth: none` where the service needs none |
| `auth` (401 or 403) | The token is wrong or has no right to do this |
| `not_found` (404) | The thing is not there, or the token may not see it |
| `rate_limit` (429) | Wait. The error carries the wait that the service asks for |
| `unavailable` (5xx, or no connection) | Check `base_url` and the service. For a certificate of your own authority, set `ca_file` |
| `timeout` | Raise `timeout` |
| An answer is refused as too large | Raise `max_answer_mb`, or save the file with `api_download` |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_argo_cd/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/argo_cd/src/skein_drivers_argo_cd/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/argo_cd/fixtures/README.md) | the answers of the fake |
| `vendor/` | the description, and where it came from (`VERSION`) |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/argo_cd/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## A new description

Put the new file in `vendor/`, delete the old one if its name is another, and run this in the folder of the package:

```console
uv run python -m skein_drivers_openapi.generate vendor/<file> --package . --name argo_cd --url <address> --fetched <day>
```

Then change the table in `tests/test_flags.py`, and read the diff.

## Test it

```console
uv run pytest packages/argo_cd -q
```

## Not finished

- It was not tried with a real service.
- The calls below `/api/v1/stream/` are left out: they never end.
- The driver does not log in with a password.
- A log that is followed does not end, so `follow` is refused.

## Documents

[docs/argo-cd.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/argo-cd.md) explains the driver in full. [driver-argo_cd](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-argo_cd.md) is the generated page of its capabilities and settings.
