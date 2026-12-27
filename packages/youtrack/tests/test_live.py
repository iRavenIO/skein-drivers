"""Read-only calls to YouTrack. With SKEIN_YOUTRACK_TEST_URL and SKEIN_YOUTRACK_TEST_TOKEN they go
to that installation; without them to youtrack.jetbrains.com, as nobody."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_youtrack import YouTrackApi

pytestmark = pytest.mark.live
URL = os.environ.get("SKEIN_YOUTRACK_TEST_URL", "")
TOKEN = os.environ.get("SKEIN_YOUTRACK_TEST_TOKEN", "")
OWN = bool(URL and TOKEN)


def test_issues(tmp_path: Path) -> None:
    settings = {"base_url": URL if OWN else "https://youtrack.jetbrains.com", "max_pages": 1}
    settings |= {} if OWN else {"auth": "none"}
    environ = {"SKEIN_DRIVERS__YOUTRACK__TOKEN": TOKEN} if OWN else {}
    driver = driver_for_test(YouTrackApi, root=tmp_path, settings=settings, environ=environ)
    assert isinstance(driver.get_issues(fields="idReadable"), list)
