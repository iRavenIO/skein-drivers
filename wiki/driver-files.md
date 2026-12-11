# Driver `files`

Read, stream, write and list files.

Package `skein-drivers-files` · interface 0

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

## Implementations

### `LocalFiles`

Files on the disk of the machine the job runs on.

```toml
[drivers.files]
use = "skein_drivers_files.local:LocalFiles"
```

Install: `pip install skein-drivers-files`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `root` | str | "." | no | The folder relative paths start from, relative to the project root. | `root` | `SKEIN_DRIVERS__FILES__ROOT` |
| `encoding` | str | "utf-8" | no | The encoding of every text format. | `encoding` | `SKEIN_DRIVERS__FILES__ENCODING` |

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
```
