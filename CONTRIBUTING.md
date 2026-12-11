# Adding a driver

A driver is how a Skein step reaches the outside world. Each driver is one package in `packages/`, with a **contract** (what it can do, no I/O) and one or more **implementations** (how). The rules come from the core: [docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md), [docs/17](https://github.com/iRavenIO/Skein/blob/main/docs/17-settings-and-services.md), [docs/18](https://github.com/iRavenIO/Skein/blob/main/docs/18-interface-and-packages.md).

## Steps

1. **Create the package** from the template:
   ```console
   uv run python scripts/new.py driver slack
   ```
   This gives `packages/slack/` with `Slack` (contract), `LocalSlack` (implementation), `fixtures/slack.yaml`, tests and a README. It already passes `make check`.
2. **Add it to the workspace**: nothing to do, `packages/*` are members. Run `uv sync --all-extras`.
3. **Write the contract** in `contract.py`. One method per capability, each with:
   - `@capability(read_only=True)` if it changes nothing, `@capability(idempotent=True)` if doing it twice is the same as once, `@capability()` otherwise. This decides whether steps that use it are retried and re-run on resume. When unsure, use `@capability()`.
   - a docstring, and type hints on every parameter and the return value;
   - no body (`raise NotImplementedError`), no imports beyond `skein` and the standard library.
4. **Write the implementation** in its own module. It does the data work itself and may run on any worker: no assumption that it runs where the engine runs, no state between jobs except a cache it can rebuild. Settings go in a nested `Config(Settings)` with a `doc` for every field; secrets use `setting(secret=True)` and come only from the environment. Use `self.config`, `self.log`, `self.metrics`, `self.project_root`; never call another driver, never import another driver package. Raise `DriverError(message, retryable=...)`: `False` when trying again cannot help.
5. **Write the fake script** `fixtures/<name>.yaml` with an answer for each capability.
6. **Write tests**: the fake passes `contract_suite`; every capability of every implementation, with `driver_for_test`; errors and their `retryable`; settings; no network (mock HTTP with the `MockTransport` of the HTTP package the SDK imports, `httpx2` for OpenAI and Anthropic; real calls only in tests marked `live`).
7. **Write `docs/<name>.md`** if the driver needs more explanation than its docstrings: formats, limits, provider details. Optional notes for the wiki page go in `wiki/driver-<name>.extra.md`.
8. **Generate the wiki page** and check everything:
   ```console
   uv run skein docs packages/* --out wiki/
   make check
   ```
9. **Open a pull request.** CI runs the same checks. Fill in the template.

## Versions and the interface

Every package declares `SKEIN_INTERFACE = 0` and has a major version equal to it (`0.x`). Do not change either by hand: when the core's interface changes, every package in this repository moves to the next major version together ([docs/18 · Versions follow the interface](https://github.com/iRavenIO/Skein/blob/main/docs/18-interface-and-packages.md#versions-follow-the-interface)).

A change to an existing **contract** that can break steps (a removed or renamed capability, a changed signature, weaker flags) is a new major version of that package, which needs the next interface. Adding a capability or an optional argument is not.

## What CI checks

| Check | Command |
|---|---|
| style and types | `ruff check`, `ruff format --check`, `mypy` |
| tests, no network | `pytest -m "not live"` |
| the interface rules `L001`–`L026` | `skein lint packages/* templates/*` |
| wiki pages up to date | `skein docs packages/* --out wiki/ --check` |
| public lock file | `tests/test_lock_file.py` |
