# The answers of the fake

`ScriptedArgoWorkflows` answers from the files here.

## Contents

| File | What it is |
|---|---|
| [argoworkflows.yaml](argoworkflows.yaml) | An empty answer for every capability. `skein lint` needs it; the generator writes it |
| [workflow_service_list_workflows.json](workflow_service_list_workflows.json) | The answer of `workflow_service_list_workflows` |
| [workflow_service_get_workflow.json](workflow_service_get_workflow.json) | The answer of `workflow_service_get_workflow` |
| [workflow_service_submit_workflow.json](workflow_service_submit_workflow.json) | The answer of `workflow_service_submit_workflow` |

## Rules here

- Write an answer by hand from the documentation of the service. Never copy one from a real account.
- An answer has the shape the capability gives: a list with all pages joined, not one page.
- No secrets.

How the fake reads them: [docs/openapi.md](../../../docs/openapi.md#the-fake).
