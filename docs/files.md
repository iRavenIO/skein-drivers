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
- **csv/tsv**: the first line is the header. Values stay text. Writing takes the columns from the keys, in the order they first appear; a missing key is an empty cell.
- **json `at`**: an `ijson` prefix. `"item"` is the elements of a top-level array; `"data.item"` the elements of the array under `data`. For `rows` on a JSON file that is not an array at `at`, the driver raises `DriverError(retryable=False)`.
- **jsonl**: blank lines are skipped. A line that is not JSON raises `DriverError(retryable=False)` naming the line number.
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
- `list` uses `pathlib` glob with `**` for any depth, returns files only, as paths relative to `root` when inside it, sorted.
- `write` returns the path in the same form.

## Settings

`config/drivers/<binding>.yaml`:

| Setting | Default | Meaning |
|---|---|---|
| `root` | `"."` | the folder relative paths start from, relative to the project root |
| `encoding` | `"utf-8"` | for every text format |

## Errors

| Situation | `DriverError` |
|---|---|
| missing file, a folder where a file is expected | `retryable=False` |
| a file that cannot be decoded or parsed | `retryable=False`, with the line when known |
| data that does not fit the format (`write` csv with a non-dict) | `retryable=False` |
| any other `OSError` | `retryable=True` |

## Log and metrics

- `self.log.debug` per call: `op`, `path`, `format`; when a `rows` generator ends, `rows`; when a writer closes, `rows` and `bytes`.
- Metrics: `files_rows_read` (counted as `rows` yields), `files_rows_written`.
- File contents are never logged.

## Fakes

`fixtures/files.yaml` in the package is a sample fake script. With a fake, `rows` and `writer` work as for every fake: `rows` returns the scripted list; `writer` is scripted like any other capability and is rarely faked — tests of steps that write use `LocalFiles` with a `tmp_path` root instead.
