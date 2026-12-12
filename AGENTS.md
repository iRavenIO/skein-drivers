# Instructions for coding agents

This repository holds the first real drivers of [Skein](https://github.com/iRavenIO/Skein): `files`, `model` (OpenAI, Anthropic, MiniMax), `speech` (OpenAI, MiniMax) and `search`. It is built: version 0.1.0 of `skein-drivers-files` and `skein-drivers-search`, and version 0.2.0 of `skein-drivers-model` (OpenAI, Anthropic and MiniMax: images, tools, embeddings, and the `speech` driver; see [CHANGELOG.md](CHANGELOG.md), [docs/providers.md](docs/providers.md) and `tasks/STATUS.md`). What comes next is not planned: stop and ask before starting it.

## Where this fits

Across repositories (order of work, shared rules, prerequisites): see [../AGENTS.md](../AGENTS.md). The core (`../Core`) must be at version 0.2.1 first.

## Start here

1. Check that `../Core/tasks/STATUS.md` is fully ticked. If not, finish the core first.
2. Read `README.md`, `CONTRIBUTING.md`, then `docs/layout.md`, `docs/files.md`, `docs/providers.md`, `docs/model.md`, `docs/speech.md`, `docs/search.md`. Then, in the core, `docs/04-feature-language.md`, `docs/08-drivers.md`, `docs/10-security.md`, `docs/17-settings-and-services.md`, `docs/18-interface-and-packages.md`, `docs/19-large-sources.md` and `docs/20-language-0.2.1.md`. The docs are the specification.
3. Read `tasks/README.md`. Follow its rules exactly.
4. Open `tasks/STATUS.md`, take the first unchecked task, do it.
5. Repeat until every task is checked.

## The short version of the rules

- One task at a time, in order. Done means its "Done when" commands pass.
- The docs decide. If code and docs disagree, the code is wrong.
- Never weaken or delete a test to make it pass. No test uses the network unless it is marked `live`.
- A driver never imports or calls another driver.
- Drivers do the data work, inside jobs on workers; the engine never reads or writes data.
- Feature files use the core's language of 0.2.1 (keywords in capitals, `{…}` values, `[…]` names).
- Every package passes `skein lint` and has an up-to-date wiki page (`skein docs`). New packages come from `scripts/new.py`.
- After each task: `make check`, tick it in `tasks/STATUS.md`, write `tasks/reports/T<id>.md`, commit with the task id first.
- Unclear or wrong design: take the smallest decision that fits the docs, record it in `docs/DECISIONS.md`, continue.

## Commands

```console
uv sync --all-extras
make check
uv run pytest packages/files -q
uv run pytest packages/model -q
uv run pytest packages/search -q
uv run pytest -m live -q        # real APIs; needs SKEIN_DRIVERS__MODEL__API_KEY and SKEIN_DRIVERS__MODEL__MODEL
```
