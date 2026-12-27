"""What the log of the HTTP libraries says of a request: not the whole address."""

from __future__ import annotations

import logging
from pathlib import Path

import httpx2 as httpx
import pytest
from pets import PetsApi, Reply, service
from skein.testing import driver_for_test


def test_the_log_of_a_driver_has_no_whole_address(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    moved = {"Location": "/there?sig=hidden-in-the-answer"}
    with service(lambda asked: Reply(200, "[]", moved)) as api:
        driver: PetsApi = driver_for_test(
            PetsApi,
            tmp_path,
            {"base_url": api.url},
            {"SKEIN_DRIVERS__PETS__TOKEN": "token-of-the-test"},
        )
        driver.api_get("/a/token-of-the-test", params={"key": "hidden-in-the-query"})
        assert "hidden" not in caplog.text and "token-of-the-test" not in caplog.text
        assert f'HTTP Request: GET {api.url}/a/*** "HTTP/' in caplog.text
        # a request of the program's own is logged as before
        httpx.get(api.url + "/mine?key=my-own")
    assert "/mine?key=my-own" in caplog.text
