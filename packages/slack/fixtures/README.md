# The answers of the fake

`ScriptedSlack` answers from the files here.

## Contents

| File | What it is |
|---|---|
| [slack.yaml](slack.yaml) | A short answer for every capability, and the arguments that the checks before a call need. `skein lint` uses it |
| `<capability>.json` | The recorded answer of one capability |

## Rules here

- Write an answer by hand from [Slack's reference](https://docs.slack.dev/reference/methods). Never copy one from a real workspace.
- An answer has the shape the capability gives: a list with all pages joined, not one page.
- No secrets.

How the fake reads them: [docs/openapi.md](../../../docs/openapi.md#the-fake).
