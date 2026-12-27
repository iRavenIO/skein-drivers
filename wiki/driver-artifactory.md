# Driver `artifactory`

Read, store and mark the files of a JFrog Artifactory server.

Package `skein-drivers-artifactory` · interface 1

## About

A `path` starts with the repository, such as `libs-release/com/acme/app.jar`.

## Capabilities

### `item(path: str) -> Any`

A file with its checksums and its size, or a folder with its children.

- Flags: read-only
- A step that uses it is safe: yes

### `properties(path: str) -> Any`

The `properties` of a file or folder: a list of values for each name.

- Flags: read-only
- A step that uses it is safe: yes

### `search(aql: str) -> Any`

A query of AQL, such as `items.find({"repo": "libs"})`: `results`, `range` and
`truncated`.

- Flags: read-only
- A step that uses it is safe: yes

### `download(path: str, to: str) -> Any`

A file to `to`, a file or a folder that is there. Its SHA-256 is checked first.

- Flags: idempotent
- A step that uses it is safe: yes

### `deploy(file: str, path: str, properties: dict[str, typing.Any] | None = None) -> Any`

Store a file as `path`, with its checksums and with `properties`.

- Flags: idempotent
- A step that uses it is safe: yes

### `set_properties(path: str, properties: dict[str, typing.Any]) -> Any`

Set properties of one item. A value is a text or a list of texts.

- Flags: idempotent
- A step that uses it is safe: yes

### `delete(path: str) -> Any`

Remove a file. A folder and a repository are refused.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Read any page, such as `/api/repositories`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_head(path: str, params: dict[str, typing.Any] | None = None) -> Any`

The status and the headers of what `api_get` reads.

- Flags: read-only
- A step that uses it is safe: yes

### `api_put(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Any `PUT`.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_delete(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Any `DELETE`.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_post(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Any `POST`.

- Flags: neither
- A step that uses it is safe: no

### `api_patch(path: str, params: dict[str, typing.Any] | None = None, body: Any = None) -> Any`

Any `PATCH`.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `ArtifactoryApi`

Calls a JFrog Artifactory server.

```toml
[drivers.artifactory]
use = "skein_drivers_artifactory.driver:ArtifactoryApi"
```

Install: `uv add "skein-drivers-artifactory @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/artifactory"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the service, for example https://api.example.com. | `base_url` | `SKEIN_DRIVERS__ARTIFACTORY__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__ARTIFACTORY__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__ARTIFACTORY__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__ARTIFACTORY__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__ARTIFACTORY__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__ARTIFACTORY__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__ARTIFACTORY__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__ARTIFACTORY__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-artifactory/0.1.0" | no | The name Artifactory sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__ARTIFACTORY__USER_AGENT` |

### `ScriptedArtifactory`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.artifactory]
use = "skein_drivers_artifactory.driver:ScriptedArtifactory"
```

Install: `uv add "skein-drivers-artifactory @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/artifactory"`

No settings.

## Example fake script

```yaml
# A script for a fake of Artifactory: an answer for every capability, and the parameters that the
# check before a call needs. The recorded answers of `ScriptedArtifactory` are in <capability>.json.
samples:
  item: {"path": "libs/a/app.jar"}
  properties: {"path": "libs/a/app.jar"}
  search: {"aql": "items.find({\"repo\":\"libs\"})"}
  download: {"path": "libs/a/app.jar", "to": "app.jar"}
  deploy: {"file": "app.jar", "path": "libs/a/app.jar"}
  set_properties: {"path": "libs/a/app.jar", "properties": {"released": "yes"}}
  delete: {"path": "libs/a/app.jar"}
  api_get: {"path": "/api/repositories"}
  api_download: {"path": "/api/repositories", to: out}
  api_head: {"path": "/libs/a/app.jar"}
  api_put: {"path": "/api/x"}
  api_delete: {"path": "/api/x"}
  api_post: {"path": "/api/x"}
  api_patch: {"path": "/api/x"}
answers:
  item: {"repo": "libs", "path": "/a/app.jar", "size": "1024", "checksums": {"sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}}
  properties: {"properties": {"released": ["yes"]}}
  search: {"results": [{"repo": "libs", "path": "a", "name": "app.jar"}], "range": {"start_pos": 0, "end_pos": 1, "total": 1}, "truncated": false}
  download: {"path": "app.jar", "size": 1024, "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}
  deploy: {"path": "libs/a/app.jar", "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "size": 1024, "download_url": "https://acme.jfrog.io/artifactory/libs/a/app.jar"}
  set_properties: {"path": "libs/a/app.jar", "set": true}
  delete: {"path": "libs/a/app.jar", "deleted": true}
  api_get: []
  api_download: {path: out, size: 0, sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}
  api_head: {"status": 200, "headers": {}}
  api_put: null
  api_delete: null
  api_post: null
  api_patch: null
```
