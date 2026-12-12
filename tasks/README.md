# Tasks: building the first drivers

Result: three driver packages, `skein-drivers-files` 0.1.0 (with large sources), `skein-drivers-model` 0.1.0 (OpenAI, then Anthropic) and `skein-drivers-search` 0.1.0, tested without network, on the core's version 0.2.1.

**Before the first task:** the core's Stages 11 to 13 must be done (`../Core/tasks/STATUS.md` all ticked, `uv run --directory ../Core skein --version` prints `skein 0.2.1 (interface 0)`). If it is not, stop and finish it first. Feature files in this repository use the core's language of 0.2.1 ([core docs/20](https://github.com/iRavenIO/Skein/blob/main/docs/20-language-0.2.1.md)): keywords in capitals, `{…}` for values, `[…]` for names, outlines with `PER` instead of `Each`.

## The stages

| Stage | File | Result |
|---|---|---|
| 1 | [01-setup.md](01-setup.md) | the workspace, two empty packages, `make check`, CI |
| 2 | [02-files.md](02-files.md) | the `files` driver |
| 3 | [03-large.md](03-large.md) | large sources: `index`, `slice`, `read_range`, snapshots |
| 4 | [04-model-openai.md](04-model-openai.md) | the `Model` contract, schemas, the OpenAI implementation |
| 5 | [05-anthropic.md](05-anthropic.md) | the Anthropic implementation |
| 6 | [06-search.md](06-search.md) | the `search` driver |
| 7 | [07-finish.md](07-finish.md) | docs in sync, versions 0.1.0, tags |
| 8 | [08-media.md](08-media.md) | features, images as input (OpenAI, Anthropic, MiniMax), the `speech` driver (OpenAI, MiniMax) |
| 9 | [09-minimax.md](09-minimax.md) | structured answers on MiniMax |
| 10 | [10-more.md](10-more.md) | tool calling, embeddings, text to speech |
| 11 | [11-finish.md](11-finish.md) | `skein-drivers-model` 0.2.0 |

Progress is tracked in [STATUS.md](STATUS.md).

## Working rules

The working rules of the core apply here unchanged: read `../Core/tasks/README.md`, sections "Order", "What done means", "The docs are the specification", "When something is unclear or wrong", "Tests". Differences:

- The specification is `docs/` of **this** repository, plus `../Core/docs/` for everything about drivers, settings and services (`08`, `10`, `17`), and the language of features (`20`, then `04` once the core's T13.14 has rewritten it).
- Record decisions in `docs/DECISIONS.md` of this repository (create it in T1.1 with the heading "Decisions made during implementation" and a table: question, decision, task).
- A change the core needs (a bug, a missing hook) is made **in the core**, as its own commit there with a test, and recorded in the core's `docs/DECISIONS.md`. Never copy core code here or patch around it.
- Commit messages start with the task id: `T2.3: stream JSON with ijson`.
- Each task writes a short report in `tasks/reports/T<id>.md`: what was built, which tests, decisions, anything left.

## The task template

```text
### T<stage>.<n> · Title
Read:       the doc sections that specify it
Build:      files, classes, functions
Details:    decisions that the docs leave to the implementation
Tests:      what to test
Done when:  commands that must succeed
```
