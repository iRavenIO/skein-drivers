# Tasks: building the first drivers

Result: two driver packages, `skein-drivers-files` 0.1.0 and `skein-drivers-model` 0.1.0 (OpenAI, then Anthropic), tested without network, on the core's version 0.2.0.

**Before the first task:** the core's Stage 11 must be done (`../Skein/tasks/STATUS.md` all ticked, `git -C ../Skein tag --list v0.2.0` prints the tag). If it is not, stop and finish it first.

## The stages

| Stage | File | Result |
|---|---|---|
| 1 | [01-setup.md](01-setup.md) | the workspace, two empty packages, `make check`, CI |
| 2 | [02-files.md](02-files.md) | the `files` driver |
| 3 | [03-model-openai.md](03-model-openai.md) | the `Model` contract, schemas, the OpenAI implementation |
| 4 | [04-anthropic.md](04-anthropic.md) | the Anthropic implementation |
| 5 | [05-finish.md](05-finish.md) | docs in sync, versions 0.1.0, tags |
| 6 | [06-large.md](06-large.md) | `index`, `slice`, `read_range`, snapshots: `files` 0.2.0. Starts only after the core's Stage 12 (0.3.0). |

Progress is tracked in [STATUS.md](STATUS.md).

## Working rules

The working rules of the core apply here unchanged: read `../Skein/tasks/README.md`, sections "Order", "What done means", "The docs are the specification", "When something is unclear or wrong", "Tests". Differences:

- The specification is `docs/` of **this** repository, plus `../Skein/docs/` for everything about drivers, settings and services (`08`, `10`, `17`).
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
