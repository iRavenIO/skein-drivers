# Azure DevOps

Package `skein-drivers-azure-devops`, import `skein_drivers_azure_devops`. It calls Azure DevOps: the areas Git, work item tracking and pipelines, 207 operations, also those under `x-ms-paths`.

It is not tried live: no account was used and no service was called.

## The description

Swagger 2.0, version 7.1, three files of <https://github.com/MicrosoftDocs/vsts-rest-api-specs> (`git`, `wit`, `pipelines`), in `vendor/`, fetched on 2026-12-25.

The licence: the repository has the MIT licence (copied to `vendor/LICENSE`). Each file names "Microsoft Software License Terms" with a link that today leads to a page about .NET, so those terms could not be read.

## Settings

| Setting | What it is | Default |
|---|---|---|
| `base_url` | The address of Azure DevOps | `https://dev.azure.com` |
| `token` | A secret: a personal access token alone, without a colon | none |
| `auth` | `basic` (a personal access token) or `bearer` (a token of Microsoft Entra that you have) | `basic` |
| `api_version` | Sent as `api-version`; the preview operations add `-preview.N` | `7.1` |

Every capability takes `organization`. The other settings are those of every generated driver ([openapi.md](openapi.md#settings)). Microsoft ends its global tokens on 27 January 2027 and advises Microsoft Entra; the driver does not sign in there itself.

## Files

`ctx.drivers.azure_devops.api_download("/acme/shop/_apis/git/repositories/app/items", "README.md", query={"path": "/README.md", "$format": "octetStream", "api-version": "7.1"})` saves a file and gives its `path`, `size` and `sha256`. An answer to a `POST` that is a file is only kept in memory ([openapi.md](openapi.md#files)).

## Flags

They follow the method, with no exception. `wiql_query_by_wiql` only reads but is a `POST`: it has no flag, and a dry run skips it.

## Lists

- The driver follows the header `x-ms-continuationtoken`, `$skip` with `$top`, or the token in the answer, at most `max_pages` pages.
- A caller who gives `top` gets one request.
- The content of a file or an attachment is never read as a list.

## Errors

A token that is not valid is answered with status 203 or a redirect to a page to sign in. Both are `auth`.

## The fake

`ScriptedAzureDevops` answers from `fixtures/<capability>.json`. The answers there were written by hand from the documentation of the service.

## A test against the real service

`tests/test_live.py` only reads. It is skipped without `SKEIN_AZURE_DEVOPS_TEST_ORGANIZATION` and `SKEIN_AZURE_DEVOPS_TEST_TOKEN`.
