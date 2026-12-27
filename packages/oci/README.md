<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-oci

The `oci` driver for Skein reads, tags and removes the images of a container registry.

```skein
FLOW: Read a digest

  GIVEN the digest of the image {input.image}
    AS [digest]
```

```text
$ skein run flows/digest.skein --input image=team/app --driver oci=skein_drivers_oci:ScriptedOci
flows/digest.skein  1 line

ok       line 3  the digest of the image {input.image}                     0.7 s
         the image is sha256:aaaaaaaaaaaa

passed   1 line in 0.7 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055244-f7bd
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.oci]
use = "skein_drivers_oci:OciApi"
```

`steps/images.py` has the step:

```python
from skein import Result, given


@given(
    "the digest of the image {image}",
    drivers={"oci": ["digest"]},
    outputs={"digest": str},
)
def digest(ctx, image):
    """The digest of the tag `latest`. It changes nothing."""
    found = ctx.drivers.oci.digest(image, "latest")
    ctx.log.info("the image is %s", found["digest"][:19])
    return Result(0, outputs={"digest": found["digest"]})
```

The command names `ScriptedOci`, a fake that comes with the package. It has recorded answers and sends nothing. To read a real registry, leave out `--driver`.

## Install

```console
uv add "skein-drivers-oci @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/oci"
```

## Settings

```yaml
# config/drivers/oci.yaml
base_url: "https://ghcr.io"
auth: "none"
```

`base_url` and `user` stand in `config/drivers/oci.yaml`; the password or token comes from the environment: `SKEIN_DRIVERS__OCI__TOKEN`. With `auth = "none"` neither is needed. The other settings have a default: [the table](../../docs/oci.md#settings).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_oci/](src/skein_drivers_oci/README.md) | the code |
| [fixtures/](fixtures/README.md) | the answers of the fake |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/oci -q
```

## Not finished

- It was not tried with a real registry.
- It does not push or pull whole images. `skopeo` and `crane` do that, through the driver `shell`.

## Documents

[docs/oci.md](../../docs/oci.md) explains the driver in full. [driver-oci](../../wiki/driver-oci.md) is the generated page of its capabilities and settings.
