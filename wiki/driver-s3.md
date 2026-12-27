# Driver `s3`

Read, stream, write and list files.

Package `skein-drivers-s3` · interface 1

## How to use

```toml
# skein.toml
[drivers.files]
use = "skein_drivers_s3:S3Files"

[sources.s3]
binding = "files"
```

The key comes from the environment: `SKEIN_DRIVERS__FILES__ACCESS_KEY_ID` and `SKEIN_DRIVERS__FILES__SECRET_ACCESS_KEY`. Settings, versions, errors and stores: [docs/s3.md](../docs/s3.md).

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

### `S3Files`

Objects of AWS S3, or of a store that is compatible with it.

```toml
[drivers.s3]
use = "skein_drivers_s3.driver:S3Files"
```

Install: `uv add "skein-drivers-s3 @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/s3"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `root` | str | "." | no | The folder relative paths start from, relative to the project root. | `root` | `SKEIN_DRIVERS__S3__ROOT` |
| `encoding` | str | "utf-8" | no | The encoding of every text format. | `encoding` | `SKEIN_DRIVERS__S3__ENCODING` |
| `snapshot` | bool | true | no | index makes a snapshot of the file. With false, source is the original and every slice checks it for changes. | `snapshot` | `SKEIN_DRIVERS__S3__SNAPSHOT` |
| `endpoint_url` | str | "" | no | The address of the store. Empty: AWS. | `endpoint_url` | `SKEIN_DRIVERS__S3__ENDPOINT_URL` |
| `region` | str | "" | no | The region; some stores need auto or us-east-1. | `region` | `SKEIN_DRIVERS__S3__REGION` |
| `addressing_style` | str | "auto" | no | auto, path or virtual. Many stores of one's own need path. | `addressing_style` | `SKEIN_DRIVERS__S3__ADDRESSING_STYLE` |
| `checksums` | str | "when_required" | no | when_required, or when_supported (not every store takes these). | `checksums` | `SKEIN_DRIVERS__S3__CHECKSUMS` |
| `multipart_chunk_mb` | int | 16 | no | The size of a part of a large upload, in MiB. | `multipart_chunk_mb` | `SKEIN_DRIVERS__S3__MULTIPART_CHUNK_MB` |
| `timeout_s` | float | 60.0 | no | Seconds without an answer before a request gives up. | `timeout_s` | `SKEIN_DRIVERS__S3__TIMEOUT_S` |
| `access_key_id` | str | required | yes | The access key. | none: environment only | `SKEIN_DRIVERS__S3__ACCESS_KEY_ID` |
| `secret_access_key` | str | required | yes | The secret key of the access key. | none: environment only | `SKEIN_DRIVERS__S3__SECRET_ACCESS_KEY` |
| `probe_bucket` | str | "" | no | The bucket that `probe` writes a small object into. | `probe_bucket` | `SKEIN_DRIVERS__S3__PROBE_BUCKET` |

### `S3TemporaryFiles`

The same with temporary keys, which need a session token too.

```toml
[drivers.s3]
use = "skein_drivers_s3.driver:S3TemporaryFiles"
```

Install: `uv add "skein-drivers-s3 @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/s3"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `root` | str | "." | no | The folder relative paths start from, relative to the project root. | `root` | `SKEIN_DRIVERS__S3__ROOT` |
| `encoding` | str | "utf-8" | no | The encoding of every text format. | `encoding` | `SKEIN_DRIVERS__S3__ENCODING` |
| `snapshot` | bool | true | no | index makes a snapshot of the file. With false, source is the original and every slice checks it for changes. | `snapshot` | `SKEIN_DRIVERS__S3__SNAPSHOT` |
| `endpoint_url` | str | "" | no | The address of the store. Empty: AWS. | `endpoint_url` | `SKEIN_DRIVERS__S3__ENDPOINT_URL` |
| `region` | str | "" | no | The region; some stores need auto or us-east-1. | `region` | `SKEIN_DRIVERS__S3__REGION` |
| `addressing_style` | str | "auto" | no | auto, path or virtual. Many stores of one's own need path. | `addressing_style` | `SKEIN_DRIVERS__S3__ADDRESSING_STYLE` |
| `checksums` | str | "when_required" | no | when_required, or when_supported (not every store takes these). | `checksums` | `SKEIN_DRIVERS__S3__CHECKSUMS` |
| `multipart_chunk_mb` | int | 16 | no | The size of a part of a large upload, in MiB. | `multipart_chunk_mb` | `SKEIN_DRIVERS__S3__MULTIPART_CHUNK_MB` |
| `timeout_s` | float | 60.0 | no | Seconds without an answer before a request gives up. | `timeout_s` | `SKEIN_DRIVERS__S3__TIMEOUT_S` |
| `access_key_id` | str | required | yes | The access key. | none: environment only | `SKEIN_DRIVERS__S3__ACCESS_KEY_ID` |
| `secret_access_key` | str | required | yes | The secret key of the access key. | none: environment only | `SKEIN_DRIVERS__S3__SECRET_ACCESS_KEY` |
| `probe_bucket` | str | "" | no | The bucket that `probe` writes a small object into. | `probe_bucket` | `SKEIN_DRIVERS__S3__PROBE_BUCKET` |
| `session_token` | str | required | yes | The token that belongs to the keys. | none: environment only | `SKEIN_DRIVERS__S3__SESSION_TOKEN` |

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
