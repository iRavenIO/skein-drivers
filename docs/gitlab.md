# The `gitlab` driver

Package `skein-drivers-gitlab`, import `skein_drivers_gitlab`. Every operation that GitLab describes for its REST API, a raw call for the rest, and GraphQL, on gitlab.com or on an instance of your own. The contract is made from [GitLab's own description](https://gitlab.com/gitlab-org/gitlab/-/blob/v19.7.0-ee/doc/api/openapi/openapi_v3.yaml); how such a driver works, its settings, pages and errors, is in [openapi.md](openapi.md). This page holds what is special to GitLab.

## Use it

```toml
# skein.toml
[drivers.gitlab]
use = "skein_drivers_gitlab:GitLabApi"
```

```yaml
# config/drivers/gitlab.yaml; without it the driver uses gitlab.com
base_url: https://gitlab.example.com
```

The token comes from the environment: `SKEIN_DRIVERS__GITLAB__TOKEN`.

```python
from skein import Result, given


@given(
    "the open merge requests of {project}",
    drivers={"gitlab": ["get_projects_merge_requests"]},
    outputs={"titles": list},
)
def open_merge_requests(ctx, project):
    """The titles of the open merge requests."""
    found = ctx.drivers.gitlab.get_projects_merge_requests(project, state="opened")
    return Result(0, outputs={"titles": [request["title"] for request in found]})
```

`project` is the number of the project or its path, `my-group/my-project`; the driver encodes it. For a test, `use = "skein_drivers_gitlab:ScriptedGitLab"` answers from `packages/gitlab/fixtures/` without a request.

## Settings

Those of [openapi.md](openapi.md#settings). These two are different:

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the instance, without `/api/v4` | `https://gitlab.com` |
| `auth` | How the token is sent, see below | `bearer` |

| Token | `auth` |
|---|---|
| a personal, project or group access token, or an OAuth token | `bearer` |
| an access token, in GitLab's own header | `header:PRIVATE-TOKEN` |
| the token of a CI job, `CI_JOB_TOKEN`, which may do only a few things | `header:JOB-TOKEN` |
| no token, for public data | `none` |

## The names

The `operationId` of GitLab is only the path in one word, up to 200 letters long. So a capability is named after the method and the path, as they are in [GitLab's reference](https://docs.gitlab.com/api/api_resources/):

1. the method, then the words of the path, without `/api/v4`;
2. a value inside the path is left out, and a value at its end becomes `by_<name>`;
3. when two operations then have the same name, both keep every value of their path.

| In the reference | Capability |
|---|---|
| `GET /projects/:id/merge_requests` | `get_projects_merge_requests` |
| `GET /projects/:id/merge_requests/:merge_request_iid` | `get_projects_merge_requests_by_merge_request_iid` |
| `POST /projects/:id/merge_requests/:merge_request_iid/notes` | `post_projects_merge_requests_notes` |
| `POST /todos/mark_as_done` and `POST /todos/:id/mark_as_done` | `post_todos_mark_as_done` and `post_todos_by_id_mark_as_done` |

A step names the capability it uses, so a name that changes with a new description is found when the flow is planned.

## The operations

1973 operations, from the description of GitLab 19.7 (release 19.7.0), fetched on 23 December 2026. An older instance lacks some of them and answers 404. The [wiki page](../wiki/driver-gitlab.md) lists all of them with their arguments. The groups, with the number of operations:

Access requests (8), Access tokens (36), Active context (7), Advanced search rollout (2), Agents (1), Alert management (5), Analytics (4), Applications (9), Approval rules (12), Attestations (3), Audit events (3), Authn (1), Avatars (4), Award emoji (32), Badges (12), Batched background migrations (4), Batched background operations (4), Boards (20), Branches (8), Broadcast messages (5), CI catalog (4), CI jobs (8), CI lint (2), CI resource groups (5), CI runners (6), CI triggers (7), CI variables (15), Cluster agents (12), Clusters (16), Code review analytics (1), Code search (6), Code Suggestions (4), Commit statuses (2), Commits (12), Compliance policy settings (3), Container registry (9), Custom attributes (12), Data management (4), Database dictionary (2), Dependency management (7), Dependency proxy (3), Deploy resources (25), Discussions (43), DORA metrics (2), Draft notes (7), Enterprise users (5), Environments (8), Epics (26), Error tracking (6), Events (3), Experiments (5), External status checks (7), Feature flags (12), Features (4), Files (8), Freeze periods (5), Geo (22), GitLab Duo (4), GitLab Duo workflows (35), GitLab Pages (10), GLQL (2), Group applications (5), Group credentials inventory (8), Group import and export (7), Groups (38), Hooks (34), Imports (9), Instance (5), Integrations (171), Invitations (8), Issues (15), Iterations (2), Jira Connect subscriptions (1), Jira forge installation (3), Jira forge subscriptions (3), Jira forge user delegation (1), Job artifacts (8), Jobs (7), Keys (23), Knowledge graph (3), Labels (16), LDAP (8), Licenses (12), Markdown (1), MCP (2), Member roles (9), Members (23), Merge request approvals (15), Merge requests (37), Merge trains (4), Metadata (2), Metric images (5), Metrics (1), Migrations (2), Milestones (17), ML Model Registry (6), MLOps (30), Mobile push subscriptions (2), Namespaces (8), Notes (35), Notification settings (6), Offline transfers (6), Orbit (6), Organizations (9), Packages (23), Packages: Cargo (7), Packages: Composer (6), Packages: Conan (59), Packages: Debian (34), Packages: Helm (4), Packages: NPM (20), Packages: NuGet (26), Packages: PyPi (8), Packages: RPM (4), Packages: RubyGem (6), Packages: Swift (1), Pipeline schedules (12), Pipelines (15), Plan limits (2), Project alias (4), Project approvals (2), Project Google Cloud integration (2), Project import (21), Project mirrors (3), Project snapshots (1), Project templates (2), Project topics (6), Projects (77), Projects job token scope (8), Protected branches (10), Protected environments (10), Protected tags (4), Provider identities (8), Push rules (8), Releases (15), Remote mirrors (7), Repositories (14), Resource events (20), Resource subscriptions (8), Rollouts (1), Runner controller tokens (5), Runner controllers (10), Runners (16), SAML group links (4), Search (6), Secure files (5), Security scans (1), Service accounts (13), Sidekiq (8), Snippets (18), Software composition analysis (4), Storage moves (18), Submodules (1), Suggestions (2), Tags (5), Templates (8), Terraform (18), To-dos (5), Token exchange (1), Unleash (5), Usage data (7), Users (44), VSCode (10), Vulnerabilities (20), Web commits (1), Wikis (12), Work items (96).

For the common work:

| To | Capability |
|---|---|
| read one merge request, and what it changes | `get_projects_merge_requests_by_merge_request_iid`, `get_projects_merge_requests_diffs` |
| list merge requests, issues | `get_projects_merge_requests`, `get_projects_issues` |
| see the pipelines of a merge request | `get_projects_merge_requests_pipelines` |
| read a file (its text is in base64) | `get_projects_repository_files_by_file_path` |
| comment on a merge request | `post_projects_merge_requests_notes` |
| open an issue, a merge request | `post_projects_issues`, `post_projects_merge_requests` |

## Pages

A list gives all its entries, 100 for each page. The next page comes from the `Link` header.

- **Keyset pages**, which stay right while the list changes, are asked for where GitLab has them: the lists whose description has the parameter `pagination`, and those in the table of [GitLab's reference](https://docs.gitlab.com/api/rest/#supported-resources), such as the issues, the jobs and the audit events of a project, and the users.
- They need a certain order. `get_projects` and the projects of a group have them only with `order_by="id"`; the driver does not change the order you get.
- Every other list has numbered pages. gitlab.com refuses a page beyond 50,000 entries for some of them.

## What the description lacks

GitLab's reference has some 1740 endpoints. On 23 December 2026, 83 of them were not in the description of the same release:

| Part of the reference | Missing |
|---|---|
| virtual registries: Maven (27), containers (20), clean-up policies (4) | 51 |
| the policy store of groups, organizations and projects | 14 |
| SSH certificates of an instance | 3 |
| Google Cloud: `google_cloud/setup/wlif.sh`, and workload identity federation of a group and a project | 3 |
| the dependency firewall of a project | 2 |
| the access token of the secrets manager, of a group and a project | 2 |
| Orbit: `GET /orbit/grep`, `HEAD /orbit/skills/:name` | 2 |
| test balancing of a CI job | 2 |
| `PUT /projects/:id/integrations/apple_app_store` | 1 |
| `GET /groups/:id/runners/all` | 1 |
| `POST /admin/ai_catalog/seed_external_agents` | 1 |
| `GET /oauth/token/info` | 1 |

The comparison read the method and the path of each endpoint in the pages of `doc/api` of the release. A value in one and a word in the other counted as the same, so a few more may be missing.

The raw call reaches them. The path is the whole one, with `/api/v4`:

```python
found = ctx.drivers.gitlab.api_get("/api/v4/projects/7/dependency_firewall/enablement")
```

A raw call is one request and follows no pages. The step declares `api_get` like any other capability.

## GraphQL

`graphql(query, variables)` has no flag, because the document may hold a mutation. `graphql_read(query, variables)` is `read_only` and refuses a mutation before it is sent. Both give the `data` of the answer; its errors are driver errors, as in the [`graphql`](graphql.md) driver.

## Good to know

- **Flags.** `GET` and `HEAD` are `read_only`, `PUT` and `DELETE` are `idempotent`, `POST` and `PATCH` have no flag.
- **404** also means that the token may not see the thing.
- **ONCE.** GitLab takes no idempotency key, so nothing is sent for one.

## Files

`ctx.drivers.gitlab.api_download("/api/v4/projects/7/jobs/42/trace", "job.log")` saves a file and gives its `path`, `size` and `sha256`. An answer to a `POST` that is a file is only kept in memory ([openapi.md](openapi.md#files)).

## Flags

Every `PUT` and `GET` whose path ends in a verb was read for this (25 December 2026). Three operations are not safe to repeat and have no flag. The raw calls refuse their paths.

| Capability | Why |
|---|---|
| `put_projects_merge_requests_rebase` | it rewrites the commits again when the target has moved |
| `get_projects_merge_requests_merge_ref` | a `GET` that writes a ref |
| `put_projects_merge_requests_reset_approvals` | a second call also takes away an approval that was given in between |

`put_projects_issues_reorder` keeps its flag: it names the neighbours, so a second call gives the same order.

## Start flows from GitLab CI

The package has the trigger writer `gitlab-ci` ([core docs/18](https://github.com/iRavenIO/Skein/blob/main/docs/18-interface-and-packages.md#trigger-packages)). It turns the `START` lines of a project into jobs of GitLab CI. The start steps themselves are in `skein-steps-gitlab`.

| `START` line | The job runs |
|---|---|
| `when a merge request is opened in {project}` | in a pipeline for a merge request |
| `when a merge request is merged in {project}` | after a push of a commit with the message that GitLab writes for a merge |
| `when a pipeline fails in {project}` | in the stage `.post`, when a job of an earlier stage failed. It sets `SKEIN_PIPELINE_STATUS: failed` |
| `every {interval}`, `every day at {time}` | in the pipeline of a schedule that a person makes |

1. Write the file from the folder of the project:

   ```python
   from pathlib import Path

   from skein import Skein

   files = Skein(".").triggers(["gitlab-ci"])
   for problem in files.problems:
       print(problem)
   for path, content in files.items():
       Path(path).parent.mkdir(parents=True, exist_ok=True)
       Path(path).write_text(content)
   ```

2. Include it in `.gitlab-ci.yml`. What every job shares is in `.skein-flow`; the keys that you write there win:

   ```yaml
   include:
     - local: .gitlab/skein.gitlab-ci.yml

   .skein-flow:
     stage: check          # needed when your `stages` have no `test`
   ```

3. Copy the table `[inputs.env]` from the README of `skein-steps-gitlab` to `skein.toml`. The start steps read their inputs with it.
4. For a schedule, make a pipeline schedule in GitLab with the values that the file names above the job. An instance has a shortest interval of its own.
5. Set the secrets as CI/CD variables of the project, masked. The file names those of each flow above its job. A run may do without some of them, such as an optional setting. Every job gets them, but a **protected** variable reaches only a pipeline of a protected branch or tag, and so usually no merge request.

Good to know:

- Write the file again after a change of a `START` line, or when a flow uses another driver, step or service: the note about its secrets can change. Do not edit it.
- The path of a flow may hold letters, digits, `_`, `-`, `.` and `/`. The writer refuses any other, because the path goes into a script.
- A job for merge requests makes GitLab start pipelines for merge requests. Jobs without `rules` are not in them ([GitLab: duplicate pipelines](https://docs.gitlab.com/ci/jobs/job_rules/#avoid-duplicate-pipelines)).
- The disk of a job is gone when it ends. `ONCE`, `{last.started}` and `skein resume` need a run store that stays, such as `[store] url = "s3://…"`.
- A run that waits for a person (exit status 3) or passed with problems (5) shows as a warning.

## Tried live

The file of the trigger writer was checked against GitLab's schema, and the flows were run with the variables of a CI job. It was not tried in a real pipeline.

On 23 December 2026, on a public project of gitlab.com without a token: lists of more than one page (with keyset and with numbers), several values in one argument, a file, a project that does not exist, and GraphQL. With a token, on an instance of one's own, and the keyset pages that need a token (jobs, users, audit events, tags) were not tried: there was no token for tests.

```console
uv run pytest packages/gitlab -m live -q      # SKEIN_GITLAB_TEST_URL and SKEIN_GITLAB_TEST_TOKEN: your instance
```
