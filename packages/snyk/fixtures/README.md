# The answers of the fake

`ScriptedSnyk` answers from the files here.

## Contents

| File | What it is |
|---|---|
| [snyk.yaml](snyk.yaml) | An empty answer for every capability. `skein lint` needs it; the generator writes it |
| [list_orgs.json](list_orgs.json) | The answer of `list_orgs` |
| [list_org_projects.json](list_org_projects.json) | The answer of `list_org_projects` |
| [list_org_issues.json](list_org_issues.json) | The answer of `list_org_issues` |

## Rules here

- Write an answer by hand from the documentation of the service. Never copy one from a real account.
- An answer has the shape the capability gives: a list with all pages joined, not one page.
- No secrets.

How the fake reads them: [docs/openapi.md](../../../docs/openapi.md#the-fake).
