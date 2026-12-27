# The `gitea` driver

Package `skein-drivers-gitea`, import `skein_drivers_gitea`. Every operation that Gitea describes for its API, and a raw call for the rest. It works with a Gitea server and with a Forgejo server. The contract is made from Gitea's description at the release 28.5.0; how such a driver works, its settings, pages and errors, is in [openapi.md](openapi.md). This page holds what is special to it.

## Use it

```toml
# skein.toml
[drivers.gitea]
use = "skein_drivers_gitea:GiteaApi"
```

```yaml
# config/drivers/gitea.yaml
base_url: https://git.example.com/api/v1
```

The personal access token comes from the environment: `SKEIN_DRIVERS__GITEA__TOKEN`.

```python
from skein import Result, given


@given(
    "the open pull requests of {repository}",
    drivers={"gitea": ["repo_list_pull_requests"]},
    outputs={"titles": list},
)
def open_pull_requests(ctx, repository):
    """The titles of the open pull requests of a repository, given as owner/name."""
    owner, repo = repository.split("/")
    found = ctx.drivers.gitea.repo_list_pull_requests(owner, repo, state="open")
    return Result(0, outputs={"titles": [pull["title"] for pull in found]})
```

For a test, `use = "skein_drivers_gitea:ScriptedGitea"` answers from `packages/gitea/fixtures/` without a request.

## Settings

Those of [openapi.md](openapi.md#settings). `base_url` is different: it is the API of your server, with `/api/v1`, and it has no default. The token is sent as `bearer`.

## Pages

A list comes in pages with the parameters `page` and `limit`. The driver asks for 50 entries, which is the most a server gives unless its owner changed that. It reads on until a page is empty or shorter than the first one, and `max_pages` ends it before.

## Forgejo

Forgejo began as a copy of Gitea. The capabilities of the first steps have the same method and path in both: `repo_list_pull_requests`, `repo_get_pull_request`, `repo_download_pull_diff_or_patch`, `issue_list_issues`, `issue_create_comment`, `issue_create_issue`, `repo_create_pull_request`, `repo_create_status`.

Of the 537 operations here, 119 have no operation with the same method and path in Forgejo 17.0.5. Such a call gets the answer "not found" there. Most of them are in these groups:

| Group | Paths |
|---|---|
| organizations (part of them) | `/orgs/{org}/...` |
| Actions of a repository (part of them) | `/repos/{owner}/{repo}/actions/...` |
| projects | `/repos/{owner}/{repo}/projects`, `/user/projects` |
| Actions of the server and of a user (part of them) | `/admin/actions/...`, `/user/actions/...` |

Starting a workflow is one that differs: `actions_dispatch_workflow` here, `dispatch_workflow` in Forgejo. Use `api_post` there.

## Files

`ctx.drivers.gitea.api_download("/repos/acme/app/archive/main.tar.gz", "source.tar.gz")` saves a file and gives its `path`, `size` and `sha256`. An answer to a `POST` that is a file is only kept in memory ([openapi.md](openapi.md#files)).

## Flags

A `GET` is `read_only`, a `PUT` and a `DELETE` are `idempotent`, with these exceptions, which have no flag:

| Capability | Why |
|---|---|
| `notify_read_list`, `notify_read_repo_list` | they mark everything up to now, so a second call also marks what came in between |
| `repo_update_branch` | the new commit may be named by a branch, which can move between two calls |

`repo_update_file` and `repo_delete_file` keep the flag. A change of a file names the hash of the file it replaces, so a second call fails and changes nothing.

## Answers

A new access token, runner token or application secret, and the authorization header of a hook, are told to Skein, so records hide them. Other answers are not searched for secrets. The content of a file, such as a diff or `repo_get_raw_file`, is given as it is and never read as pages.

## Tried live

Nothing was tried against a server.
