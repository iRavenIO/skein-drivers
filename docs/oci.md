# The `oci` driver

Package `skein-drivers-oci`, import `skein_drivers_oci`. It reads, tags and removes the images of a container registry that speaks the [distribution protocol](https://github.com/opencontainers/distribution-spec/blob/main/spec.md): Docker Hub, GitHub, GitLab, Harbor and most others. Settings and errors that are not named here are those of [openapi.md](openapi.md).

The contract is written by hand. The protocol is a text, not an OpenAPI description. Harbor has an API of its own beside it; the driver `http` reaches that.

## Use it

```toml
# skein.toml
[drivers.oci]
use = "skein_drivers_oci:OciApi"
```

`config/drivers/oci.yaml` has the settings of the driver:

```yaml
base_url: "https://registry.example.com"
user: "mia"
```

The password or token comes from the environment: `SKEIN_DRIVERS__OCI__TOKEN`. A public image is read with `auth = "none"`.

For a test, `use = "skein_drivers_oci:ScriptedOci"` answers from `packages/oci/fixtures/` without a request.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the registry. Docker Hub is `https://registry-1.docker.io` | none, needed |
| `user` | The name of the user | none, needed with basic |
| `token` | The password or token, a secret | none, needed with basic |
| `auth` | `basic` or `none` | `basic` |
| `token_hosts` | Hosts beside the registry that may get the password, as `host` or `host:port` | none |
| `page_size` | Entries of one page of a list; 0: as the registry likes | 100 |
| `max_pages` | Pages of one list at most | 100 |
| `timeout` | Seconds without an answer | 30 |

## The capabilities

A `repository` is the name without the host, such as `library/alpine`. A `reference` is a tag or a digest.

| Capability | What it does | Flag |
|---|---|---|
| `tags(repository)` | `name`, `tags`, `truncated` | `read_only` |
| `manifest(repository, reference)` | `digest`, `media_type`, `manifest` | `read_only` |
| `digest(repository, reference)` | `digest`, with a `HEAD` | `read_only` |
| `image_config(repository, reference, platform)` | `labels`, `user`, `created`, `os`, `architecture`, `config`; `platform` is `linux/amd64` | `read_only` |
| `referrers(repository, digest)` | `manifests`, `truncated` | `read_only` |
| `tag(repository, reference, tag)` | one more tag, with the same bytes | `idempotent` |
| `delete(repository, digest)` | remove an image; a tag is refused | `idempotent` |
| `api_get`, `api_head` | read below `/v2/` | `read_only` |
| `api_put`, `api_delete` | below `/v2/`; the removal of a tag is refused | `idempotent` |
| `api_post`, `api_patch` | below `/v2/` | none |

- The capability is `image_config`, not `config`: `config` holds the settings of every driver.
- A digest that does not fit its content is an error, for a manifest and for a config.
- A manifest or a config of more than 8 MB is not read to its end. A config must have the `size` that its manifest says.
- An index inside an index is followed, 3 deep at most.
- `digest` believes the header of the registry, because a `HEAD` has no content.
- `tag` reads the manifest and writes the same bytes, so the digest stays. When the tag that is read moves between two tries, the second try writes the newer image.
- A registry without the address for referrers keeps them under the tag `sha256-<hex>`; the driver reads that then.
- Pushing and pulling whole images is not here. `skopeo` and `crane` do it.

## Logging in

The registry answers the first request with `401` and says what it wants.

- `Basic`: the driver sends the name and the password to the registry.
- `Bearer`: the registry names an address for a short token. The driver asks there, masks the token, and uses it until it ends. With `auth = "none"` it asks without a password.

The password goes to a token address only when:

- it is the registry's own address, or
- it is `https` and its host is in `token_hosts`, or is known for the registry: `auth.docker.io` for Docker Hub, `gitlab.com` for `registry.gitlab.com`.

Any other address is an `auth` error, and nothing goes there. A redirect of a blob to another host goes without the token. A redirect to a login page is `auth`.

## Tried live

Nothing was tried with a real registry. The [live test](../packages/oci/tests/test_live.py) was not run.
