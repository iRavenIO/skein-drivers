# The answers of the fake

`ScriptedAzureDevops` answers from the files here.

## Contents

| File | What it is |
|---|---|
| [azuredevops.yaml](azuredevops.yaml) | An empty answer for every capability. `skein lint` needs it; the generator writes it |
| [pull_requests_get_pull_requests.json](pull_requests_get_pull_requests.json) | The answer of `pull_requests_get_pull_requests` |
| [work_items_get_work_item.json](work_items_get_work_item.json) | The answer of `work_items_get_work_item` |
| [work_items_create.json](work_items_create.json) | The answer of `work_items_create` |
| [runs_get.json](runs_get.json) | The answer of `runs_get` |

## Rules here

- Write an answer by hand from the documentation of the service. Never copy one from a real account.
- An answer has the shape the capability gives: a list with all pages joined, not one page.
- No secrets.

How the fake reads them: [docs/openapi.md](../../../docs/openapi.md#the-fake).
