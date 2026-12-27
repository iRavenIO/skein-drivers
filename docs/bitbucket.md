# The `bitbucket` driver

Package `skein-drivers-bitbucket`, import `skein_drivers_bitbucket`. Every operation of the REST API 2.0 of Bitbucket Cloud (298), and a raw call for the rest. The contract is made from [Atlassian's description](https://dac-static.atlassian.com/cloud/bitbucket/swagger.v3.json); how such a driver works is in [openapi.md](openapi.md). This page holds what is special to Bitbucket. It was not tried against the service.

## Use it

```toml
# skein.toml
[drivers.bitbucket]
use = "skein_drivers_bitbucket:BitbucketApi"
```

```python
from skein import Result, given


@given(
    "the open pull requests of {workspace} {repository}",
    drivers={"bitbucket": ["get_repositories_pullrequests"]},
    outputs={"titles": list},
)
def open_pull_requests(ctx, workspace, repository):
    """The titles of the open pull requests of a repository."""
    found = ctx.drivers.bitbucket.get_repositories_pullrequests(workspace, repository)
    return Result(0, outputs={"titles": [entry["title"] for entry in found["values"]]})
```

## Settings

Those of [openapi.md](openapi.md#settings). These are different:

| Setting | Default | What it is |
|---|---|---|
| `base_url` | `https://api.bitbucket.org/2.0` | The API of Bitbucket Cloud |
| `auth` | `bearer` | `bearer`: an access token of a repository, project or workspace, or an OAuth token. `basic`: `email` and an API token. `none` |
| `email` | empty | The account of an API token |

The token is the secret `token`: `SKEIN_DRIVERS__BITBUCKET__TOKEN`. Atlassian marks app passwords as deprecated in its description. Use an API token.

## Names

The description has no `operationId` for most operations, so every capability is named after its method and path, such as `get_repositories_pullrequests`. A capability takes `workspace` and `repo_slug`.

## Pages

Bitbucket puts the address of the next page in the field `next`. The driver follows it and joins `values`. It asks for `page_size` entries, 50 at most. An address on another host is refused.

## Files and diffs

The content of a file (of a repository, a download, a snippet or a log) is one request and comes back as it is: a file of JSON stays text. A directory of a repository is asked with `/` at the end of the path; only then its pages are followed. A property is one request too. The two merge queue lists have pages with numbers. A secret in an answer of a webhook, a runner or a step is masked in the records.

## Files

`ctx.drivers.bitbucket.api_download("/repositories/acme/app/downloads/app.zip", "app.zip")` saves a file and gives its `path`, `size` and `sha256`. An answer to a `POST` that is a file is only kept in memory ([openapi.md](openapi.md#files)).

## Paths

`get_repositories_src_by_path` takes a path with folders, such as `src/app.py`. `commit` is a hash or a name without `/`. A diff is text. A redirect is followed, and the token goes only to the same host.

## Missing bodies

`post_repositories_hooks` and `post_repositories_pipelines_config_runners` have no body, because Atlassian's description gives none. Send one with `api_post`, such as `api_post("/repositories/{workspace}/{repo_slug}/hooks", body={...})`. Without `/` at the end, a directory comes back as the text of its first page, and the driver says that there is more. It does not say so when that first page is empty.

## Flags

`GET` is `read_only`, `PUT` and `DELETE` are `idempotent`, `POST` has no flag. Five have no flag although their method says otherwise:

| Capability | Why twice is not the same as once |
|---|---|
| `put_repositories_by_repo_slug` | A new name moves the repository; the same request then makes one at the old place |
| `put_workspaces_projects_by_project_key` | The same, with the key of a project |
| `put_snippets_by_encoded_id` | Each update is a new revision |
| `put_addon` | Installs the app again |
| `delete_repositories_pipelines_config_caches` | Deletes by name, so also a cache that was made in between |

## Tried live

Nothing.
