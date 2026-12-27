# `packages/s3/tests/live`

Tests of `S3Files` against a real MinIO server. The other tests of [`skein-drivers-s3`](../../README.md) use an S3 in memory.

## Contents

| File | What it is |
|---|---|
| [test_live_minio.py](test_live_minio.py) | Makes a bucket of its own, uses it, and removes it |

## How to use it

Start a MinIO server on port 9000, then:

```console
SKEIN_S3_MINIO_URL=http://localhost:9000 uv run pytest packages/s3/tests/live -m live -q
```

This command needs the server; without it the test cannot pass.

## Dependencies

- `skein_drivers_s3`, `boto3`, `pytest`, and a MinIO server.
- Nothing depends on this folder.

## Rules here

- Marked `live`, so it is off by default. It is skipped without `SKEIN_S3_MINIO_URL`.
- It uses MinIO's default first key. `SKEIN_S3_MINIO_KEY` and `SKEIN_S3_MINIO_SECRET` set another one. Never write a key to a file.
- Point it only at a server you may write to.

## Test

Without a server, this shows that the test is skipped:

```console
uv run pytest packages/s3/tests/live -m live -q -rs
```

## Not finished

No real store has been tested yet ([docs/s3.md](../../../../docs/s3.md#which-stores)).
