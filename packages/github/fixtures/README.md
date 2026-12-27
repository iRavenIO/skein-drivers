# The answers of the fake

`ScriptedGitHub` answers from the files here.

## Contents

| File | What it is |
|---|---|
| [github.yaml](github.yaml) | An empty answer for every capability. `skein lint` needs it; the generator writes it |
| `<capability>.json` | The recorded answer of one capability |

## Rules here

- Write an answer by hand from the documentation of the service. Never copy one from a real account.
- An answer has the shape the capability gives: a list with all pages joined, not one page.
- The repository in `repos_get.json` is the one of the pull request that `pulls_create.json` opens: the same address and default branch. A test checks it.
- No secrets.

How the fake reads them: [docs/openapi.md](../../../docs/openapi.md#the-fake).
