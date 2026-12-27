# The `jira` driver

Package `skein-drivers-jira`, import `skein_drivers_jira`. Every operation that Atlassian describes for the platform REST API v3 of Jira Cloud, and a raw call for the rest. The contract is made from [Atlassian's own description](https://developer.atlassian.com/cloud/jira/platform/swagger-v3.v3.json); how such a driver works, its settings, pages and errors, is in [openapi.md](openapi.md). This page holds what is special to Jira.

## Use it

```toml
# skein.toml
[drivers.jira]
use = "skein_drivers_jira:JiraApi"
```

```yaml
# config/drivers/jira.yaml
base_url: https://your-site.atlassian.net
email: you@example.com
```

The [API token](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/) comes from the environment: `SKEIN_DRIVERS__JIRA__TOKEN`.

```python
from skein import Result, given


@given(
    "the issues matching {query}",
    drivers={"jira": ["search_and_reconsile_issues_using_jql"]},
    outputs={"titles": list},
)
def issues_matching(ctx, query):
    """The titles of the issues that a JQL query finds."""
    found = ctx.drivers.jira.search_and_reconsile_issues_using_jql(query, fields=["summary"])
    return Result(0, outputs={"titles": [issue["fields"]["summary"] for issue in found["issues"]]})
```

For a test, `use = "skein_drivers_jira:ScriptedJira"` answers from `packages/jira/fixtures/` without a request.

## Settings

Those of [openapi.md](openapi.md#settings). These are different:

| Setting | Meaning | Default |
|---|---|---|
| `base_url` | The address of the site, see below | none, needed |
| `email` | The account that the API token belongs to | none; needed with `basic` |
| `auth` | How the token is sent, see below | `basic` |

| Token | `auth` | `base_url` |
|---|---|---|
| an API token | `basic`, with `email` | `https://your-site.atlassian.net` |
| an API token with scopes | `basic`, with `email` | `https://api.atlassian.com/ex/jira/<cloud id>` |
| an OAuth 2.0 token | `bearer` | `https://api.atlassian.com/ex/jira/<cloud id>` |
| no token, for a public site | `none` | `https://your-site.atlassian.net` |

The cloud id of a site is in `https://your-site.atlassian.net/_edge/tenant_info`. The driver takes an OAuth token as it is and does not renew it.

With `basic`, the header holds the email and the token together, in base64. The driver tells the core about this pair, so it is masked in a run like the token itself.

## The operations

632 operations, from the description fetched on 23 December 2026. Atlassian gives it no version number but a build: `1001.0.0-SNAPSHOT-b645a4b…` (in `vendor/VERSION`). A capability has the name of the operation in [Atlassian's reference](https://developer.atlassian.com/cloud/jira/platform/rest/v3/), in small letters: `getIssue` is `get_issue`. The [wiki page](../wiki/driver-jira.md) lists all of them with their arguments. 31 of them are deprecated, and their description says so.

For the common work:

| To | Capability |
|---|---|
| read one issue | `get_issue` |
| find issues with JQL | `search_and_reconsile_issues_using_jql` (Atlassian writes it so) |
| open an issue, change it | `create_issue`, `edit_issue` |
| comment on an issue, read the comments | `add_comment`, `get_comments` |
| move an issue to another status | `get_transitions`, then `do_transition` with the id of one |
| attach a file | `add_attachment` |
| find a project, a person for an issue | `search_projects`, `find_assignable_users` |

The groups, with the number of operations:

Agents (4), Announcement banner (2), App data policies (2), App migration (3), App properties (8), Application roles (2), Audit records (1), Avatars (7), Classification levels (1), Dashboards (17), Dynamic modules (3), Field schemes (15), Filter sharing (6), Filters (13), Group and user picker (1), Groups (8), Issue attachments (8), Issue bulk operations (9), Issue comment properties (4), Issue comments (6), Issue custom field associations (2), Issue custom field configuration (apps) (3), Issue custom field contexts (15), Issue custom field options (7), Issue custom field options (apps) (8), Issue custom field values (apps) (2), Issue field configurations (15), Issue fields (11), Issue link types (5), Issue links (3), Issue navigator settings (2), Issue notification schemes (8), Issue panels (2), Issue priorities (8), Issue properties (8), Issue redaction (2), Issue remote links (6), Issue resolutions (8), Issue search (7), Issue security level (2), Issue security schemes (16), Issue type properties (4), Issue type schemes (10), Issue type screen schemes (11), Issue types (8), Issue votes (3), Issue watchers (4), Issue worklog properties (4), Issue worklogs (10), Issues (24), JQL (7), JQL functions (apps) (3), Jira expressions (3), Jira settings (4), Labels (1), License metrics (3), Migration of Connect modules to Forge (2), Myself (6), Permission schemes (9), Permissions (4), Plans (7), Policies (7), Priority schemes (8), Project avatars (4), Project categories (5), Project classification levels (4), Project components (8), Project email (2), Project features (2), Project key and name validation (3), Project permission schemes (4), Project properties (4), Project role actors (6), Project roles (9), Project templates (5), Project types (4), Project versions (15), Projects (13), Screen schemes (4), Screen tab fields (4), Screen tabs (6), Screens (7), Server info (1), Service Registry (1), Status (9), Tasks (2), Teams in plan (9), Time tracking (5), UI modifications (apps) (4), User properties (4), User search (8), Users (13), Webhooks (5), Workflow scheme drafts (14), Workflow scheme project associations (2), Workflow schemes (19), Workflow status categories (2), Workflow statuses (2), Workflow transition rules (3), Workflows (17), other (1).

Boards, sprints and Jira Service Management are not here. They have descriptions of their own; the raw call reaches them on the same site:

```python
found = ctx.drivers.jira.api_get("/rest/agile/1.0/board", {"maxResults": 50})
```

A raw call is one request and follows no pages. The step declares `api_get` like any other capability.

## Texts

Version 3 takes and gives a long text, such as a description or a comment, as a document (the [Atlassian Document Format](https://developer.atlassian.com/cloud/jira/platform/apis/document/structure/)), not as plain text:

```python
text = {"type": "doc", "version": 1, "content": [
    {"type": "paragraph", "content": [{"type": "text", "text": "Fixed in the next release."}]}]}
ctx.drivers.jira.add_comment("EX-1", {"body": text})
```

An empty text in it is an error in Jira. The title of an issue, `summary`, is plain text.

## Pages

A list gives all its entries, 100 for each page or as many as Jira allows.

- `max_results` is the size of a page, not of the answer. For the first page alone give `start_at=0`; a search with JQL has no such argument, so use a binding with `max_pages: 1`, or `api_get`.
- **Searches for users** (`find_assignable_users`, `find_users_with_all_permissions`, `find_users_with_browse_permission`, `find_bulk_assignable_users`, `find_users_by_query`, `find_user_keys_by_query`): Jira takes a range of users and then leaves out those who do not fit, up to the thousandth user. A page may be empty although more follow. So the driver asks for all ranges: up to 10 requests with pages of 100. With `page_size: 1000` it is one.
- **Not joined.** `search_workflows` gives two lists on each page, the bulk operations page with `starting_after`, and `get_failed_webhooks` with a time. Each call is one page; ask for the next one yourself. The same holds for every list that is read with a `POST`.

## Good to know

- **Flags.** `GET` is `read_only`, `PUT` and `DELETE` are `idempotent`, `POST` has no flag. That includes a `POST` that only reads, so prefer the search with `GET`.
- **Fields.** The search gives only the `id` of an issue unless you name the `fields`.
- **404** also means that the account may not see the issue.
- **Attachments.** `add_attachment("EX-1", {"file": ("notes.txt", content)})`, with `content` as `bytes`: one file for each call.
- **Avatars.** Jira wants the type of the picture in `Content-Type`. The description does not name it, and the driver sends `application/octet-stream`. This was not tried.
- **ONCE.** Jira takes no idempotency key, so nothing is sent for one.

## Flags

Every `PUT` and `GET` whose path ends in a verb was read for this (25 December 2026). Nothing was found there. `merge` of versions (`mergeto`) removes the source version, so a second call changes nothing. The calls that move entries name the place, so a second call gives the same order.

One operation is not safe to repeat and has no flag. The raw calls refuse its path.

| Capability | Why |
|---|---|
| `edit_issue` | `update.add` adds again: a second call adds a comment or a worklog twice |

## Tried live

On 23 December 2026, on a public site without a token, only reading: a JQL search and lists of more than one page, a list to its end, an issue that does not exist, and a call that needs a token. With a token, and any change, nothing was tried: there was no site for tests.

```console
uv run pytest packages/jira -m live -q      # SKEIN_JIRA_TEST_URL, SKEIN_JIRA_TEST_EMAIL and SKEIN_JIRA_TEST_TOKEN: your site
```
