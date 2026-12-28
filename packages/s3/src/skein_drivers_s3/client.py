"""The S3 client from the settings, addresses, and errors as `DriverError` (docs/s3.md)."""

from __future__ import annotations

import contextlib
import re
from collections.abc import Iterator, Mapping
from typing import Any

import boto3
from botocore import exceptions as aws
from botocore.config import Config
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_files.local import LocalFiles

SCHEME = "s3://"
VERSION, ETAG = "#version=", "#etag="  # after the address: the content that is meant
STYLES = ("auto", "path", "virtual")
CHECKSUMS = ("when_required", "when_supported")

MISSING = {"404", "NoSuchKey", "NoSuchVersion", "NoSuchBucket"}
CHANGED = {"412", "PreconditionFailed"}
AUTH = {
    "401",
    "403",
    "AccessDenied",
    "InvalidAccessKeyId",
    "SignatureDoesNotMatch",
    "ExpiredToken",
    "InvalidToken",
    "AccountProblem",
    "RequestTimeTooSkewed",
}
BUSY = {"429", "SlowDown", "Throttling", "ThrottlingException", "TooManyRequests"}
SLOW = {"408", "RequestTimeout"}
# Control characters, and the signs that turn the direction of writing. They can change what a
# terminal shows. Joiners stay, so emoji and the letters of every language stay as they are.
CONTROLS = re.compile("[\\x00-\\x1f\\x7f-\\x9f\\u061c\\u200e\\u200f\\u202a-\\u202e\\u2066-\\u2069]")


class S3Config(LocalFiles.Config):
    """The settings: those of `LocalFiles` for local paths, and the store."""

    endpoint_url: str = setting("", doc="The address of the store. Empty: AWS.")
    region: str = setting("", doc="The region; some stores need auto or us-east-1.")
    addressing_style: str = setting(
        "auto", doc="auto, path or virtual. Many stores of one's own need path."
    )
    checksums: str = setting(
        "when_required", doc="when_required, or when_supported (not every store takes these)."
    )
    multipart_chunk_mb: int = setting(16, doc="The size of a part of a large upload, in MiB.")
    timeout_s: float = setting(60.0, doc="Seconds without an answer before a request gives up.")
    access_key_id: str = setting(secret=True, doc="The access key.")
    secret_access_key: str = setting(secret=True, doc="The secret key of the access key.")
    probe_bucket: str = setting("", doc="The bucket that `probe` writes a small object into.")

    def __post_init__(self) -> None:
        for name, value, known in (
            ("addressing_style", self.addressing_style, STYLES),
            ("checksums", self.checksums, CHECKSUMS),
        ):
            if value not in known:
                raise ValueError(f"{name} is one of {', '.join(known)}, not {value!r}")
        if not 5 <= self.multipart_chunk_mb <= 5120:
            raise ValueError("multipart_chunk_mb is 5 to 5120: S3 takes no smaller or larger part")


DEFAULTS = {
    "endpoint_url": "",
    "region": "",
    "addressing_style": "auto",
    "checksums": "when_required",
    "timeout_s": 60.0,
}


def make_client(settings: Mapping[str, Any]) -> Any:
    """A client that sends each request once: the core tries a failed call again."""
    values = {**DEFAULTS, **settings}
    for name in ("access_key_id", "secret_access_key", "session_token"):
        # The SDK quotes a header it cannot send, and with it the key.
        if not str(values.get(name) or "").isprintable():
            text = f"{name} holds a line break or another control character"
            raise DriverError(f"the S3 settings are wrong: {text}", kind="auth")
    config = Config(
        retries={"total_max_attempts": 1},
        connect_timeout=values["timeout_s"],
        read_timeout=values["timeout_s"],
        request_checksum_calculation=values["checksums"],
        response_checksum_validation=values["checksums"],
        s3={"addressing_style": values["addressing_style"]},
    )
    try:
        # a session of its own: the default one is not safe in several threads
        return boto3.session.Session().client(
            "s3",
            endpoint_url=values["endpoint_url"] or None,
            region_name=values["region"] or None,
            aws_access_key_id=values.get("access_key_id") or None,
            aws_secret_access_key=values.get("secret_access_key") or None,
            aws_session_token=values.get("session_token") or None,
            config=config,
        )
    except (aws.BotoCoreError, ValueError) as error:
        raise DriverError(f"the S3 settings are wrong: {error}", kind="invalid_request") from None


def split(uri: str) -> tuple[str, str]:
    """The bucket and the key of an address."""
    bucket, _, key = uri[len(SCHEME) :].partition("/")
    if not bucket or not key:
        raise DriverError(f"{uri}: an address is s3://bucket/key", kind="invalid_request")
    return bucket, key


def _one_line(text: str) -> str:
    """The text on one line, without control characters."""
    return " ".join(CONTROLS.sub(" ", text).split())


def is_missing(error: aws.ClientError) -> bool:
    return str(error.response.get("Error", {}).get("Code")) in MISSING


def fail(error: Exception, shown: str) -> DriverError:
    """The `DriverError` of an exception of the SDK (docs/s3.md · Errors)."""
    if isinstance(error, aws.ClientError):
        return _refused(error, shown)
    if isinstance(error, aws.NoCredentialsError | aws.PartialCredentialsError):
        text = "no key: set access_key_id and secret_access_key"
        return DriverError(f"{shown}: {text}", kind="auth")
    if isinstance(error, aws.ConnectTimeoutError | aws.ReadTimeoutError):
        return DriverError(f"{shown}: the store did not answer in time", kind="timeout")
    if isinstance(error, aws.HTTPClientError | aws.IncompleteReadError | aws.ConnectionError):
        text = _one_line(f"{shown}: the connection failed: {error}")
        return DriverError(text, kind="unavailable")
    return DriverError(_one_line(f"{shown}: {error}"), kind="invalid_request")


def _refused(error: aws.ClientError, shown: str) -> DriverError:
    given = error.response.get("Error", {})
    status = int(error.response.get("ResponseMetadata", {}).get("HTTPStatusCode") or 0)
    code, message = str(given.get("Code") or status), given.get("Message") or ""
    names = {code, str(status)}
    if code == "NoSuchBucket":
        return DriverError(f"{shown}: no such bucket", kind="invalid_request")
    if names & MISSING:
        return DriverError(f"{shown}: no such object", kind="invalid_request")
    if names & CHANGED:
        text = f"{shown}: the object changed during the run"
        return DriverError(text, kind="invalid_request")
    text = _one_line(f"{shown}: {code}: {message}")
    if names & AUTH:
        return DriverError(text, kind="auth")
    if names & BUSY:
        return DriverError(text, kind="rate_limit")
    if names & SLOW:
        return DriverError(text, kind="timeout")
    return DriverError(text, kind="unavailable" if status >= 500 else "invalid_request")


@contextlib.contextmanager
def errors(shown: str) -> Iterator[None]:
    """Every exception of the SDK in this block becomes a `DriverError`."""
    try:
        yield
    except (aws.ClientError, aws.BotoCoreError) as error:
        raise fail(error, shown) from None
