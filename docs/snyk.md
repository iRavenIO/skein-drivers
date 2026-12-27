# Snyk

Package `skein-drivers-snyk`, import `skein_drivers_snyk`. It calls the Snyk REST API. The older API, V1, is not part of it.

It is not tried live: no account was used and no service was called.

## The description

OpenAPI 3.0.3, version `2026-09-09` of the Snyk REST API, from <https://api.snyk.io/rest/openapi/2026-09-09>, fetched on 2026-12-25 and cut to its facts ([why](foreign-files.md)). It is in `vendor/`.

## Settings

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of your region, ending in `/rest` | `https://api.snyk.io/rest` |
| `token` | A secret: an API key, or a token of OAuth with `auth: bearer` | none |
| `auth` | `token` (the header is `Authorization: token <key>`), `bearer` or `none` | `token` |
| `api_version` | Sent as `version` with every request; a step does not name it | `2026-09-09` |

The other settings are those of every generated driver ([openapi.md](openapi.md#settings)).

## Flags

They follow the method: `GET` is `read_only`, `DELETE` is `idempotent`, `POST` and `PATCH` have none. The description has no `PUT`.

## Lists

- The driver follows `links.next`, only on the same host, at most `max_pages` pages. `limit` is `page_size`, rounded down to a multiple of 10, at most 100.
- The audit logs page with `cursor`, the issues of a package with `offset`.
- Twelve lists of filter values and fields have no next address. The driver asks for up to 100 entries and warns when it gets that many.

## Secrets

A client secret, an access token or an API key in an answer is told to the core, which masks it in logs, records and errors.

## The fake

`ScriptedSnyk` answers from `fixtures/<capability>.json`. The answers there were written by hand from the documentation of the service.

## A test against the real service

`tests/test_live.py` only reads. It is skipped without `SKEIN_SNYK_TEST_ORGANIZATION` and `SKEIN_SNYK_TEST_TOKEN`.
