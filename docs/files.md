# The `files` driver

Package `skein-drivers-files`, import `skein_drivers_files`. Reads and writes the file formats AI and data workflows use, whole or streamed.

## The contract

```python
# skein_drivers_files/contract.py
from collections.abc import Iterable
from typing import Any

from skein import Driver, capability


class Files(Driver):
    """Read, stream, write and list files."""

    @capability(read_only=True)
    def read(self, path: str, format: str = "") -> Any:
        """The whole file, parsed."""

    @capability(read_only=True)
    def rows(self, path: str, format: str = "", at: str = "item", start: int = 0, limit: int = 0) -> Iterable[Any]:
        """The items of a file, one at a time, without loading the file."""

    @capability(read_only=True)
    def exists(self, path: str) -> bool:
        """Whether a file is there."""

    @capability(read_only=True)
    def list(self, pattern: str) -> list[str]:
        """The files matching a glob, sorted."""

    @capability(idempotent=True)
    def write(self, path: str, data: Any, format: str = "") -> str:
        """Write the whole file atomically. Returns the path."""

    @capability(idempotent=True)
    def writer(self, path: str, format: str = "") -> RowWriter:
        """A writer that adds items one at a time and replaces the file when closed."""
```

Every capability is read-only or idempotent, so a step that uses only `files` is **safe**: it is retried and re-run on resume. Writing the same data twice gives the same file.

The implementation is `skein_drivers_files.local:LocalFiles`. Entry point: `files = "skein_drivers_files.contract:Files"` in the group `skein.drivers`.

## Formats

| Format | Extensions | `read` gives | `rows` gives, one at a time | `write` accepts | Streamed |
|---|---|---|---|---|---|
| `csv` | `.csv` | `list[dict[str, str]]` | `dict[str, str]` per row | a list of dicts | read and write |
| `tsv` | `.tsv` | as csv | as csv | as csv | read and write |
| `json` | `.json` | the value | the items under `at` | any JSON value | read (with `ijson`) and write (an array) |
| `jsonl` | `.jsonl`, `.ndjson` | `list` | one value per line | a list | read and write |
| `yaml` | `.yaml`, `.yml` | the value | the items of the top-level list | any value | **no**: loaded whole |
| `text` | anything else | `str` | each line, without its newline | `str`, or a list of lines | read and write |

- `format=""` means: from the extension. A given format wins over the extension.
- **csv/tsv**: the first line is the header. Values stay text. Writing takes the columns from the keys, in the order they first appear; a missing key is an empty cell. A quoted field may hold line breaks: the record is one item for `read`, `rows` and `index`. A UTF-8 byte order mark and blank lines are not data. So a row whose only cell, in a file with one column, is only spaces cannot be written. A row with more cells than the header is an error in `read` and `rows`; `index`, like the core, drops those cells.
- **json `at`**: an `ijson` prefix. `"item"` is the elements of a top-level array; `"data.item"` the elements of the array under `data`. For `rows` on a JSON file that is not an array at `at`, the driver raises `DriverError(retryable=False)`.
- **jsonl**: a UTF-8 byte order mark and blank lines are skipped. A line that is not JSON raises `DriverError(retryable=False)` naming the line number.
- **yaml**: `safe_load` and `safe_dump(sort_keys=False, allow_unicode=True)`. `rows` loads the file and yields the list; anything else raises.
- **text**: written with a final newline when it is a list of lines.
- Not supported: Parquet, Excel, compressed files.

## Streaming

`rows` returns a generator. It opens the file when iteration starts and closes it at the end, on `break`, or when the generator is garbage collected. `start` skips that many items; `limit=0` means all.

**Chunking is the step's job**, not the driver's:

```python
from itertools import batched   # Python 3.12; on 3.11 use skein_drivers_files.batched

for batch in batched(ctx.drivers.files.rows(path), 50):
    ...
```

`skein_drivers_files.batched(items, size)` is a small helper with the same behaviour, for Python 3.11.

`writer` returns a `RowWriter`, a context manager:

```python
with ctx.drivers.files.writer("out/triaged.jsonl") as out:
    for row in ctx.drivers.files.rows("data/tickets.csv"):
        out.write({"id": row["id"], "label": label(row)})
    # out.count is the number of items written
```

It writes to a temporary file in the same folder and replaces the target when the block ends without an exception; on an exception the temporary file is removed and the target is unchanged. `write_many(items)` writes several. `yaml` has no writer (`DriverError(retryable=False)`); for `json` the writer produces one array.

## Paths

- A relative path is relative to the `root` setting, which is relative to the project root (`self.project_root`).
- Absolute paths are accepted. There is **no** path restriction: which files a run may touch is decided by who runs it, not by this driver.
- `write` and `writer` create missing parent folders.
- `list` uses `pathlib` glob with `**` for any depth, returns files only, as paths relative to `root` when inside it, sorted. A pattern that ends in `**` gives every file below.
- A new file gets the mode that the umask gives a normal file, and a file that is replaced keeps its mode. A write through a symbolic link writes to its target.
- `write` returns the path in the same form.

## Settings

`config/drivers/<binding>.yaml`:

| Setting | Default | Meaning |
|---|---|---|
| `root` | `"."` | the folder relative paths start from, relative to the project root |
| `encoding` | `"utf-8"` | for every text format |
| `call_retries` | `3` | the core's own setting: how often one call is tried; `1` turns it off |
| `call_retry_max_wait_s` | `60` | the core's own setting: the longest wait between two tries |

A call that fails with a rate limit, a timeout or an unavailable service is tried again by the core ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call)). **The worst case is call retries × step retries**: 3 × 3 = 9 tries with the defaults.

## Errors

| Situation | Kind | `retryable` |
|---|---|---|
| missing file, a folder where a file is expected | `invalid_request` | no |
| a file that cannot be decoded or parsed | `invalid_request`, with the line when known | no |
| data that does not fit the format (`write` csv with a non-dict) | `invalid_request` | no |
| a file that changed after it was indexed | `invalid_request` | no |
| any other `OSError` | `unavailable` | yes |

## Log and metrics

- `self.log.debug` per call: `op`, `path`, `format`; when a `rows` generator ends, `rows`; when a writer closes, `rows` and `bytes`.
- Metrics: `files_rows_read` (counted as `rows` yields), `files_rows_written`.
- File contents are never logged.

## Large sources

For outlines over large files (`PER` in [core docs/20](https://github.com/iRavenIO/Skein/blob/main/docs/20-language.md#outlines), and [core docs/19](https://github.com/iRavenIO/Skein/blob/main/docs/19-large-sources.md)), the contract has three more capabilities and the implementation one more setting. They are part of version 0.1.0.

### The core and this driver

Since core 0.2.1, an outline over a list file needs no step and no driver: the core indexes the file in a job of its own (`skein.rows.index`) and each worker reads its row (`skein.rows.read`). `files.index` and `files.slice` are for what the core's reader does not do:

| Need | Use |
|---|---|
| `PER [ticket] IN {input.tickets}` over a CSV, TSV, JSONL, YAML, text or small JSON file | nothing: the core does it |
| the items of an array inside a JSON file (`at`), or a JSON array too large to load (streamed with `ijson`) | a step that calls `files.index`, then `PER … IN {that.rows}` |
| a step that reads a `Slice` of many rows at once (`IN BATCHES OF 500`) | `files.slice` |

**One format.** `files.index` writes the offsets file in the core's format (little-endian `uint64` per record start, then the end offset) and returns the fields of the core's `Rows`. A `Rows` made by either is read by either: `skein.rows.read` reads a `Rows` from `files.index`, and `files.slice` reads a `Rows` from `skein.rows.index`. A test in this package proves both directions.

**No data passes through the engine.** Both run inside jobs, on the worker of the step that calls them ([core docs/20 · The engine writes no data](https://github.com/iRavenIO/Skein/blob/main/docs/20-language.md#the-engine-writes-no-data)).

```python
    @capability(idempotent=True)
    def index(self, path: str, out_dir: str, format: str = "", at: str = "item") -> dict[str, Any]:
        """Read a list file once; write its snapshot and offsets into out_dir; return the fields of Rows."""

    @capability(read_only=True)
    def slice(self, rows: dict[str, Any], start: int, stop: int) -> Iterable[Any]:
        """Rows start to stop - 1 of an indexed file, parsed, without reading the rows before them."""

    @capability(read_only=True)
    def read_range(self, chunk: dict[str, Any]) -> bytes:
        """Bytes start to stop - 1 of a file."""
```

### `index`

One read of the file, from start to end, that does three things at once:

1. **Parses** every record to count it and find where it starts. Formats as in [Formats](#formats); `at` selects the array of a JSON file.
2. **Writes the snapshot** into `out_dir` (unless the setting `snapshot` is `false`):
   - jsonl, text: first try a copy-on-write clone of the original (`FICLONE` on Linux, `clonefile` on macOS); if the file system cannot, write a byte-for-byte copy **while reading** (one read, one write);
   - csv, tsv, json, yaml: always write a JSONL copy, one item per line (`json.dumps(item, ensure_ascii=False)`), and index that copy. The core stores CSV and TSV the same way.
3. **Writes the offsets file** `<name>.idx` into `out_dir`: little-endian `uint64`, the byte offset where each record starts in the snapshot (or the original), then one more: the end offset. A csv/tsv file's first record is not an item; its column names go into `header`.

Returns `{"source", "index", "count", "format", "size", "mtime_ns", "sha256", "header", "snapshot"}`; `source` and `index` are `out_dir/<name>` in the form `out_dir` was given (see the details below); `sha256` is of the original, computed during the same read; `size` and `mtime_ns` are of `source`.

| Situation | Result |
|---|---|
| a csv/tsv field with line breaks inside quotes | one item with the whole field |
| a csv/tsv quote that never closes | `DriverError(retryable=False)`, with the line where the record starts |
| a jsonl line that is not JSON | `DriverError(retryable=False)`, with the line |
| json with no array at `at`; yaml that is not a list | `DriverError(retryable=False)` |
| a text file | every line is a record, the empty last line after a final newline is not |
| the same file indexed twice into the same `out_dir` | the same result (idempotent): existing files are replaced atomically |

Memory stays flat: the offsets are written as they are found, never kept in a list.

Details of the implementation:

- csv, tsv, jsonl: a blank line is not a record. A JSONL copy leaves it out; a clone is replaced by a copy at the first blank line; with `snapshot = false` the blank line stays in the original and `slice` skips it. A text file keeps every line.
- jsonl and text must be UTF-8 (the offsets are bytes, and the core reads `Rows` as UTF-8): another `encoding` setting is a `DriverError`. CSV, TSV, JSON and YAML follow `encoding` and are written as UTF-8 JSONL.
- `source` and `index` come back in the form of the arguments: a relative `out_dir` gives relative paths (to the `root` setting), an absolute one absolute paths. A step passes `ctx.workdir` to get paths that the core's reader can open. With `snapshot = false` the `source` of a jsonl or text file is `path` as given.
- The JSONL copy of a csv or tsv file has every column in every item: a missing cell is empty text.
- Line numbers in errors are physical lines of the original.

### `slice`

1. Unless `rows["snapshot"]` is true, compare `stat(source)` with `size` and `mtime_ns`; a difference is `DriverError(retryable=False)`: "the file changed after it was indexed".
2. Read two offsets from the `.idx` file (at `8 * start` and `8 * stop`), seek `source` to the first, read up to the second.
3. Parse and yield the records: jsonl as values (a csv or tsv file is stored as jsonl, so its items are dicts), text as lines without their newline.

`start` and `stop` outside `0 … count` raise `ValueError` (a bug in the caller). The generator closes the file when it ends or is closed.

### `read_range`

`chunk` has `source`, `start`, `stop`, `size`, `mtime_ns`, `snapshot`. Unless `snapshot` is true, check `size` and `mtime_ns` as in `slice`; then seek and return the bytes. A chunk of 64 MB is read into memory: that is the step's choice of chunk size.

### Setting

| Setting | Default | Meaning |
|---|---|---|
| `snapshot` | `true` | `index` makes a snapshot. With `false`, `source` is the original and every `slice` checks it for changes. |

### Metrics and log

`files_rows_indexed`, `files_bytes_indexed`, `files_bytes_read`; a `debug` record per call with `op`, `path`, `rows` or `bytes`, and `clone: true|false` for `index`.

### S3

`S3Files` of the package `skein-drivers-s3` has the same contract for `s3://` addresses. It reads an object in place where the store can keep its content fixed: [docs/s3.md](s3.md).

## Fakes

`fixtures/files.yaml` in the package is a sample fake script. With a fake, `rows` and `writer` work as for every fake: `rows` returns the scripted list; `writer` is scripted like any other capability and is rarely faked — tests of steps that write use `LocalFiles` with a `tmp_path` root instead.
