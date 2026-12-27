"""The client, the errors, the probe and the source plugin."""

from __future__ import annotations

from collections.abc import Callable
from importlib.metadata import entry_points
from pathlib import Path
from typing import Any

import pytest
from botocore import exceptions as aws
from skein.sdk.driver import DriverError
from skein.sdk.sources import Source
from skein.testing import driver_for_test

from skein_drivers_s3 import S3Files, S3Source, S3TemporaryFiles
from skein_drivers_s3.client import fail, make_client

ENVIRON = {
    "SKEIN_DRIVERS__FILES__ACCESS_KEY_ID": "test-key",
    "SKEIN_DRIVERS__FILES__SECRET_ACCESS_KEY": "test-secret-0123456789",
}
Make = Callable[..., S3Files]


def test_the_settings_reach_the_client(make: Make) -> None:
    config = make().client.meta.config
    assert config.request_checksum_calculation == "when_required"
    assert config.response_checksum_validation == "when_required"
    assert config.retries["total_max_attempts"] == 1  # the core tries again, not the SDK
    assert config.s3["addressing_style"] == "auto"
    other = make(
        endpoint_url="http://minio.test:9000",
        region="auto",
        addressing_style="path",
        checksums="when_supported",
        timeout_s=5,
    ).client.meta
    assert other.config.request_checksum_calculation == "when_supported"
    assert (other.endpoint_url, other.region_name) == ("http://minio.test:9000", "auto")
    assert (other.config.s3["addressing_style"], other.config.read_timeout) == ("path", 5)


@pytest.mark.parametrize(
    ("settings", "environ", "message"),
    [
        ({"addressing_style": "x"}, {}, "addressing_style is one of auto, path, virtual"),
        ({"checksums": "never"}, {}, "checksums is one of when_required, when_supported"),
        ({"multipart_chunk_mb": 4}, {}, "multipart_chunk_mb is 5 to 5120"),
        ({}, {"SKEIN_DRIVERS__FILES__ACCESS_KEY_ID": "abc"}, "secret_access_key"),
    ],
)
def test_wrong_settings(
    tmp_path: Path, settings: dict[str, Any], environ: dict[str, str], message: str
) -> None:
    with pytest.raises(Exception, match=message):
        driver_for_test(S3Files, root=tmp_path, settings=settings, environ=environ or ENVIRON)


def test_temporary_keys(tmp_path: Path) -> None:
    token = {"SKEIN_DRIVERS__FILES__SESSION_TOKEN": "test-token-0123456789"}
    driver = driver_for_test(S3TemporaryFiles, root=tmp_path, environ={**ENVIRON, **token})
    assert driver.client._request_signer._credentials.token == "test-token-0123456789"


def refused(code: str, status: int) -> aws.ClientError:
    return aws.ClientError(
        {
            "Error": {"Code": code, "Message": "why"},
            "ResponseMetadata": {"HTTPStatusCode": status},
        },
        "GetObject",
    )


@pytest.mark.parametrize(
    ("error", "kind", "text"),
    [
        (refused("NoSuchKey", 404), "invalid_request", "no such object"),
        (refused("404", 404), "invalid_request", "no such object"),
        (refused("NoSuchBucket", 404), "invalid_request", "no such bucket"),
        (refused("PreconditionFailed", 412), "invalid_request", "changed during the run"),
        (refused("AccessDenied", 403), "auth", "AccessDenied: why"),
        (refused("403", 403), "auth", "403"),
        (refused("ExpiredToken", 400), "auth", "ExpiredToken"),
        (refused("SlowDown", 503), "rate_limit", "SlowDown"),
        (refused("RequestTimeout", 400), "timeout", "RequestTimeout"),
        (refused("ServiceUnavailable", 503), "unavailable", "ServiceUnavailable"),
        (refused("InternalError", 500), "unavailable", "InternalError"),
        (refused("InvalidArgument", 400), "invalid_request", "InvalidArgument"),
        (aws.NoCredentialsError(), "auth", "no key"),
        (aws.ReadTimeoutError(endpoint_url="http://x"), "timeout", "did not answer in time"),
        (aws.EndpointConnectionError(endpoint_url="http://x"), "unavailable", "connection"),
        (aws.ResponseStreamingError(error="cut"), "unavailable", "connection"),
        (aws.IncompleteReadError(actual_bytes=1, expected_bytes=2), "unavailable", "connection"),
    ],
)
def test_errors(error: Exception, kind: str, text: str) -> None:
    found = fail(error, "s3://b/k")
    assert (found.kind, text in found.message) == (kind, True), found.message
    assert found.retryable is (kind in ("rate_limit", "timeout", "unavailable"))


@pytest.mark.parametrize(
    ("path", "message"),
    [
        ("s3://plain/none.txt", "s3://plain/none.txt: no such object"),
        ("s3://nowhere/a.txt", "no such bucket"),
        ("s3://plain", "an address is s3://bucket/key"),
        ("s3:///a.txt", "an address is s3://bucket/key"),
    ],
)
def test_what_is_not_there(make: Make, path: str, message: str) -> None:
    with pytest.raises(DriverError) as error:
        make().read(path, "text")
    assert error.value.kind == "invalid_request"
    if "nowhere" not in path:  # a HEAD request has no body to say which of the two is missing
        assert message in error.value.message


@pytest.mark.parametrize("bucket", ["plain", "versioned"])
def test_probe(make: Make, store: Any, bucket: str) -> None:
    rows = {row.name: row.works for row in make(probe_bucket=bucket).probe()}
    assert rows == {
        "versioning": bucket == "versioned",
        "if-match": True,
        "addressing path": True,
        "addressing virtual": True,
        "checksums when_supported": True,
    }
    left = store.list_object_versions(Bucket=bucket)
    assert "Versions" not in left and "DeleteMarkers" not in left


def test_probe_says_why(make: Make, monkeypatch: pytest.MonkeyPatch) -> None:
    def broken(settings: dict[str, Any]) -> Any:
        client = make_client(settings)
        if settings["addressing_style"] == "virtual":
            monkeypatch.setattr(client, "head_object", raises)
        return client

    def raises(**_: Any) -> Any:
        raise aws.EndpointConnectionError(endpoint_url="http://b.minio.test")

    monkeypatch.setattr("skein_drivers_s3.driver.make_client", broken)
    [row] = [row for row in make(probe_bucket="plain").probe() if not row.works][1:]
    assert row.name == "addressing virtual" and "b.minio.test" in row.detail
    with pytest.raises(DriverError, match="probe needs the setting probe_bucket"):
        make().probe()


SETTINGS = {"region": "us-east-1"}


@pytest.mark.parametrize("bucket", ["plain", "versioned"])
def test_the_source_plugin(store: Any, bucket: str) -> None:
    source, uri = S3Source(), f"s3://{bucket}/a.txt"
    assert isinstance(source, Source) and source.scheme == "s3"
    assert not source.exists(uri, SETTINGS)
    store.put_object(Bucket=bucket, Key="a.txt", Body=b"one")
    assert source.exists(uri, SETTINGS)
    first = source.fingerprint(uri, SETTINGS)
    assert first == source.fingerprint(uri, SETTINGS)
    store.put_object(Bucket=bucket, Key="a.txt", Body=b"two")
    assert source.fingerprint(uri, SETTINGS) != first
    head = store.head_object(Bucket=bucket, Key="a.txt")
    expected = head["VersionId"] if bucket == "versioned" else head["ETag"]
    assert source.fingerprint(uri, SETTINGS) == expected


def test_the_plugin_is_registered() -> None:
    [entry] = entry_points(group="skein.sources", name="s3")
    assert entry.load() is S3Source


@pytest.mark.parametrize("name", ["ACCESS_KEY_ID", "SESSION_TOKEN"])
def test_a_key_with_a_line_break_is_in_no_message(tmp_path: Path, name: str) -> None:
    environ = {**ENVIRON, "SKEIN_DRIVERS__FILES__SESSION_TOKEN": "test-token-0123456789"}
    environ[f"SKEIN_DRIVERS__FILES__{name}"] = "hidden-value-4711\n"
    settings = {"endpoint_url": "http://127.0.0.1:9", "region": "us-east-1"}
    driver = driver_for_test(S3TemporaryFiles, root=tmp_path, settings=settings, environ=environ)
    with pytest.raises(DriverError) as error:
        driver.read("s3://plain/a.txt", "text")
    assert "hidden-value-4711" not in str(error.value)
    assert name.lower() in error.value.message and error.value.kind == "auth"
