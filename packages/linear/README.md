<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-linear

The `linear` driver for Skein reads, opens and changes the issues of Linear, and comments on them.

```skein
FLOW: Comment on an issue

  THEN Build 42 passed. is posted as a comment on the issue {input.issue}
    AS [comment]
```

```text
$ skein run flows/comment.skein --input issue=ENG-123 --driver linear=skein_drivers_linear:ScriptedLinear
flows/comment.skein  1 line

ok       line 3  Build 42 passed. is posted as a comment on the            0.8 s
                 issue {input.issue}
         the comment is at https://linear.app/acme/issue/ENG-123#comment-c1

passed   1 line in 0.8 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055116-1e43
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.linear]
use = "skein_drivers_linear:LinearApi"
```

`steps/comments.py` has the step. The core never repeats this call, because posting twice shows the comment twice:

```python
from skein import Result, then


@then(
    "{text} is posted as a comment on the issue {id}",
    drivers={"linear": ["create_comment"]},
    outputs={"url": "required"},
)
def comment(ctx, text, id):
    """Post one comment, in Markdown."""
    made = ctx.drivers.linear.create_comment(id, text)
    ctx.log.info("the comment is at %s", made["url"])
    return Result(0, outputs={"url": made["url"]})
```

The command names `ScriptedLinear`, a fake that comes with the package. It has recorded answers and sends nothing. To post for real, leave out `--driver` and set your key ([Settings](#settings)). The driver also reads and searches issues, opens and changes them, and sends any GraphQL document.

## Install

```console
uv add skein-drivers-linear
```

or `pip install skein-drivers-linear`.

## Settings

The key comes from the environment: `SKEIN_DRIVERS__LINEAR__TOKEN`.

A setting goes in `config/drivers/linear.yaml`.

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the API | `https://api.linear.app` |
| `token` | Secret. An API key, or an OAuth token with `auth: bearer` | none, needed |
| `auth` | header:Authorization for a key, or bearer | `header:Authorization` |
| `ca_file` | A file of certificates trusted beside the public ones | none |
| `client_certificate` | A file with the client certificate | none |
| `client_key` | Secret. The key of `client_certificate`, as text | none |
| `timeout` | Seconds without an answer before a request gives up | `30.0` |
| `max_answer_mb` | A larger answer is refused | `64` |
| `user_agent` | The name the service sees in `User-Agent` | `skein-drivers-linear/<version>` |
| `page_size` | Entries of one page of a list. 0: as the service likes | `50` |
| `max_pages` | Pages of one list at most | `100` |

## What each call does

| Call | What it does |
|---|---|
| `issue(id)` | One issue, by its id or its identifier such as ENG-123. |
| `issues(filter=, limit=)` | The issues that match Linear's `IssueFilter`, such as `{"team": {"key": {"eq": "ENG"}}}`. All of them, or with `limit` at most so many. |
| `create_issue(team, title, description=, state=, assignee=, priority=, labels=, project=)` | Open an issue. `team` is the key of the team, such as ENG, or its id. `state`, `assignee`, `labels` and `project` are ids. Doing it twice opens two. |
| `update_issue(id, changes)` | Change an issue. `changes` are the fields of Linear's `IssueUpdateInput`, such as `{"stateId": "..."}`. |
| `create_comment(issue, body)` | Post a comment, in Markdown, on an issue. Doing it twice posts two. |
| `graphql_read(query, variables=)` | A GraphQL document that only reads. One with a mutation is refused. |
| `graphql(query, variables=)` | Any GraphQL document. |

## When it fails

| What you see | What to do |
|---|---|
| `invalid_request` with status 200 | Linear reports errors in the body. `data` holds them |
| `auth` (401 or 403) | The token is wrong or has no right to do this |
| `not_found` (404) | The thing is not there, or the token may not see it |
| `rate_limit` (429) | Wait. The error carries the wait that the service asks for |
| `unavailable` (5xx, or no connection) | Check `base_url` and the service. For a certificate of your own authority, set `ca_file` |
| `timeout` | Raise `timeout` |
| An answer is refused as too large | Raise `max_answer_mb` |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_linear/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/linear/src/skein_drivers_linear/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/linear/fixtures/README.md) | the answers of the fake |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/linear/tests/README.md) | the tests |

It needs the core (`skein`), `skein-drivers-openapi` and `httpx2`.

## Test it

```console
uv run pytest packages/linear -q
```

## Not finished

- It was not tried with a real service.
- It receives nothing from Linear: no webhooks.

## Documents

[docs/linear.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/linear.md) explains the driver in full. [driver-linear](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-linear.md) is the generated page of its capabilities and settings.
