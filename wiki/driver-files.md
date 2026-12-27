# Driver `files`

Read, stream, write and list files.

Package `skein-drivers-files` · interface 1

## How to use

```toml
# skein.toml
[drivers.files]
use = "skein_drivers_files:LocalFiles"
```

```yaml
# config/drivers/files.yaml
root: "."
encoding: utf-8
snapshot: true
```

There is no secret. Details, formats, errors and the large-source capabilities: [docs/files.md](../docs/files.md).

## Capabilities

### `read(path: 'str', format: 'str' = '') -> 'Any'`

The whole file, parsed.

- Flags: read-only
- A step that uses it is safe: yes

### `rows(path: 'str', format: 'str' = '', at: 'str' = 'item', start: 'int' = 0, limit: 'int' = 0) -> 'Iterable[Any]'`

The items of a file, one at a time, without loading the file.

- Flags: read-only
- A step that uses it is safe: yes

### `exists(path: 'str') -> 'bool'`

Whether a file is there.

- Flags: read-only
- A step that uses it is safe: yes

### `list(pattern: 'str') -> 'builtins.list[str]'`

The files matching a glob, sorted.

- Flags: read-only
- A step that uses it is safe: yes

### `write(path: 'str', data: 'Any', format: 'str' = '') -> 'str'`

Write the whole file atomically. Returns the path.

- Flags: idempotent
- A step that uses it is safe: yes

### `writer(path: 'str', format: 'str' = '') -> 'RowWriter'`

A writer that adds items one at a time and replaces the file when closed.

- Flags: idempotent
- A step that uses it is safe: yes

### `index(path: 'str', out_dir: 'str', format: 'str' = '', at: 'str' = 'item') -> 'dict[str, Any]'`

Read a list file once; write its snapshot and offsets into out_dir.

Returns the fields of the core's `Rows`.

- Flags: idempotent
- A step that uses it is safe: yes

### `slice(rows: 'dict[str, Any]', start: 'int', stop: 'int') -> 'Iterable[Any]'`

Rows start to stop - 1 of an indexed file, parsed, without reading the ones before.

- Flags: read-only
- A step that uses it is safe: yes

### `read_range(chunk: 'dict[str, Any]') -> 'bytes'`

Bytes start to stop - 1 of a file.

- Flags: read-only
- A step that uses it is safe: yes

## Implementations

### `LocalFiles`

Files on the disk of the machine the job runs on.

```toml
[drivers.files]
use = "skein_drivers_files.local:LocalFiles"
```

Install: `uv add "skein-drivers-files @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/files"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `root` | str | "." | no | The folder relative paths start from, relative to the project root. | `root` | `SKEIN_DRIVERS__FILES__ROOT` |
| `encoding` | str | "utf-8" | no | The encoding of every text format. | `encoding` | `SKEIN_DRIVERS__FILES__ENCODING` |
| `snapshot` | bool | true | no | index makes a snapshot of the file. With false, source is the original and every slice checks it for changes. | `snapshot` | `SKEIN_DRIVERS__FILES__SNAPSHOT` |

## Example fake script

```yaml
# A fake script for the Files contract: scripted answers, no I/O.
answers:
  read:
    - {id: "1", text: "first"}
    - {id: "2", text: "second"}
  rows:
    - {id: "1", text: "first"}
    - {id: "2", text: "second"}
  exists: true
  list:
    - data/a.csv
    - data/b.csv
  write: out/result.json
  writer: {count: 0}
  index:
    source: out/in.csv
    index: out/in.csv.idx
    count: 2
    format: csv
    size: 28
    mtime_ns: 1700000000000000000
    sha256: "0000000000000000000000000000000000000000000000000000000000000000"
    header: [id, text]
    snapshot: true
  slice:
    - {id: "1", text: "first"}
    - {id: "2", text: "second"}
  read_range: !!binary aGVsbG8=
```
