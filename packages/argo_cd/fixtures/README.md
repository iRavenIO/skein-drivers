# The answers of the fake

`ScriptedArgoCd` answers from the files here.

## Contents

| File | What it is |
|---|---|
| [argocd.yaml](argocd.yaml) | An empty answer for every capability. `skein lint` needs it; the generator writes it |
| [application_service_list.json](application_service_list.json) | The answer of `application_service_list` |
| [application_service_get.json](application_service_get.json) | The answer of `application_service_get` |
| [application_service_sync.json](application_service_sync.json) | The answer of `application_service_sync` |

## Rules here

- Write an answer by hand from the documentation of the service. Never copy one from a real account.
- An answer has the shape the capability gives: a list with all pages joined, not one page.
- No secrets.

How the fake reads them: [docs/openapi.md](../../../docs/openapi.md#the-fake).
