# The answers of the fake

`ScriptedConfluence` answers from the files here.

## Contents

| File | What it is |
|---|---|
| [confluence.yaml](confluence.yaml) | An empty answer for every capability. `skein lint` needs it; the generator writes it |
| `<capability>.json` | The recorded answer of one capability |

## Rules here

- Write an answer by hand from the documentation of the service. Never copy one from a real account.
- An answer has the shape the capability gives: a list with all pages joined, not one page.
- No secrets.

How the fake reads them: [docs/openapi.md](../../../docs/openapi.md#the-fake).
