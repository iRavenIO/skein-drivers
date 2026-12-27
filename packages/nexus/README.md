<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-nexus

The `nexus` driver for Skein searches, stores and removes the components of a Sonatype Nexus Repository.

```skein
FLOW: Find components

  GIVEN the components matching {input.query}
    AS [count]
```

```text
$ skein run flows/find.skein --input query=a --driver nexus=skein_drivers_nexus:ScriptedNexus
flows/find.skein  1 line

ok       line 3  the components matching {input.query}                     0.6 s
         1 components

passed   1 line in 0.6 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055228-2cb7
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.nexus]
use = "skein_drivers_nexus:NexusApi"
```

`steps/components.py` has the step:

```python
from skein import Result, given


@given(
    "the components matching {query}",
    drivers={"nexus": ["list_search"]},
    outputs={"count": int},
)
def find(ctx, query):
    """Count the components that a search finds. It changes nothing."""
    found = ctx.drivers.nexus.list_search(q=query)
    ctx.log.info("%s components", len(found["items"]))
    return Result(0, outputs={"count": len(found["items"])})
```

The command names `ScriptedNexus`, a fake that comes with the package. It has recorded answers and sends nothing. To ask a real server, leave out `--driver` and set the address, the user and the password.

## Install

```console
uv add skein-drivers-nexus
```

or `pip install skein-drivers-nexus`.

## Settings

```yaml
# config/drivers/nexus.yaml
base_url: "https://nexus.example.com"
user: "mia"
```

`base_url` and `user` stand in `config/drivers/nexus.yaml`; the password comes from the environment: `SKEIN_DRIVERS__NEXUS__TOKEN`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the server, for example https://nexus.example.com | none, needed |
| `token` | Secret. The password | none |
| `auth` | basic: a name and a password. none: as nobody | `basic` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-nexus/<version>` |
| `user` | The user, or the name of a user token | none |
| `max_pages` | Pages of one list at most | `100` |

## What each call does

| Call | What it does |
|---|---|
| `list_repositories()` | The repositories. |
| `list_search(q=, repository=, params=)` | The components that match: `items` and `truncated`. `params` has the other fields of the search, such as `name`, `version` or `maven.groupId`. It is refused when it holds `q` or `repository` and that argument is given too. |
| `list_components(repository)` | The components of a repository: `items` and `truncated`. |
| `list_search_assets(q=, repository=, params=)` | The files that match, with their checksums: `items` and `truncated`. |
| `list_search_assets_download(to, q=, repository=, params=)` | The one file that matches, written to the file `to` after its checksum fits. |
| `create_components(repository, files, fields=)` | Upload one component. `files` maps a field to a file, `fields` has the others, such as `{"raw.asset1": "out/a.txt"}` and `{"raw.directory": "docs"}`. |
| `delete_components(id)` | Remove one component. |
| `list_status()` | Whether the server answers reads: `available`. |

The raw calls `api_download`, `api_get`, `api_head`, `api_put`, `api_delete`, `api_post`, `api_patch` reach any other path below `base_url`.

## When it fails

| What you see | What to do |
|---|---|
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
| [src/skein_drivers_nexus/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/nexus/src/skein_drivers_nexus/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/nexus/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/nexus/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/nexus -q
```

## Not finished

- It was not tried with a real service.
- It is written by hand, not generated, because the official description states no licence. The administration is reached with the raw calls.

## Documents

[docs/nexus.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/nexus.md) explains the driver in full. [driver-nexus](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-nexus.md) is the generated page of its capabilities and settings.
