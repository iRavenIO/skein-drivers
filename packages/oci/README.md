<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add skein-drivers-oci
```

or `pip install skein-drivers-oci`.

## Settings

```yaml
# config/drivers/oci.yaml
base_url: "https://ghcr.io"
auth: "none"
```

`base_url` and `user` stand in `config/drivers/oci.yaml`; the password or token comes from the environment: `SKEIN_DRIVERS__OCI__TOKEN`. With `auth = "none"` neither is needed.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the registry, for example https://ghcr.io | none, needed |
| `token` | Secret. The password or token | none |
| `auth` | basic: a name and a password or token. none: as nobody | `basic` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-oci/<version>` |
| `user` | The name of the user. Not needed with auth none | none |
| `token_hosts` | Hosts beside the registry that may get the password, as host or host:port | `[]` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `100` |
| `max_pages` | Pages of one list at most | `100` |

## What each call does

| Call | What it does |
|---|---|
| `tags(repository)` | The tags of an image: `name`, `tags` and `truncated`. |
| `manifest(repository, reference)` | The parts of an image, or its platforms: `digest`, `media_type` and `manifest`. |
| `digest(repository, reference)` | The `digest` of an image. |
| `image_config(repository, reference, platform=)` | `labels`, `user`, `created`, `os`, `architecture` and the whole `config` of an image. For an image of more platforms, `platform` says which one. |
| `referrers(repository, digest)` | What refers to an image, such as signatures and lists of parts: `manifests` and `truncated`. |
| `tag(repository, reference, tag)` | Give an image one more tag. The manifest is written back byte for byte. |
| `delete(repository, digest)` | Remove an image by its digest. A tag is refused. |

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
| [src/skein_drivers_oci/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/oci/src/skein_drivers_oci/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/oci/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/oci/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/oci -q
```

## Not finished

- It was not tried with a real service.
- It does not push or pull whole images. `skopeo` and `crane` do that, through the driver `shell`.

## Documents

[docs/oci.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/oci.md) explains the driver in full. [driver-oci](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-oci.md) is the generated page of its capabilities and settings.
