# Argo CD

Package `skein-drivers-argo-cd`, import `skein_drivers_argo_cd`. It calls an Argo CD server.

It is not tried live: no account was used and no service was called.

## The description

Swagger 2.0 of the release v3.6.7 of `argoproj/argo-cd` (Apache-2.0), in `vendor/`, fetched on 2026-12-25. It says nothing about the login.

## Settings

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of the server | none, required |
| `token` | A secret: a token of an account or of a project role, sent as `bearer` | none |
| `ca_file` | For a server with a certificate of its own | none |

The other settings are those of every generated driver ([openapi.md](openapi.md#settings)).

## Flags

`GET` is `read_only`, `PUT` and `DELETE` are `idempotent`, with two exceptions that have no flag: `application_service_terminate_operation` (a late repeat could stop a newer sync) and `application_service_delete_resource` (a late repeat could delete the resource that was made again). A raw call to the path of one of the two is refused. Sync and rollback are `POST` and have no flag.

`application_service_get` with `refresh` makes Argo CD compare again. That does no harm twice, so it stays `read_only`.

## What to know

- Argo CD answers 403, not 404, for an application that does not exist, when the token may not list all. The kind stays `auth`.
- A log is a list, one entry for each line. The driver refuses `follow`.
- Tokens, passwords and keys in an answer are told to the core, which masks them in logs, records and errors.
- A web page instead of an answer is the sign-in of a proxy, so it is `auth`.

## The fake

`ScriptedArgoCd` answers from `fixtures/<capability>.json`. The answers there were written by hand from the documentation of the service.

## A test against the real service

`tests/test_live.py` only reads. It is skipped without `SKEIN_ARGOCD_TEST_URL` and `SKEIN_ARGOCD_TEST_TOKEN`.
