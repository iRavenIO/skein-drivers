"""S3 in memory, from `moto`: no network, and no key of anyone."""

from __future__ import annotations

from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Any

import boto3
import pytest
from moto import mock_aws
from skein.testing import driver_for_test

from skein_drivers_s3 import S3Files

ENVIRON = {
    "SKEIN_DRIVERS__FILES__ACCESS_KEY_ID": "test-key",
    "SKEIN_DRIVERS__FILES__SECRET_ACCESS_KEY": "test-secret-0123456789",
}
BUCKET, VERSIONED = "plain", "versioned"


@pytest.fixture
def store(monkeypatch: pytest.MonkeyPatch) -> Iterator[Any]:
    """A client of the store, which has the bucket `plain` and the bucket `versioned`."""
    for name in ("AWS_PROFILE", "AWS_ENDPOINT_URL"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "test-key")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "test-secret-0123456789")
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")
    monkeypatch.setenv("AWS_CONFIG_FILE", "/nowhere")
    with mock_aws():
        client = boto3.client("s3", region_name="us-east-1")
        client.create_bucket(Bucket=BUCKET)
        client.create_bucket(Bucket=VERSIONED)
        client.put_bucket_versioning(
            Bucket=VERSIONED, VersioningConfiguration={"Status": "Enabled"}
        )
        yield client


@pytest.fixture
def make(store: Any, tmp_path: Path) -> Callable[..., S3Files]:
    """A driver with its services set, as the core sets them before a capability runs."""

    def build(**settings: Any) -> S3Files:
        given = {"region": "us-east-1", **settings}
        return driver_for_test(S3Files, root=tmp_path, settings=given, environ=ENVIRON)

    return build


@pytest.fixture
def requests(make: Callable[..., S3Files]) -> tuple[S3Files, list[tuple[str, dict[str, Any]]]]:
    """A driver, and every request it sends: the operation and its parameters."""
    driver = make(multipart_chunk_mb=5)
    sent: list[tuple[str, dict[str, Any]]] = []

    def note(params: dict[str, Any], model: Any, **_: Any) -> None:
        sent.append((model.name, dict(params)))

    driver.client.meta.events.register("provide-client-params.s3.*", note)
    return driver, sent
