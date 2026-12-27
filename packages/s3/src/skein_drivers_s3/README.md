# `skein_drivers_s3`

`S3Files`, the `files` contract for `s3://bucket/key` addresses, and the source plugin that lets a run start from such an address. This folder is the importable code of the package [`skein-drivers-s3`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [__init__.py](__init__.py) | Exports `S3Files`, `S3TemporaryFiles`, `S3Source` |
| [driver.py](driver.py) | `S3Files`, `S3TemporaryFiles` (with `session_token`), `S3RowWriter` |
| [client.py](client.py) | The settings, the S3 client, addresses, and SDK errors as `DriverError` |
| [objects.py](objects.py) | An object that reads like a file, and an upload that writes like one |
| [source.py](source.py) | `S3Source`: tells the core whether an object changed, without reading it |
| `py.typed` | Says that the package ships type hints |

## How to use it

Bind `use = "skein_drivers_s3:S3Files"` in `skein.toml`. This runs against `moto`, an S3 in memory (`test` is not a real key):

From the repository root, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
import tempfile
from pathlib import Path

import boto3
from moto import mock_aws
from skein.testing import driver_for_test

from skein_drivers_s3 import S3Files

with mock_aws(), tempfile.TemporaryDirectory() as folder:
    boto3.client("s3", region_name="us-east-1").create_bucket(Bucket="demo")
    settings = {"region": "us-east-1"}
    keys = {
        "SKEIN_DRIVERS__FILES__ACCESS_KEY_ID": "test",
        "SKEIN_DRIVERS__FILES__SECRET_ACCESS_KEY": "test",
    }
    files = driver_for_test(S3Files, root=Path(folder), settings=settings, environ=keys)
    files.write("s3://demo/a.json", {"ok": True})
    print(files.read("s3://demo/a.json"))
EOF
```

## Dependencies

- The core (`skein`), [skein-drivers-files](../../../files/README.md) and `boto3`.
- No other package imports this one.

## Rules here

- `access_key_id` and `secret_access_key` are secrets, from the environment only.
- A path that is not `s3://` is a local file.
- Kinds: `auth`, `rate_limit`, `timeout`, `unavailable`, `invalid_request`; the table is in [docs/s3.md](../../../../docs/s3.md#errors).
- The SDK sends each request once. The core retries a failed call ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call)).

## Test

```console
uv run pytest packages/s3 -q
```

Live tests: see [tests/live](../../tests/live/README.md).

## Not finished

Keys from an AWS profile or a machine role are not supported. No real store has been tested yet ([docs/s3.md](../../../../docs/s3.md#which-stores)).
