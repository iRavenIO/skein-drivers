# Argo Workflows

Package `skein-drivers-argo-workflows`, import `skein_drivers_argo_workflows`. It calls an Argo Workflows server. It does not run a Skein flow on Argo.

It is not tried live: no account was used and no service was called.

## The description

Swagger 2.0 of the release v4.1.8 of `argoproj/argo-workflows` (Apache-2.0), in `vendor/`, fetched on 2026-12-25.

## Settings

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the Argo server, such as `https://argo:2746` | none, required |
| `token` | A secret: the bearer token of a ServiceAccount, without the word `Bearer` ([how to get one](https://argo-workflows.readthedocs.io/en/latest/access-token/)) | none |
| `ca_file` | For a server with a certificate of its own | none |

The other settings are those of every generated driver ([openapi.md](openapi.md#settings)).

## Files

`ctx.drivers.argo_workflows.api_download("/artifact-files/argo/workflows/build-1/build-1/outputs/main-logs", "main.log")` saves a file and gives its `path`, `size` and `sha256`. An answer to a `POST` that is a file is only kept in memory ([openapi.md](openapi.md#files)).

## Flags

`GET` is `read_only`, `PUT` and `DELETE` are `idempotent`, with these exceptions that have no flag, so the core never repeats them: resubmit and retry (also of the archive), stop, terminate, suspend, resume and set of a workflow, and suspend and resume of a cron workflow. A raw call to one of these paths is refused.

## Lists and logs

- A list is read in pages with `listOptions.continue`, at most `max_pages` of them. An empty list is `items: []`.
- The values of a label of the archive are not read in pages, because their answer has no cursor. Give `list_options_limit` yourself if you want fewer.
- A log is a list, one entry for each line. The driver refuses `follow`: such a log ends only with the workflow.

## Errors

A web page instead of an answer is the sign-in of a proxy, so it is `auth`. Calls that watch are not there, and `api_get` refuses `/api/v1/stream/` and `/api/v1/workflow-events/`.

## The fake

`ScriptedArgoWorkflows` answers from `fixtures/<capability>.json`. The answers there were written by hand from the documentation of the service.

## A test against the real service

`tests/test_live.py` only reads. It is skipped without `SKEIN_ARGO_TEST_URL` and `SKEIN_ARGO_TEST_TOKEN`.
