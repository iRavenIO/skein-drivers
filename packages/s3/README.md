<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-s3

This package is the `files` driver for Skein on `s3://` addresses, for AWS S3 and compatible stores.

```skein
FLOW: Count the names in a bucket

  THEN the rows of s3://<your-bucket>/names.jsonl are counted
    AS [names]
```

```text
$ skein run flows/count.skein --driver files=fake:fakes/files.yaml
flows/count.skein  1 line

ok       line 3  the rows of s3://<your-bucket>/names.jsonl                1.9 s
                 are counted
         s3://<your-bucket>/names.jsonl has 2 rows

passed   1 line in 1.9 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055306-3edf
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.files]
use = "skein_drivers_s3:S3Files"
```

`steps/count.py` has the step. The same step counts the rows of a file on the disk when the project names `LocalFiles`:

```python
from skein import Result, then


@then("the rows of {source} are counted", drivers={"files": ["rows"]}, outputs={"count": int})
def count_rows(ctx, source):
    """Count the rows, one at a time."""
    count = sum(1 for _ in ctx.drivers.files.rows(source))
    ctx.log.info("%s has %d rows", source, count)
    return Result(0, outputs={"count": count})
```

`fakes/files.yaml` answers in place of the store. To read a real one, leave out `--driver` and set the key ([Settings](#settings)):

```yaml
answers:
  rows: [{name: Ada}, {name: Grace}]
```

## Install

```console
uv add skein-drivers-s3
```

## Settings

Write settings in `config/drivers/files.yaml`, or as variables such as `SKEIN_DRIVERS__FILES__TIMEOUT_S`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `access_key_id` (secret) | required | The access key. |
| `secret_access_key` (secret) | required | The secret key. |
| `session_token` (secret) | required | Only for `S3TemporaryFiles`: the token of temporary keys. |
| `endpoint_url` | empty | The address of the store. Empty: AWS. |
| `region` | empty | The region. Some stores need `auto` or `us-east-1`. |
| `addressing_style` | `auto` | `auto`, `path` or `virtual`. Many private stores need `path`. |
| `checksums` | `when_required` | `when_required` or `when_supported`. |
| `multipart_chunk_mb` | 16 | The size of a part of a large upload, in MiB: 5 to 5120. |
| `timeout_s` | 60.0 | Seconds without an answer before a request gives up. |
| `probe_bucket` | empty | The bucket that `probe` writes a small object into. |
| `root` | `.` | Where relative local paths start, relative to the project root. |
| `encoding` | `utf-8` | The encoding of every text format. |
| `snapshot` | `true` | `index` makes a snapshot of the file it indexes. |

For a store that is not AWS S3:

```yaml
# config/drivers/files.yaml
endpoint_url: https://s3.example.com
region: us-east-1
addressing_style: path
```

## Methods

`S3Files` has the capabilities of [`files`](https://github.com/iRavenIO/skein-drivers/blob/main/packages/files/README.md): `read`, `rows`, `exists`, `list`, `write`, `writer`, `index`, `slice` and `read_range`. Each takes an `s3://bucket/key` address or a local path.

## Limits

- `index` writes into a local folder.
- An address that names a version or an ETag cannot be written.

## When it fails

| Message | What to do |
|---|---|
| `an address is s3://bucket/key` | Write the address in this form. |
| `no such bucket`, `no such object` | Check the address, and `endpoint_url` and `region`. |
| `the connection failed` | Check `endpoint_url`. |
| `more than <n> parts` | Raise `multipart_chunk_mb`. |
| `probe needs the setting probe_bucket` | Set `probe_bucket`. |

## Start a run with an object

The package also has a source for the inputs of a run. Name it in `skein.toml`:

```toml
[sources.s3]
binding = "files"
```

Then an input can be an address:

```console
skein run flows/count.skein --input "data=s3://<your-bucket>/names.jsonl"
```

## What stays the same in a run

- One address always means one content: a version, an ETag or a copy.
- Every try is in the record of the run, because the core tries again and the SDK never does.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_s3/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/s3/src/skein_drivers_s3/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/s3/fixtures/README.md) | example answers for a fake of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/s3/tests/README.md) | the tests, with an S3 in memory; `tests/live/` needs a real store |

It needs the core (`skein`), [`skein-drivers-files`](https://github.com/iRavenIO/skein-drivers/blob/main/packages/files/README.md) and `boto3`.

## Test it

```console
uv run pytest packages/s3 -q
```

## Not finished

- Only MinIO was tested among real stores.
- Keys from an AWS profile or the role of a machine are not supported.

## Documents

[docs/s3.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/s3.md) explains the driver in full. [driver-s3](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-s3.md) is the generated page of its capabilities and settings.
