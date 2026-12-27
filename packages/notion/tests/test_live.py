"""Read-only calls to Notion, with SKEIN_NOTION_TEST_TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_notion import NotionApi

TOKEN = os.environ.get("SKEIN_NOTION_TEST_TOKEN", "")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not TOKEN, reason="needs SKEIN_NOTION_TEST_TOKEN"),
]


def test_who_the_token_is(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__NOTION__TOKEN": TOKEN}
    driver = driver_for_test(NotionApi, root=tmp_path, settings={}, environ=environ)
    assert driver.api_get("/v1/users/me")["object"] == "user"
