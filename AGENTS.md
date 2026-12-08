# Instructions for coding agents

This repository holds the first real drivers of [Skein](https://github.com/iRavenIO/Skein): `files` and `model` (OpenAI, then Anthropic). It is planned, not built: no code exists yet.

## Where this fits

Three repositories, built in this order, cloned side by side:

1. `../Skein`: the core. Its Stage 11 (version 0.2.0: settings and services) must be done before anything here.
2. **here**: the drivers.
3. `../skein-steps`: steps that use these drivers, and an example project.

## Start here

1. Check that `../Skein` exists and `git -C ../Skein tag --list v0.2.0` prints `v0.2.0`. If not, go to `../Skein` and follow its `AGENTS.md` first.
2. Read `README.md`, `CONTRIBUTING.md`, then `docs/layout.md`, `docs/files.md`, `docs/model.md`. Then, in the core, `docs/08-drivers.md`, `docs/10-security.md`, `docs/17-settings-and-services.md`, `docs/18-interface-and-packages.md` and `docs/19-large-sources.md`. The docs are the specification.
3. Read `tasks/README.md`. Follow its rules exactly.
4. Open `tasks/STATUS.md`, take the first unchecked task, do it.
5. Repeat until Stage 5 is checked, then go on in `../skein-steps`. Stage 6 waits for the core's Stage 12 (version 0.3.0); the order across the three repositories is in `../Skein/AGENTS.md`.

## The short version of the rules

- One task at a time, in order. Done means its "Done when" commands pass.
- The docs decide. If code and docs disagree, the code is wrong.
- Never weaken or delete a test to make it pass. No test uses the network unless it is marked `live`.
- A driver never imports or calls another driver.
- Every package passes `skein lint` and has an up-to-date wiki page (`skein docs`). New packages come from `scripts/new.py`.
- A change the core needs is made in `../Skein`, with its own test and commit there.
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
