# The `nexus` driver

Package `skein-drivers-nexus`, import `skein_drivers_nexus`. It searches, stores, downloads and removes the components of a [Sonatype Nexus Repository](https://help.sonatype.com/en/rest-and-integration-api.html) server, version 3. Settings and errors that are not named here are those of [openapi.md](openapi.md).

The contract is written by hand, from the [official description](https://sonatype.github.io/sonatype-documentation/api/nexus-repository/latest/nexus-repository-api.json) of version 3.99.0-15. It is not generated: the description states no licence, so this repository keeps no copy. The names of the capabilities are those the generator would give.

## Use it

```toml
# skein.toml
[drivers.nexus]
use = "skein_drivers_nexus:NexusApi"
```

`config/drivers/nexus.yaml` has the settings of the driver:

```yaml
base_url: "https://nexus.example.com"
user: "mia"
```

The password comes from the environment: `SKEIN_DRIVERS__NEXUS__TOKEN`. A [user token](https://help.sonatype.com/en/user-tokens.html) is better: its name is `user`, its password is the token.

For a test, `use = "skein_drivers_nexus:ScriptedNexus"` answers from `packages/nexus/fixtures/` without a request.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the server, without `/service/rest` | none, needed |
| `user` | The user, or the name of a user token | none, needed with basic |
| `token` | The password, a secret | none, needed with basic |
| `auth` | `basic` or `none` | `basic` |
| `max_pages` | Pages of one list at most | 100 |
| `timeout` | Seconds without an answer | 30 |

## The capabilities

| Capability | What it does | Flag |
|---|---|---|
| `list_repositories()` | the repositories | `read_only` |
| `list_search(q, repository, params)` | components: `items`, `truncated` | `read_only` |
| `list_components(repository)` | the components of a repository | `read_only` |
| `list_search_assets(q, repository, params)` | files with their checksums | `read_only` |
| `list_search_assets_download(to, q, repository, params)` | the one file that matches, to `to` | `idempotent` |
| `create_components(repository, files, fields)` | upload one component | none |
| `delete_components(id)` | remove a component | `idempotent` |
| `list_status()` | `available`, or an error | `read_only` |
| `api_get`, `api_head` | read any page | `read_only` |
| `api_put`, `api_delete` | any `PUT` or `DELETE` | `idempotent` |
| `api_post`, `api_patch` | any `POST` or `PATCH` | none |

- `params` has the other fields of a search, such as `name`, `version`, `sha1` or `maven.groupId`.
- A list follows `continuationToken` until it is empty. A token that was read already is an error.
- `files` and `fields` are named as the upload form names them:

```python
nexus.create_components("raw-hosted", {"raw.asset1": "out/a.txt"}, {"raw.directory": "docs", "raw.asset1.filename": "a.txt"})
nexus.create_components("releases", {"maven2.asset1": "app.jar"}, {"maven2.groupId": "com.acme", "maven2.artifactId": "app", "maven2.version": "1.0", "maven2.asset1.extension": "jar"})
```

## Download

The search must find exactly one file with a SHA-256 or SHA-1. Its address must be on `base_url`, so a wrong "base URL" setting of Nexus is an error. The file is written beside the target, checked, and only then named. A new file gets the mode of the umask; a replaced one keeps its mode. A redirect to another host goes without the password.

## Tried live

Nothing was tried with a real server. The [live test](../packages/nexus/tests/test_live.py) was not run.
