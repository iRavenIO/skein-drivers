# Stage 6 · Large sources: `index`, `slice`, `read_range`

Result: `skein-drivers-files` 0.2.0 with the three capabilities and the `snapshot` setting of [docs/files.md · Large sources](../docs/files.md#large-sources-version-020-of-this-package), on core 0.3.0.

**Before the first task:** `../Skein` Stage 12 is done (`git -C ../Skein tag --list v0.3.0` prints the tag). If not, go there first.

Read first: [docs/files.md](../docs/files.md) (all of it), `../Skein/docs/19-large-sources.md`, `../Skein/tasks/12-v0.3.0.md` (for the `Rows`, `Slice`, `Chunk` values the core now has).

---

### T6.1 · The contract and the fake

Build:
- The three capabilities in `contract.py`, exactly as in the doc.
- `fixtures/files.yaml`: answers for `index`, `slice`, `read_range`.
- `pyproject.toml`: `skein>=0.3,<1`.

Tests: flags (`index` idempotent; `slice`, `read_range` read-only); `contract_suite` for the fake; `skein lint packages/files` passes.

Done when:
```console
uv run pytest packages/files -q
uv run skein lint packages/files
make check
```

---

### T6.2 · Cloning

Build: `skein_drivers_files/clone.py`: `clone(src, dst) -> bool`: Linux `FICLONE` ioctl (`fcntl.ioctl(dst_fd, 0x40049409, src_fd)`), macOS `clonefile` through `ctypes` (`libSystem.dylib`), otherwise or on any `OSError` `False` and no file left at `dst`.

Details:
- This duplicates nothing in the core: the core's run store clones byte sources for `Each`, this clones list files for `index`. If the core already exposes a public helper for it after Stage 12, use that instead and record the decision.

Tests: the fallback everywhere; a real clone where the file system supports it, skipped elsewhere with the reason; after a clone, writing the original leaves the clone unchanged.

Done when:
```console
uv run pytest packages/files -q -k clone
make check
```

---

### T6.3 · `index`

Read: [docs/files.md · index](../docs/files.md#index).

Build: `LocalFiles.index`, with the record finders per format in `formats.py` working on a binary stream and reporting each record's start offset; the offsets writer; the snapshot (clone, or copy while reading, or JSONL for json/yaml); SHA-256 during the same read.

Details:
- A csv/tsv record ends at a newline outside quotes; a quote still open at the end of a line is the multi-line error.
- Read in blocks of 1 MiB; offsets are written in blocks too. Memory must not grow with the file.
- Line endings `\n` and `\r\n` both work; offsets point to the first byte of the record.

Tests: every format; `at` with a nested prefix; header; empty files (count 0); a file without a final newline; `\r\n`; unicode; the multi-line error with its line; a broken jsonl line; idempotency; `snapshot: false`; a generated 2 GB jsonl file is indexed with memory under 100 MB more than at the start (`tracemalloc`; mark the test `slow` and run it once by hand, report the time in the task report); a 200 MB file in the normal suite.

Done when:
```console
uv run pytest packages/files -q -k index
make check
```

---

### T6.4 · `slice` and `read_range`

Read: [docs/files.md · slice, read_range](../docs/files.md#slice).

Build: both capabilities with the change check, the seek, and parsing.

Tests: slices at the start, middle and end; the last partial slice; a slice of a json file indexed through its JSONL copy; header applied to csv rows; a changed original with `snapshot: false` fails without retry; with a snapshot, a changed original does not matter; byte ranges at the edges; the change check for chunks; reading row 9 000 000 of a 10 000 000-row file does not read the rows before it (count bytes read with a wrapper around the file object).

Done when:
```console
uv run pytest packages/files -q
make check
```

---

### T6.5 · A feature over a large file, docs, version

Build:
- `packages/files/tests/project/`: a feature that indexes a generated 100 000-row CSV and runs `Each part in {…} run "…"` with `In batches of 10000`, each pass counting its rows with `slice` and returning a small `File`; and a feature that runs `Each piece in {…}` over a 20 MB binary `In chunks of 4 MB` and hashes each chunk with `read_range`.
- Tests through `run_feature`: the right number of passes, every row counted once, the chunk hashes combine to the file's hash; a crash in the middle and resume give the same result.
- Docs in sync; `wiki/` regenerated; package version `0.2.0`; `CHANGELOG.md`; tag `files-v0.2.0`.
- `AGENTS.md`: next is `../skein-steps/tasks/06-large.md`.

Done when:
```console
uv run pytest packages/files -q
uv run skein docs packages/* --out wiki/ --check
make check
git tag --list files-v0.2.0
```
