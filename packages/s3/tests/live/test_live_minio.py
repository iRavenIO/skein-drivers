"""Against a real MinIO (docs/s3.md · Try it with MinIO). Runs only when `SKEIN_S3_MINIO_URL`
is set."""

from __future__ import annotations

import os
import uuid
from collections.abc import Iterator
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_s3 import S3Files

URL = os.environ.get("SKEIN_S3_MINIO_URL", "")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not URL, reason="SKEIN_S3_MINIO_URL is not set"),
]
ROWS = [{"n": n} for n in range(100)]


@pytest.fixture
def driver(tmp_path: Path) -> Iterator[S3Files]:
    bucket = f"skein-live-{uuid.uuid4().hex[:12]}"
    settings = {
        "endpoint_url": URL,
        "region": "us-east-1",
        "addressing_style": "path",
        "multipart_chunk_mb": 5,
        "probe_bucket": bucket,
    }
    environ = {
        "SKEIN_DRIVERS__FILES__ACCESS_KEY_ID": os.environ.get("SKEIN_S3_MINIO_KEY", "minioadmin"),
        "SKEIN_DRIVERS__FILES__SECRET_ACCESS_KEY": os.environ.get(
            "SKEIN_S3_MINIO_SECRET", "minioadmin"
        ),
    }
    made = driver_for_test(S3Files, root=tmp_path, settings=settings, environ=environ)
    made.client.create_bucket(Bucket=bucket)
    yield made
    for page in made.client.get_paginator("list_object_versions").paginate(Bucket=bucket):
        for item in [*page.get("Versions", ()), *page.get("DeleteMarkers", ())]:
            made.client.delete_object(Bucket=bucket, Key=item["Key"], VersionId=item["VersionId"])
    made.client.delete_bucket(Bucket=bucket)


def test_everything_once(driver: S3Files) -> None:
    root = f"s3://{driver.config.probe_bucket}"
    driver.write(f"{root}/a.jsonl", ROWS)
    assert driver.list(f"{root}/*.jsonl") == [f"{root}/a.jsonl"]
    rows = driver.index(f"{root}/a.jsonl", "idx")
    assert "#etag=" in rows["source"]
    assert list(driver.slice(rows, 40, 43)) == ROWS[40:43]
    with driver.writer(f"{root}/big.txt") as writer:
        writer.write_many("x" * 999_999 for _ in range(12))
    assert sum(1 for _ in driver.rows(f"{root}/big.txt")) == 12
    driver.write(f"{root}/a.jsonl", ROWS[1:])
    with pytest.raises(Exception, match="the object changed during the run"):
        list(driver.slice(rows, 0, 1))
    works = {row.name: row.works for row in driver.probe()}
    assert works["if-match"] and works["addressing path"]
