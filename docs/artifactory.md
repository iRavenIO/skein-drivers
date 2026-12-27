# The `artifactory` driver

Package `skein-drivers-artifactory`, import `skein_drivers_artifactory`. It reads, stores, marks and removes the files of a [JFrog Artifactory](https://docs.jfrog.com/artifactory/reference/llms.txt) server. Settings and errors that are not named here are those of [openapi.md](openapi.md).

The contract is written by hand. On 2026-12-25 JFrog published one OpenAPI description for each page of its reference, and no whole file.

## Use it

```toml
# skein.toml
[drivers.artifactory]
use = "skein_drivers_artifactory:ArtifactoryApi"
```

`config/drivers/artifactory.yaml` has the settings of the driver:

```yaml
base_url: "https://acme.jfrog.io/artifactory"
```

The access token comes from the environment: `SKEIN_DRIVERS__ARTIFACTORY__TOKEN`. `base_url` ends where `/api` begins.

For a test, `use = "skein_drivers_artifactory:ScriptedArtifactory"` answers from `packages/artifactory/fixtures/` without a request.

## Settings

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of Artifactory, with `/artifactory` when it is there | none, needed |
| `token` | The access token, a secret | none, needed |
| `auth` | `bearer`; an old API key is `header:X-JFrog-Art-Api` | `bearer` |
| `timeout` | Seconds without an answer | 30 |

## The capabilities

A `path` starts with the repository, such as `libs-release/com/acme/app.jar`.

| Capability | What it does | Flag |
|---|---|---|
| `item(path)` | a file with checksums and size, or a folder with its children | `read_only` |
| `properties(path)` | `properties`; empty when there are none | `read_only` |
| `search(aql)` | `results`, `range`, `truncated` | `read_only` |
| `download(path, to)` | a file to `to`, a file or a folder that is there | `idempotent` |
| `deploy(file, path, properties)` | store a file | `idempotent` |
| `set_properties(path, properties)` | set properties of one item, not of what is below it | `idempotent` |
| `delete(path)` | remove one file | `idempotent` |
| `api_get`, `api_head` | read any page | `read_only` |
| `api_put`, `api_delete` | any `PUT` or `DELETE` | `idempotent` |
| `api_post`, `api_patch` | any `POST` or `PATCH` | none |

## Files

- `file` and `to` are paths of this machine. One that is not absolute starts at the folder of the project.
- `download` asks for the SHA-256 of the item, writes beside the target, checks, and only then gives the file its name. A failure leaves what was there. Of a remote repository only what Artifactory has cached can be read.
- `deploy` sends the SHA-1 and SHA-256 of the file. The server refuses other content. The answer must name the same SHA-256.
- A file is read and written piece by piece. A new file gets the mode of the umask; a replaced one keeps its mode.

## What is refused

- A path with `..`, `;`, `?`, `\` or an empty name. In Artifactory `;` begins properties, so a path from outside could set some.
- A name or value of a property that is empty or has `;`. The signs `,`, `\`, `|` and `=` are sent with a backslash before them.
- A `search` that does not start with a query that reads, such as `items.find(` or `builds.find(`. It is the reason the `POST` may be `read_only`.
- `delete` of a folder or of a repository.
- A raw read of `/api/plugins/execute`, `/api/security/encryptedPassword` or `/api/system/configuration`.

A key or a token in a raw answer is masked. A redirect of a download to another host goes without the token. A redirect to a login page is `auth`.

## Tried live

Nothing was tried with a real server. The [live test](../packages/artifactory/tests/test_live.py) was not run. How properties with special signs arrive was not tried.
