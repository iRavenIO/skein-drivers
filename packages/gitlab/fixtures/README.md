# The answers of the fake

`ScriptedGitLab` answers from the files here.

## Contents

| File | What it is |
|---|---|
| [gitlab.yaml](gitlab.yaml) | An empty answer for every capability. `skein lint` needs it; the generator writes it |
| `<capability>.json` | The recorded answer of one capability |

## Rules here

- Write an answer by hand from the documentation of the service. Never copy one from a real account.
- An answer has the shape the capability gives: a list with all pages joined, not one page.
- The project in `get_projects_by_id.json` is the one of the merge request that `post_projects_merge_requests.json` opens: the same id, address and default branch. A test checks it.
- No secrets.

How the fake reads them: [docs/openapi.md](../../../docs/openapi.md#the-fake).
