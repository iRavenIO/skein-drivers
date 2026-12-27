# `packages/s3/tests`

The tests of [`skein-drivers-s3`](../README.md). They check the contract, its fake and the implementations.

## Contents

| File | What it is |
|---|---|
| [conftest.py](conftest.py) | S3 in memory, from `moto` |
| [test_client.py](test_client.py) | The client, errors, probe and source plugin |
| [test_files.py](test_files.py) | The `files` contract on `s3://` |
| [test_feature.py](test_feature.py) | A run of the `skein` command against `moto`'s server |
| [live/](live/README.md) | Tests against a real MinIO |
| `project/` | The Skein project of the flow test |

## Dependencies

- The package under test, `skein-drivers-files`, `moto`, `boto3`, `pytest`, and `skein.testing`.
- `make check` runs these tests.

## Rules here

- No network and no real key.
- Use the core's `driver_for_test`, `fake` and `contract_suite`.
- Never weaken or delete a test to make it pass.

## Test

```console
uv run pytest packages/s3 -q
uv run pytest packages/s3 -q -k client     # one file or test
```

Live tests: see [live/](live/README.md).
