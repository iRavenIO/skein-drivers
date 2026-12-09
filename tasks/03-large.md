# Stage 3 · Large sources: `index`, `slice`, `read_range`

Result: the `files` driver gets the three capabilities and the `snapshot` setting of [docs/files.md · Large sources](../docs/files.md#large-sources). They are part of its version 0.1.0.

The core already has `Rows`, `Slice`, `Chunk`, outlines with `PER` over them, and its own reader of list files, `skein.rows` (its Stages 11 and 13, versions 0.1.2 and 0.2.1). This stage must stay compatible with that reader: [docs/files.md · The core and this driver](../docs/files.md#the-core-and-this-driver).

Read first: [docs/files.md](../docs/files.md) (all of it), `../Core/docs/19-large-sources.md`, `../Core/docs/20-language-0.2.1.md · Outlines`, `../Core/tasks/11-v0.1.2.md` (for the `Rows`, `Slice`, `Chunk` values the core has), and the code of `../Core/src/skein/rows/`.

---

### T3.1 · The contract and the fake

Build:
- The three capabilities in `contract.py`, exactly as in the doc.
- `fixtures/files.yaml`: answers for `index`, `slice`, `read_range`.

Tests: flags (`index` idempotent; `slice`, `read_range` read-only); `contract_suite` for the fake; `skein lint packages/files` passes.

Done when:
```console
uv run pytest packages/files -q
uv run skein lint packages/files
make check
```

---

### T3.2 · Cloning

Build: `skein_drivers_files/clone.py`: `clone(src, dst) -> bool`: Linux `FICLONE` ioctl (`fcntl.ioctl(dst_fd, 0x40049409, src_fd)`), macOS `clonefile` through `ctypes` (`libSystem.dylib`), otherwise or on any `OSError` `False` and no file left at `dst`.

Details:
- This duplicates nothing in the core: the core's run store clones byte sources for `Each`, this clones list files for `index`. If the core exposes a public helper for it (its Stage 11), use that instead and record the decision.

Tests: the fallback everywhere; a real clone where the file system supports it, skipped elsewhere with the reason; after a clone, writing the original leaves the clone unchanged.

Done when:
```console
uv run pytest packages/files -q -k clone
make check
```

---

### T3.3 · `index`

Read: [docs/files.md · index](../docs/files.md#index).

Build: `LocalFiles.index`, with the record finders per format in `formats.py` working on a binary stream and reporting each record's start offset; the offsets writer; the snapshot (clone, or copy while reading, or JSONL for json/yaml); SHA-256 during the same read.

Details:
- The offsets file has exactly the format of the core's `skein.rows.index`. Where the core's code has a helper you need (the offsets writer, the csv record check), import it from `skein.rows` instead of writing it again; where it has none, write it here and record why.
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

### T3.4 · `slice` and `read_range`

Read: [docs/files.md · slice, read_range](../docs/files.md#slice).

Build: both capabilities with the change check, the seek, and parsing.

Tests: **compatibility with the core**: `skein.rows.read` reads every row of a `Rows` made by `files.index` (each format), and `files.slice` reads every row of a `Rows` made by `skein.rows.index`; slices at the start, middle and end; the last partial slice; a slice of a json file indexed through its JSONL copy; header applied to csv rows; a changed original with `snapshot: false` fails without retry; with a snapshot, a changed original does not matter; byte ranges at the edges; the change check for chunks; reading row 9 000 000 of a 10 000 000-row file does not read the rows before it (count bytes read with a wrapper around the file object).

Done when:
```console
uv run pytest packages/files -q
make check
```

---

### T3.5 · A feature over a large file, docs

Build:
- `packages/files/tests/project/`, in the language of core 0.2.1:
  - a feature whose step indexes a generated 100 000-row JSON file with `at = "data.item"` (`files.index`), then `RUN [Count part]`, an outline with `PER [part] IN {indexed.rows}` and `IN BATCHES OF 10000`, each pass counting its rows with `slice` and returning a small `File`;
  - a feature with an outline `PER [piece] IN {input.video}` and `IN CHUNKS OF 4 MB` over a 20 MB binary, hashing each chunk with `read_range`.
- Tests through `run_feature`: the right number of passes, every row counted once, the chunk hashes combine to the file's hash; a crash in the middle and resume give the same result.
- Docs in sync; `wiki/` regenerated.

Done when:
```console
uv run pytest packages/files -q
uv run skein docs packages/* --out wiki/ --check
make check
```
