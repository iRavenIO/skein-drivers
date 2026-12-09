# Stage 2 · The `files` driver

Result: `skein_drivers_files` with the `Files` contract and `LocalFiles`, every format, streamed reading, atomic writing, settings, log and metrics.

Read first: [docs/files.md](../docs/files.md) completely, `../Core/docs/08-drivers.md`, `../Core/docs/17-settings-and-services.md`.

---

### T2.1 · The contract and its fake

Build:
- `contract.py`: `Files` exactly as in docs/files.md, and `RowWriter` (a class with `write`, `write_many`, `count`, `__enter__`, `__exit__`; the contract's `writer` returns it).
- `fixtures/files.yaml`: a fake script for `read`, `rows`, `exists`, `list` and `write`.
- `__init__.py` exports `Files`, `RowWriter`, `batched`, and keeps `SKEIN_INTERFACE = 0`.
- The template's `echo` capability, `LocalFiles` stand-in and fixture are replaced, not kept beside the real ones.
- `batched(items, size)`: like `itertools.batched`, tuples, the last one may be shorter; `size < 1` raises `ValueError`.

Details:
- The core's `contract_suite` checks return types with sample arguments. `rows` is typed `Iterable[Any]` and `writer` returns `RowWriter`. If the suite cannot handle either, record which capability it skips and why in `docs/DECISIONS.md`, and test that capability separately; do not weaken the suite in the core.
- `Files.contract()` lists the six capabilities with the flags of docs/files.md: test it.

Tests: the contract's capabilities and flags; the fake answers from the script; `batched`.

Done when:
```console
uv run pytest packages/files -q
uv run skein lint packages/files
make check
```

---

### T2.2 · Formats

Read: [docs/files.md · Formats](../docs/files.md#formats).

Build:
- `formats.py`: `detect(path, format) -> str`; for each format a reader of the whole file, an item iterator, and a writer of the whole value, working on open text streams (no paths), so they are testable alone. JSON items use `ijson.items(stream, at)`.

Details:
- `ijson` works on bytes or text; pass the stream so that `encoding` applies. Choose the fastest available ijson backend automatically (its default).
- csv and tsv use the `csv` module with `newline=""`.
- Every parse error becomes a `FormatError(message, line)`; the driver turns it into `DriverError(retryable=False)` in T2.3.

Tests: every row of the formats table in both directions; `at` with a nested prefix; a 50 MB generated JSON array is streamed with memory under 50 MB more than at the start (use `tracemalloc`; generate the file in `tmp_path`); a broken JSONL line reports its line number; unicode in every format; csv columns in order of first appearance; text with and without a final newline.

Done when:
```console
uv run pytest packages/files -q -k format
uv run skein lint packages/files
make check
```

---

### T2.3 · `LocalFiles`

Read: [docs/files.md · Streaming](../docs/files.md#streaming), [Paths](../docs/files.md#paths), [Settings](../docs/files.md#settings), [Errors](../docs/files.md#errors), [Log and metrics](../docs/files.md#log-and-metrics).

Build:
- `local.py`: `LocalFiles(Files)` with `Config(Settings)`: `root`, `encoding`.
- Atomic `write` and `writer` (temporary file in the target folder, `fsync`, `os.replace`).
- Log records and metrics as in the docs, through `self.log` and `self.metrics`.

Details:
- `self.project_root` and `self.config` are set by the core before a capability runs. In unit tests, build the driver and set them by hand with a small helper in `tests/conftest.py`.
- `rows` counts `files_rows_read` as it yields, so a step that stops early counts only what it read.
- A `RowWriter` that is never closed leaves no target file and no temporary file once garbage collected (`weakref.finalize`).

Tests: each capability; relative and absolute paths; `root` setting; parent folders created; atomic replace keeps the old file on an exception inside the `with`; `list` with `**`; each error row; log records carry `driver` and `fields`; metrics; the core's `contract_suite` passes for `LocalFiles` and for the fake.

Done when:
```console
uv run pytest packages/files -q
uv run skein lint packages/files
make check
```

---

### T2.4 · A feature that uses it

Build:
- `packages/files/tests/project/`: a small Skein project (`skein.toml`, `features/copy.feature` in the language of core 0.2.1, `steps/copy.py`, `data/in.csv`) whose one step streams `data/in.csv` into `out/rows.jsonl` with `rows` and `writer`, and returns the count.
- A test that runs it with `skein.testing.run_feature`, with the binding `use = "skein_drivers_files:LocalFiles"` and `root` set through `settings=`.

Tests: the output file; the count output; the run log (`Run.log`) has the driver's records with `driver = "files"`; `files_rows_read` in the run metrics; resume of a run interrupted after the step re-runs it (safe step) and gives the same file.

Done when:
```console
uv run pytest packages/files -q -k feature
uv run skein lint packages/files
make check
```
