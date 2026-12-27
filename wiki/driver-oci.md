# Driver `oci`

Read, tag and remove the images of a container registry.

Package `skein-drivers-oci` · interface 1

## About

A `repository` is the name without the host, such as `library/alpine`. A `reference` is a tag
or a digest.

## Capabilities

### `tags(repository: str) -> Any`

The tags of an image: `name`, `tags` and `truncated`.

- Flags: read-only
- A step that uses it is safe: yes

### `manifest(repository: str, reference: str) -> Any`

The parts of an image, or its platforms: `digest`, `media_type` and `manifest`.

- Flags: read-only
- A step that uses it is safe: yes

### `digest(repository: str, reference: str) -> Any`

The `digest` of an image.

- Flags: read-only
- A step that uses it is safe: yes

### `image_config(repository: str, reference: str, platform: str = 'linux/amd64') -> Any`

`labels`, `user`, `created`, `os`, `architecture` and the whole `config` of an image.
For an image of more platforms, `platform` says which one.

- Flags: read-only
- A step that uses it is safe: yes

### `referrers(repository: str, digest: str) -> Any`

What refers to an image, such as signatures and lists of parts: `manifests` and
`truncated`.

- Flags: read-only
- A step that uses it is safe: yes

### `tag(repository: str, reference: str, tag: str) -> Any`

Give an image one more tag. The manifest is written back byte for byte.

- Flags: idempotent
- A step that uses it is safe: yes

### `delete(repository: str, digest: str) -> Any`

Remove an image by its digest. A tag is refused.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Read below `/v2/`, such as `/v2/_catalog`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_head(path: str, params: dict[str, typing.Any] | None = None) -> Any`

The status and the headers of what `api_get` reads.

- Flags: read-only
- A step that uses it is safe: yes

### `api_put(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

A `PUT` below `/v2/`.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_delete(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

A `DELETE` below `/v2/`. The removal of a tag is refused.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

A `POST` below `/v2/`.

- Flags: neither
- A step that uses it is safe: no

### `api_patch(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

A `PATCH` below `/v2/`.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `OciApi`

Calls a container registry.

```toml
[drivers.oci]
use = "skein_drivers_oci.driver:OciApi"
```

Install: `uv add "skein-drivers-oci @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/oci"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the registry, for example https://ghcr.io. | `base_url` | `SKEIN_DRIVERS__OCI__BASE_URL` |
| `token` | str \| None | null | yes | The password or token of the user. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__OCI__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__OCI__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__OCI__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__OCI__CLIENT_KEY` |
| `auth` | str | "basic" | no | basic: a name and a password or token. none: as nobody. | `auth` | `SKEIN_DRIVERS__OCI__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__OCI__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__OCI__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-oci/0.1.0" | no | The name the registry sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__OCI__USER_AGENT` |
| `user` | str \| None | null | no | The name of the user. Not needed with auth none. | `user` | `SKEIN_DRIVERS__OCI__USER` |
| `token_hosts` | list[str] | [] | no | Hosts beside the registry that may get the password, as host or host:port. | `token_hosts` | `SKEIN_DRIVERS__OCI__TOKEN_HOSTS` |
| `page_size` | int | 100 | no | Entries of one page of a list. 0: as the registry likes. | `page_size` | `SKEIN_DRIVERS__OCI__PAGE_SIZE` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__OCI__MAX_PAGES` |

### `ScriptedOci`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.oci]
use = "skein_drivers_oci.driver:ScriptedOci"
```

Install: `uv add "skein-drivers-oci @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/oci"`

No settings.

## Example fake script

```yaml
# A script for a fake of a registry: an answer for every capability, and the parameters that the
# check before a call needs. The recorded answers of `ScriptedOci` are in <capability>.json.
samples:
  tags: {"repository": "team/app"}
  manifest: {"repository": "team/app", "reference": "v1"}
  digest: {"repository": "team/app", "reference": "v1"}
  image_config: {"repository": "team/app", "reference": "v1"}
  referrers: {"repository": "team/app", "digest": "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}
  tag: {"repository": "team/app", "reference": "v1", "tag": "v2"}
  delete: {"repository": "team/app", "digest": "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}
  api_get: {"path": "/v2/"}
  api_download: {"path": "/v2/", to: out}
  api_head: {"path": "/v2/"}
  api_put: {"path": "/v2/team/app/manifests/v2"}
  api_delete: {"path": "/v2/team/app/blobs/sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}
  api_post: {"path": "/v2/team/app/blobs/uploads/"}
  api_patch: {"path": "/v2/team/app/blobs/uploads/1"}
answers:
  tags: {"name": "team/app", "tags": ["v1", "latest"], "truncated": false}
  manifest: {"digest": "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "media_type": "application/vnd.oci.image.manifest.v1+json", "manifest": {"schemaVersion": 2, "mediaType": "application/vnd.oci.image.manifest.v1+json", "config": {"digest": "sha256:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb", "size": 2}, "layers": []}}
  digest: {"digest": "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}
  image_config: {"digest": "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "config_digest": "sha256:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb", "os": "linux", "architecture": "amd64", "created": "2026-01-02T03:04:05Z", "user": "app", "labels": {"org.opencontainers.image.version": "1.0"}, "config": {}}
  referrers: {"manifests": [], "truncated": false}
  tag: {"digest": "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "tag": "v2"}
  delete: {"digest": "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "deleted": true}
  api_get: {}
  api_download: {path: out, size: 0, sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}
  api_head: {"status": 200, "headers": {}}
  api_put: null
  api_delete: null
  api_post: null
  api_patch: null
```
