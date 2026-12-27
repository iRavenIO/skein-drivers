<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-artifactory

The `artifactory` driver for Skein reads, stores and marks the files of a JFrog Artifactory server.

```skein
FLOW: Read a file

  GIVEN the file {input.path}
    AS [sha256]
```

```text
$ skein run flows/file.skein --input path=libs/a/app.jar --driver artifactory=skein_drivers_artifactory:ScriptedArtifactory
flows/file.skein  1 line

ok       line 3  the file {input.path}                                     1.3 s
         1024 bytes

passed   1 line in 1.3 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054813-610e
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.artifactory]
use = "skein_drivers_artifactory:ArtifactoryApi"
```

`steps/files.py` has the step:

```python
from skein import Result, given


@given(
    "the file {path}",
    drivers={"artifactory": ["item"]},
    outputs={"sha256": str},
)
def item(ctx, path):
    """The checksum of one file. It changes nothing."""
    found = ctx.drivers.artifactory.item(path)
    ctx.log.info("%s bytes", found["size"])
    return Result(0, outputs={"sha256": found["checksums"]["sha256"]})
```

The command names `ScriptedArtifactory`, a fake that comes with the package. It has recorded answers and sends nothing. To read a real server, leave out `--driver` and set the address and the token.

## Install

```console
uv add skein-drivers-artifactory
```

or `pip install skein-drivers-artifactory`.

## Settings

```yaml
# config/drivers/artifactory.yaml
base_url: "https://acme.jfrog.io/artifactory"
```

`base_url` stands in `config/drivers/artifactory.yaml`; the access token comes from the environment: `SKEIN_DRIVERS__ARTIFACTORY__TOKEN`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the service, for example https://api.example.com | none, needed |
| `token` | Secret. The token. With `auth: basic`: `name:password` | none |
| `auth` | `bearer`, `basic`, `header:<name>` or `none` | `bearer` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-artifactory/<version>` |

## What each call does

| Call | What it does |
|---|---|
| `item(path)` | A file with its checksums and its size, or a folder with its children. |
| `properties(path)` | The `properties` of a file or folder: a list of values for each name. |
| `search(aql)` | A query of AQL, such as `items.find({"repo": "libs"})`: `results`, `range` and `truncated`. |
| `download(path, to)` | A file to `to`, a file or a folder that is there. Its SHA-256 is checked first. |
| `deploy(file, path, properties=)` | Store a file as `path`, with its checksums and with `properties`. |
| `set_properties(path, properties)` | Set properties of one item. A value is a text or a list of texts. |
| `delete(path)` | Remove a file. A folder and a repository are refused. |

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
| [src/skein_drivers_artifactory/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/artifactory/src/skein_drivers_artifactory/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/artifactory/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/artifactory/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/artifactory -q
```

## Not finished

- It was not tried with a real service.
- It reads and writes one file at a time. It does not deploy an archive or copy and move items. The raw calls reach those.

## Documents

[docs/artifactory.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/artifactory.md) explains the driver in full. [driver-artifactory](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-artifactory.md) is the generated page of its capabilities and settings.
