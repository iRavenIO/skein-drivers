# The `sentry` driver

Package `skein-drivers-sentry`, import `skein_drivers_sentry`. Every operation of the public Sentry API, and a raw call for the rest. The contract is made from [Sentry's own description](https://github.com/getsentry/sentry-api-schema) (its facts only, [why](foreign-files.md)); how such a driver works, its settings, pages and errors, is in [openapi.md](openapi.md). This page holds what is special to Sentry.

It does not send errors to Sentry. That is the work of Sentry's SDK, with another key, the DSN.

## Data of real users

An event holds data of real users of your program: names, addresses, what they typed. Do not give a whole event to a language model. Take the fields that the task needs, such as the title and the stack, and check them first. A step that keeps an event in its outputs keeps that data in the record of the run.

## Use it

```toml
# skein.toml
[drivers.sentry]
use = "skein_drivers_sentry:SentryApi"
```

An [auth token](https://docs.sentry.io/api/auth/) comes from the environment: `SKEIN_DRIVERS__SENTRY__TOKEN`.

```python
from skein import Result, given


@given(
    "the unresolved issues of {project}",
    drivers={"sentry": ["list_organization_issues"]},
    outputs={"titles": list},
)
def unresolved_issues(ctx, project):
    """The titles of the unresolved issues of a project, given as organization/project."""
    organization, slug = project.split("/")
    found = ctx.drivers.sentry.list_organization_issues(
        organization, query=f"is:unresolved project:{slug}"
    )
    return Result(0, outputs={"titles": [issue["title"] for issue in found]})
```

For a test, `use = "skein_drivers_sentry:ScriptedSentry"` answers from `packages/sentry/fixtures/`, which hold made-up data.

## Settings

Those of [openapi.md](openapi.md#settings). `base_url` is `https://us.sentry.io/api/0` unless you set another: `https://de.sentry.io/api/0` for data in the European Union, or the `/api/0` address of your own server.

## Pages

A `Link` header names the next page. Sentry names one also after the last page and marks it `results="false"`; the driver does not ask for it. A list that you give a `cursor` is one request.

## Good to know

- Every path ends in `/`. Sentry redirects a raw call without it, and a `PUT` or a `POST` does not follow a redirect.

## Files

`ctx.drivers.sentry.api_download("/projects/acme/app/events/0123abcd/attachments/42/", "crash.txt", query={"download": 1})` saves a file and gives its `path`, `size` and `sha256`. An answer to a `POST` that is a file is only kept in memory ([openapi.md](openapi.md#files)).

## Flags

A `GET` is `read_only`, a `PUT` and a `DELETE` are `idempotent`, with these exceptions, which have no flag:

| Capabilities | Why |
|---|---|
| the changes and removals of many issues, detectors or workflows at once | without ids they act on what a search finds, which can be more the second time |
| linking an existing external issue | it can add a comment there each time |

`update_organization_issue`, which changes one issue, is `idempotent`.

## Answers

The new token, the secret of a key, of an app or of a hook and the security token of a project are told to Skein, so records hide them. Other answers are not searched for secrets. A file that you ask for with `download` is given as it is.

Sentry calls the operations on notebooks experimental: they may change without a new version of the API.

## Tried live

Nothing was tried against a server.
