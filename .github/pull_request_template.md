## What this changes

<!-- One or two sentences. Which driver, which capabilities or implementations. -->

## Checklist

- [ ] Contract capabilities have docstrings, type hints and the right flags (`read_only`, `idempotent`, or neither).
- [ ] Implementations raise `DriverError` with the right `retryable`, use `self.config`/`self.log`/`self.metrics`, and call no other driver.
- [ ] Secrets are `setting(secret=True)` and appear in no log, error or file.
- [ ] `fixtures/<name>.yaml` covers every capability; the fake passes `contract_suite`.
- [ ] Tests use no network (real calls only in tests marked `live`).
- [ ] `uv run skein docs packages/* --out wiki/` was run; the wiki diff is in this PR.
- [ ] `make check` passes.
- [ ] No contract change that breaks existing steps. If there is one, it is explained here and needs a new interface version.
