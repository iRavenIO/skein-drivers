# The `github` driver

Package `skein-drivers-github`, import `skein_drivers_github`. Every operation of the GitHub REST API, a raw call for the rest, and GraphQL. The contract is made from [GitHub's own description](https://github.com/github/rest-api-description); how such a driver works, its settings, pages and errors, is in [openapi.md](openapi.md). This page holds what is special to GitHub.

## Use it

```toml
# skein.toml
[drivers.github]
use = "skein_drivers_github:GitHubApi"
```

The token comes from the environment: `SKEIN_DRIVERS__GITHUB__TOKEN`. It is a personal access token (fine-grained or classic), or the `GITHUB_TOKEN` of a workflow.

```python
from skein import Result, given


@given(
    "the open pull requests of {owner}/{repo}",
    drivers={"github": ["pulls_list"]},
    outputs={"titles": list},
)
def open_pull_requests(ctx, owner, repo):
    """The titles of the open pull requests."""
    found = ctx.drivers.github.pulls_list(owner, repo, state="open")
    return Result(0, outputs={"titles": [pull["title"] for pull in found]})
```

For a test, `use = "skein_drivers_github:ScriptedGitHub"` answers from `packages/github/fixtures/` without a request.

## Settings

Those of [openapi.md](openapi.md#settings), and:

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the API. For GitHub Enterprise Server: `https://<host>/api/v3` | `https://api.github.com` |
| `auth` | `bearer` (a token), `app` (a GitHub App), `basic`, or `none` for public data, with 60 requests an hour | `bearer` |
| `app_id` | The client id of the app, or its app id, as a text | none |
| `installation_id` | The installation the app works for, a number | none |
| `private_key` | A secret: the text of the app's PEM file, with its line breaks | none |
| `api_version` | The version of the API to ask for (`X-GitHub-Api-Version`). Empty lets the server choose | `2026-03-10` |

An Enterprise Server refuses a version that it does not know. Then set `api_version: "2022-11-28"`, or leave it empty.

## A GitHub App

```yaml
# config/drivers/github.yaml
auth: app
app_id: Iv23liExample
installation_id: 12345678
```

The key comes from the environment: `SKEIN_DRIVERS__GITHUB__PRIVATE_KEY`. Install the extra `app`, which brings `cryptography`: `skein-drivers-github[app]`.

- The driver signs a short token with the key and gets the token of the installation for it. It uses that token for one job, and gets a new one five minutes before it ends.
- What only the app itself may ask, such as `apps_get_authenticated` and everything below `/app`, takes the signed token instead.
- When GitHub gives no token, the error has the kind `auth`, or `unavailable` when GitHub is down, and `sent: False`: the request of the step was never sent.
- The driver tells the core about both tokens. So they are masked like a secret from the environment, in the outputs, the log, the call records and the errors, also when GitHub repeats one in an answer. A file that a step writes is not masked.

## The operations

1307 operations, from the description of the API version 2026-03-10, fetched on 23 December 2026. The name is the `operationId` in snake case: `pulls/list-files` in GitHub's reference is `pulls_list_files`. The [wiki page](../wiki/driver-github.md) lists all of them with their arguments.

| Group | Operations | For example |
|---|---|---|
| `actions` | 200 | `actions_list_workflow_runs_for_repo` |
| `activity` | 34 |  |
| `agent-automations` | 20 |  |
| `agent-merge` | 3 |  |
| `agent-tasks` | 5 |  |
| `agents` | 30 |  |
| `apps` | 37 |  |
| `billing` | 13 |  |
| `campaigns` | 5 |  |
| `checks` | 12 | `checks_list_for_ref` |
| `classroom` | 6 |  |
| `code-quality` | 4 |  |
| `code-scanning` | 26 |  |
| `code-security` | 20 |  |
| `codes-of-conduct` | 2 |  |
| `codespaces` | 48 |  |
| `copilot` | 47 |  |
| `copilot-spaces` | 28 |  |
| `credentials` | 1 |  |
| `dependabot` | 30 |  |
| `dependency-graph` | 5 |  |
| `emojis` | 1 |  |
| `gists` | 20 |  |
| `git` | 13 | `git_create_ref` |
| `gitignore` | 2 |  |
| `hosted-compute` | 6 |  |
| `interactions` | 16 |  |
| `issues` | 66 | `issues_create` |
| `licenses` | 3 |  |
| `markdown` | 2 |  |
| `meta` | 5 |  |
| `migrations` | 22 |  |
| `oidc` | 8 |  |
| `orgs` | 116 | `orgs_list_members` |
| `packages` | 27 |  |
| `private-registries` | 6 |  |
| `projects` | 26 |  |
| `pulls` | 41 | `pulls_get` |
| `rate-limit` | 1 |  |
| `reactions` | 15 |  |
| `repos` | 204 | `repos_get_content` |
| `search` | 7 | `search_issues_and_pull_requests` |
| `secret-scanning` | 23 |  |
| `security-advisories` | 14 |  |
| `teams` | 32 | `teams_list` |
| `users` | 55 | `users_get_authenticated` |

## Good to know

- **Flags.** `GET` is `read_only`, `PUT` and `DELETE` are `idempotent`, `POST` and `PATCH` have no flag. So `pulls_merge`, a `PUT`, may be tried again, and `issues_create` is not.
- **Lists** follow the `Link` header, with 100 entries for each page. A list inside an object, such as `check_runs`, is joined too. `search_*` gives at most 1000 results, which is GitHub's limit.
- **The diff of a pull request**: `pulls_list_files` gives the `patch` of each file. GitHub leaves it out for a very large file.
- **A file**: `repos_get_content` gives the text in base64. The path is one argument, `docs/index.md`.
- **404** also means that the token may not see the thing.
- **Rate limits.** The error has the kind `rate_limit` and the wait that GitHub asks for; for the secondary limit, when GitHub names no time, 60 seconds. The core tries only a call that is safe to repeat again.
- **ONCE.** GitHub takes no idempotency key, so nothing is sent for one.

## GraphQL

| Capability | Flag |
|---|---|
| `graphql(query, variables)` | none: the document may hold a mutation |
| `graphql_read(query, variables)` | `read_only`: a document with a mutation is refused before it is sent |

Both give the `data` of the answer. Errors in the answer are driver errors, as in the [`graphql`](graphql.md) driver. GraphQL needs a token, also for public data. A list of GraphQL is not followed: ask for the next page with its cursor.

## The raw call

For what the description lacks: `api_get("/repos/octocat/Hello-World/…")` and the other five ([openapi.md](openapi.md#the-raw-call)).

## Files

`ctx.drivers.github.api_download("/repos/octocat/Hello-World/tarball/main", "source.tar.gz")` saves a file and gives its `path`, `size` and `sha256`. An answer to a `POST` that is a file is only kept in memory ([openapi.md](openapi.md#files)).

## Flags

Every `PUT` and `GET` whose path ends in a verb was read for this (25 December 2026). Five operations are not safe to repeat and have no flag. The raw calls refuse their paths.

| Capability | Why |
|---|---|
| `dependency_graph_generate_sbom_report` | a new report each time |
| `activity_mark_notifications_as_read`, `activity_mark_repo_notifications_as_read` | without a time, a second call also marks what came in between |
| `migrations_start_import` | it starts an import |
| `pulls_update_branch` | a new merge commit each time the base has moved |

`pulls_merge` and `pulls_merge_async` keep theirs: a pull request is merged once.

## What it does not do

- An Enterprise Server takes the file of a release (`repos_upload_release_asset`) at another address, which the driver does not know. On github.com it works.
- `Accept` is always `application/vnd.github+json`: the other forms of an answer, such as a raw diff, cannot be asked for.

## Start flows from GitHub Actions

The package has the trigger writer `github-actions` ([core docs/18](https://github.com/iRavenIO/Skein/blob/main/docs/18-interface-and-packages.md#trigger-packages)). It turns each `START` line of a project into a workflow. The start steps themselves are in `skein-steps-github`.

| `START` line | The workflow runs |
|---|---|
| `when a pull request is opened in {repo}` | on `pull_request`, type `opened` |
| `when a pull request is merged in {repo}` | on `pull_request`, type `closed`, when it was merged |
| `when a workflow run fails in {repo}` | after a run of another workflow that failed, ran out of time or could not start. The workflows that Skein wrote for this line are left out, so two of them cannot start each other |
| `every {interval}`, `every day at {time}` | on a schedule, in the time zone of the project. The shortest interval is 5 minutes |

1. Write the files from the folder of the project:

   ```python
   from pathlib import Path

   from skein import Skein

   files = Skein(".").triggers(["github-actions"])
   for problem in files.problems:
       print(problem)
   for path, content in files.items():
       Path(path).parent.mkdir(parents=True, exist_ok=True)
       Path(path).write_text(content)
   ```

   `flows/review.skein` gives `.github/workflows/skein-review.yml`. A flow in another folder, or with capitals or dots in its name, gets a part of a hash too, so no two flows share a file.
2. Copy the table `[inputs.env]` from the README of `skein-steps-github` to `skein.toml`. The start steps read their inputs with it.
3. Set the secrets of the flow in the settings of the repository, under Secrets and variables > Actions. The workflow names them under `env`, because GitHub gives a job only the secrets that it names:

   ```yaml
           env:
             SKEIN_DRIVERS__GITHUB__TOKEN: ${{ secrets.SKEIN_DRIVERS__GITHUB__TOKEN || github.token }}
             SKEIN_DRIVERS__MODEL__API_KEY: ${{ secrets.SKEIN_DRIVERS__MODEL__API_KEY }}
   ```

4. Commit the files to the default branch. GitHub runs a schedule, and a workflow that follows another one, only from there.

Good to know:

- **The token.** The binding `github` gets the secret `SKEIN_DRIVERS__GITHUB__TOKEN` when the repository has it, else the token of the job. That one may read the content and the checks, and write issues and pull requests: what the steps of `skein-steps-github` need. A change that it makes starts no other workflow.
- **The other secrets.** The core gives the writer the names, never a value: those of the drivers, steps and services that the flow uses, of the run store and of the tracer. Some of them a run may do without, such as `SKEIN_DRIVERS__GITHUB__PRIVATE_KEY`. A secret that the repository does not have arrives as an empty text. For a secret setting that means not set; a step that reads a variable itself gets the empty text.
- Run `skein check` before you write the files. A line that does not fit a step has no known secrets, and the writer does not say so.
- Write the files again when a flow uses another driver, step or service, because its secrets can change. Do not edit them.
- GitHub takes no secret whose name starts with `GITHUB_`. Of those names only `GITHUB_TOKEN` has a value, the token of the job.
- A variable that is not a secret, such as a region, is not in the workflow. Put its value in `[env]` of `skein.toml`.
- **Forks.** For a pull request from a fork, GitHub gives no secrets, and a token that only reads. A flow that must write there can use a schedule with `merged since`.
- The path of a flow may hold letters, digits, `_`, `-`, `.` and `/`. The writer refuses any other, because the path goes into a script.
- The disk of a job is gone when it ends. `ONCE`, `{last.started}` and `skein resume` need a run store that stays, such as `[store] url = "s3://…"`.
- A run that waits for a person (exit status 3) or passed with problems (5) shows as a warning.
- An Enterprise Server before 3.22 knows no time zone for a schedule. There, use `timezone = "UTC"`.

## Tried live

The workflows of the trigger writer were checked against GitHub's schema and with `actionlint`, and the flows were run with the variables of a workflow. They were not tried on GitHub.

On 23 December 2026, without a token: a repository, a list of more than one page, a file in a folder, a repository that does not exist, and a raw call. With a token, with a GitHub App and with GraphQL it was not tried.

```console
uv run pytest packages/github -m live -q      # uses SKEIN_GITHUB_TEST_TOKEN when it is set
```
