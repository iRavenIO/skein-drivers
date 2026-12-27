# Driver `nexus`

Search, store and remove the components of a Sonatype Nexus Repository.

Package `skein-drivers-nexus` · interface 1

## About

The names of the capabilities are those of the official description.

## Capabilities

### `list_repositories() -> Any`

The repositories.

- Flags: read-only
- A step that uses it is safe: yes

### `list_search(q: str | None = None, repository: str | None = None, params: dict[str, typing.Any] | None = None) -> Any`

The components that match: `items` and `truncated`. `params` has the other fields
of the search, such as `name`, `version` or `maven.groupId`.

- Flags: read-only
- A step that uses it is safe: yes

### `list_components(repository: str) -> Any`

The components of a repository: `items` and `truncated`.

- Flags: read-only
- A step that uses it is safe: yes

### `list_search_assets(q: str | None = None, repository: str | None = None, params: dict[str, typing.Any] | None = None) -> Any`

The files that match, with their checksums: `items` and `truncated`.

- Flags: read-only
- A step that uses it is safe: yes

### `list_search_assets_download(to: str, q: str | None = None, repository: str | None = None, params: dict[str, typing.Any] | None = None) -> Any`

The one file that matches, written to the file `to` after its checksum fits.

- Flags: idempotent
- A step that uses it is safe: yes

### `create_components(repository: str, files: dict[str, str], fields: dict[str, str] | None = None) -> Any`

Upload one component. `files` maps a field to a file, `fields` has the others, such
as `{"raw.asset1": "out/a.txt"}` and `{"raw.directory": "docs"}`.

- Flags: neither
- A step that uses it is safe: no

### `delete_components(id: str) -> Any`

Remove one component.

- Flags: idempotent
- A step that uses it is safe: yes

### `list_status() -> Any`

Whether the server answers reads: `available`.

- Flags: read-only
- A step that uses it is safe: yes

### `api_download(path: str, to: str, query: dict[str, typing.Any] | None = None, sha256: str | None = None) -> Any`

Save what `api_get` would read into the file `to`, and give its `path`, `size` and
`sha256`. A relative `to` stays in the project's folder.

- Flags: idempotent
- A step that uses it is safe: yes

### `api_get(path: str, params: dict[str, typing.Any] | None = None) -> Any`

Read any page, such as `/service/rest/v1/tasks`.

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

### `NexusApi`

Calls a Nexus Repository server.

```toml
[drivers.nexus]
use = "skein_drivers_nexus.driver:NexusApi"
```

Install: `uv add "skein-drivers-nexus @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/nexus"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the server, for example https://nexus.example.com. | `base_url` | `SKEIN_DRIVERS__NEXUS__BASE_URL` |
| `token` | str \| None | null | yes | The password of the user, or of the user token. | none: environment only | `SKEIN_DRIVERS__NEXUS__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__NEXUS__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__NEXUS__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__NEXUS__CLIENT_KEY` |
| `auth` | str | "basic" | no | basic: a name and a password. none: as nobody. | `auth` | `SKEIN_DRIVERS__NEXUS__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__NEXUS__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__NEXUS__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-nexus/0.1.0" | no | The name Nexus sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__NEXUS__USER_AGENT` |
| `user` | str \| None | null | no | The user, or the name of a user token. | `user` | `SKEIN_DRIVERS__NEXUS__USER` |
| `max_pages` | int | 100 | no | Pages of one list at most; more are left out. | `max_pages` | `SKEIN_DRIVERS__NEXUS__MAX_PAGES` |

### `ScriptedNexus`

The fake: answers from `fixtures/<capability>.json`.

```toml
[drivers.nexus]
use = "skein_drivers_nexus.driver:ScriptedNexus"
```

Install: `uv add "skein-drivers-nexus @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/nexus"`

No settings.

## Example fake script

```yaml
# A script for a fake of Nexus: an answer for every capability, and the parameters that the
# check before a call needs. The recorded answers of `ScriptedNexus` are in <capability>.json.
samples:
  list_components: {"repository": "raw-hosted"}
  create_components: {"repository": "raw-hosted", "files": {"raw.asset1": "a.txt"}}
  delete_components: {"id": "abc"}
  list_search_assets_download: {"to": "a.txt", "repository": "raw-hosted"}
  api_get: {"path": "/service/rest/v1/tasks"}
  api_download: {"path": "/service/rest/v1/tasks", to: out}
  api_head: {"path": "/service/rest/v1/status"}
  api_put: {"path": "/x"}
  api_delete: {"path": "/x"}
  api_post: {"path": "/x"}
  api_patch: {"path": "/x"}
answers:
  list_repositories: [{"name": "raw-hosted", "format": "raw", "type": "hosted"}]
  list_search: {"items": [{"id": "cmF3LWhvc3RlZDoxMjM", "repository": "raw-hosted", "format": "raw", "name": "docs/a.txt", "version": null}], "truncated": false}
  list_components: {"items": [{"id": "cmF3LWhvc3RlZDoxMjM", "repository": "raw-hosted", "format": "raw", "name": "docs/a.txt", "version": null}], "truncated": false}
  list_search_assets: {"items": [{"downloadUrl": "https://nexus.example.com/repository/raw-hosted/docs/a.txt", "path": "docs/a.txt", "checksum": {"sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}}], "truncated": false}
  list_search_assets_download: {"path": "a.txt", "size": 12, "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}
  create_components: {"repository": "raw-hosted", "stored": true}
  delete_components: {"id": "cmF3LWhvc3RlZDoxMjM", "deleted": true}
  list_status: {"available": true}
  api_get: []
  api_download: {path: out, size: 0, sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}
  api_head: {"status": 200, "headers": {}}
  api_put: null
  api_delete: null
  api_post: null
  api_patch: null
```
