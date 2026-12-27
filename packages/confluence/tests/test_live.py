"""Read-only calls to Confluence Cloud, with SKEIN_CONFLUENCE_TEST_URL, _EMAIL and _TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_confluence import ConfluenceApi

URL = os.environ.get("SKEIN_CONFLUENCE_TEST_URL", "")
EMAIL = os.environ.get("SKEIN_CONFLUENCE_TEST_EMAIL", "")
TOKEN = os.environ.get("SKEIN_CONFLUENCE_TEST_TOKEN", "")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not (URL and EMAIL and TOKEN),
        reason="needs a site: SKEIN_CONFLUENCE_TEST_URL, _EMAIL and _TOKEN",
    ),
]


def test_a_site(tmp_path: Path) -> None:
    settings = {"base_url": URL, "email": EMAIL, "page_size": 2, "max_pages": 2}
    environ = {"SKEIN_DRIVERS__CONFLUENCE__TOKEN": TOKEN}
    driver = driver_for_test(ConfluenceApi, root=tmp_path, settings=settings, environ=environ)
    assert isinstance(driver.get_spaces()["results"], list)
