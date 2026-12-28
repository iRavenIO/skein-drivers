"""The kind of every provider error (docs/model.md · Errors)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model import errors
from skein_drivers_model.openai import OpenAIModel


@pytest.mark.parametrize(
    ("status", "kind"),
    [
        (429, "rate_limit"),
        (408, "timeout"),
        (401, "auth"),
        (403, "auth"),
        (409, "unavailable"),
        (425, "unavailable"),
        (500, "unavailable"),
        (503, "unavailable"),
        (529, "unavailable"),
        (400, "invalid_request"),
        (402, "invalid_request"),
        (404, "invalid_request"),
        (413, "invalid_request"),
        (422, "invalid_request"),
    ],
)
def test_the_kind_of_a_status(status: int, kind: str) -> None:
    assert errors.kind_of(status) == kind
    error = errors.from_status("p", "m", status, "no")
    assert error.kind == kind
    assert error.retryable is (kind in ("rate_limit", "timeout", "unavailable"))


@pytest.mark.parametrize(
    ("header", "seconds"),
    [("7", 7.0), ("1.5", 1.5), (None, None), ("", None), ("-1", None), ("nan", None),
     ("Wed, 21 Oct 2026 07:28:00 GMT", None)],
)  # fmt: skip
def test_the_wait_a_provider_asks_for(header: str | None, seconds: float | None) -> None:
    error = errors.from_status("p", "m", 429, "slow down", retry_after=header)
    assert error.retry_after_s == seconds


def test_the_kind_of_the_other_errors() -> None:
    assert errors.timeout("p", "m").kind == "timeout"
    assert errors.connection("p", "m", "no route").kind == "timeout"
    assert errors.truncated("p", "m").kind == "invalid_request"
    # The step's retry asks again; the core does not repeat the call by itself.
    unusable = errors.unusable("p", "m", "the answer is not JSON")
    assert (unusable.kind, unusable.retryable) == ("invalid_request", True)


def test_every_provider_passes_the_kind_and_the_wait_on(provider: Any, tmp_path: Path) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        response: httpx.Response = provider.error(429)
        response.headers["retry-after"] = "7"
        return response

    with pytest.raises(DriverError) as error:
        provider.make(tmp_path, handler).complete("x")
    assert (error.value.kind, error.value.retry_after_s) == ("rate_limit", 7.0)


@pytest.mark.parametrize("key", ["sk-hidden-0123\n", "sk-hidden\n0123"])
def test_a_key_with_a_line_break_is_still_masked(tmp_path: Path, key: str) -> None:
    # What the HTTP library says of such a key: the line break is written as two characters.
    said = f"Illegal header value {f'Bearer {key}'.encode()!r}"
    environ = {"SKEIN_DRIVERS__MODEL__API_KEY": key}
    driver: Any = driver_for_test(OpenAIModel, tmp_path, {"model": "m"}, environ)
    error = errors.connection("p", "m", said, driver._excerpt)
    assert "hidden" not in error.message and "0123" not in error.message
