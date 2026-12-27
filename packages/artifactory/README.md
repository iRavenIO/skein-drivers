<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add "skein-drivers-artifactory @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/artifactory"
```

## Settings

```yaml
# config/drivers/artifactory.yaml
base_url: "https://acme.jfrog.io/artifactory"
```

`base_url` stands in `config/drivers/artifactory.yaml`; the access token comes from the environment: `SKEIN_DRIVERS__ARTIFACTORY__TOKEN`. The other settings have a default: [the table](../../docs/artifactory.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_artifactory/](src/skein_drivers_artifactory/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/artifactory -q
```

## Not finished

- It was not tried with a real server.
- It reads and writes one file at a time. It does not deploy an archive or copy and move items; the raw calls reach those.

## Documents

[docs/artifactory.md](../../docs/artifactory.md) explains the driver in full. [driver-artifactory](../../wiki/driver-artifactory.md) is the generated page of its capabilities and settings.
