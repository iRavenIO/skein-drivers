# Adding a driver

A driver is how a Skein step reaches the outside world. Each driver is one package in `packages/`, with a **contract** (what it can do, no I/O) and one or more **implementations** (how). The rules come from the core: [docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md), [docs/17](https://github.com/iRavenIO/Skein/blob/main/docs/17-settings-and-services.md), [docs/18](https://github.com/iRavenIO/Skein/blob/main/docs/18-interface-and-packages.md).

## Steps

1. **Create the package** from the template:
   ```console
   uv run python scripts/new.py driver slack
   ```
   This gives `packages/slack/` with `Slack` (contract), `LocalSlack` (implementation), `fixtures/slack.yaml`, tests and a README. It already passes `make check`.
   For a service with an OpenAPI description, `--generated <description>` writes the contract from it, with a driver and a fake. Read [docs/openapi.md](docs/openapi.md); it replaces steps 3 to 5.
2. **Add it to the workspace.** `packages/*` are members already. In `pyproject.toml`, add the package to `dev`, to `[tool.uv.sources]`, to `known-first-party`, to `mypy_path` and to the strict modules of mypy; in `tests/test_versions.py`, add its version. Add a row to `packages/README.md` and an entry to `CHANGELOG.md`. Then run `uv sync --all-extras` and `make fmt`.
3. **Write the contract** in `contract.py`. One method per capability, each with:
   - `@capability(read_only=True)` if it changes nothing, `@capability(idempotent=True)` if doing it twice is the same as once, `@capability()` otherwise. This decides whether steps that use it are retried and re-run on resume. When unsure, use `@capability()`.
   - a docstring, and type hints on every parameter and the return value;
   - no body (`raise NotImplementedError`), no imports beyond `skein` and the standard library.
4. **Write the implementation** in its own module. It does the data work itself and may run on any worker: no assumption that it runs where the engine runs, no state between jobs except a cache it can rebuild. Settings go in a nested `Config(Settings)` with a `doc` for every field; secrets use `setting(secret=True)` and come only from the environment. Use `self.config`, `self.log`, `self.metrics`, `self.project_root`; never call another driver, never import another driver package. Raise `DriverError(message, retryable=...)`: `False` when trying again cannot help.
5. **Write the fake script** `fixtures/<name>.yaml` with an answer for each capability.
6. **Write tests**: the fake passes `contract_suite`; every capability of every implementation, with `driver_for_test`; errors and their `retryable`; settings; no network (mock HTTP with the `MockTransport` of the HTTP package the SDK imports, `httpx2` for OpenAI and Anthropic; real calls only in tests marked `live`).
7. **Write `docs/<name>.md`** if the driver needs more explanation than its docstrings: formats, limits, provider details. Optional notes for the wiki page go in `wiki/driver-<name>.extra.md`.
8. **Write the README of the package.** The copy has the order that every README here has: the logo, one sentence, the smallest flow that runs, its output, the files of the flow, then the headings `Install`, `Settings`, `What is here`, `Test it`, `Not finished` and `Documents`. What only your driver has stands between `Settings` and `Test it`. Write the sentence, and put a flow that shows your driver in place of the one of the template. If the driver needs a service, the command names a fake. Then run the flow and write its output into the page:
   ```console
   uv run python scripts/readme.py packages/slack
   ```
9. **Generate the wiki page** and check everything:
   ```console
   uv run skein docs packages/* --out wiki/
   make check
   ```
10. **Open a pull request.** Run `make check` first: it is the gate. GitHub runs it again on the pull request. Fill in the template.

## Versions and the interface

Every package declares `SKEIN_INTERFACE = 1` and depends on `skein-core>=0.9,<2`. A package that uses something the core got later names that version instead, such as `skein-core>=0.10.0,<2`. From interface 1 on the core only adds, so this stays. The version of a package is its own and does not follow the interface ([docs/18 of the core](https://github.com/iRavenIO/Skein/blob/main/docs/18-interface-and-packages.md)).

A change to an existing **contract** that can break steps (a removed or renamed capability, a changed signature, weaker flags) is written in `CHANGELOG.md` as "Changed". Before 1.0 it needs a new minor version of the package, from 1.0 on a new major one. Adding a capability or an optional argument does not break anything.

## Before a release

Run the live tests of Anthropic and MiniMax with your own keys. Load them in the same command, and never write a key into a file:

```console
SKEIN_DRIVERS__CLAUDE__API_KEY="<key>" \
SKEIN_DRIVERS__CLAUDE__MODEL="<a model>" \
SKEIN_DRIVERS__MINIMAX__API_KEY="<key>" \
SKEIN_DRIVERS__MINIMAX__MODEL="<a model>" \
make live
```

`packages/model/tests/test_live_media.py` lists the variables of every live test. A test without its variables is skipped. Write in `CHANGELOG.md` which tests ran, with which model, and which were skipped. The OpenAI classes are marked "not tested live".

## What CI checks

| Check | Command |
|---|---|
| a changed package has a new version | `python scripts/versions.py`, which compares with the last tag |
| style and types | `ruff check`, `ruff format --check`, `mypy` |
| tests, no network | `pytest -m "not live"` |
| the interface rules `L001` to `L028` | `skein lint packages/* templates/*` |
| wiki pages up to date | `skein docs packages/* --out wiki/ --check` |
| public lock file | `tests/test_lock_file.py` |
| each README begins with a flow that runs and gives the output on the page, and has the same headings | `tests/test_readmes.py` |
| no colour, no picture but the logo, diagrams with the class lines of the design, no escape code outside the core's `skein.look` | `tests/test_design.py` |
