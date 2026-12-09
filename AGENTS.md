# Instructions for coding agents

This repository holds the first real drivers of [Skein](https://github.com/iRavenIO/Skein): `files` and `model` (OpenAI, then Anthropic). It is planned, not built: no code exists yet.

## Where this fits

Across repositories (order of work, shared rules, prerequisites): see [../AGENTS.md](../AGENTS.md). The core (`../Core`) must be at version 0.2.0 first.

## Start here

1. Check that `../Core/tasks/STATUS.md` is fully ticked. If not, finish the core first.
2. Read `README.md`, `CONTRIBUTING.md`, then `docs/layout.md`, `docs/files.md`, `docs/model.md`. Then, in the core, `docs/08-drivers.md`, `docs/10-security.md`, `docs/17-settings-and-services.md`, `docs/18-interface-and-packages.md` and `docs/19-large-sources.md`. The docs are the specification.
3. Read `tasks/README.md`. Follow its rules exactly.
4. Open `tasks/STATUS.md`, take the first unchecked task, do it.
5. Repeat until every task is checked.

## The short version of the rules

- One task at a time, in order. Done means its "Done when" commands pass.
- The docs decide. If code and docs disagree, the code is wrong.
- Never weaken or delete a test to make it pass. No test uses the network unless it is marked `live`.
- A driver never imports or calls another driver.
- Every package passes `skein lint` and has an up-to-date wiki page (`skein docs`). New packages come from `scripts/new.py`.
- After each task: `make check`, tick it in `tasks/STATUS.md`, write `tasks/reports/T<id>.md`, commit with the task id first.
- Unclear or wrong design: take the smallest decision that fits the docs, record it in `docs/DECISIONS.md`, continue.

## Commands

```console
uv sync --all-extras
make check
uv run pytest packages/files -q
uv run pytest packages/model -q
uv run pytest -m live -q        # real APIs; needs SKEIN_DRIVERS__MODEL__API_KEY and SKEIN_DRIVERS__MODEL__MODEL
```
