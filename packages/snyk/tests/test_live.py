"""Read-only calls, with SKEIN_SNYK_TEST_ORGANIZATION and SKEIN_SNYK_TEST_TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_snyk import SnykApi

ORGANIZATION = os.environ.get("SKEIN_SNYK_TEST_ORGANIZATION", "")
TOKEN = os.environ.get("SKEIN_SNYK_TEST_TOKEN", "")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not (ORGANIZATION and TOKEN), reason="needs SKEIN_SNYK_TEST_ORGANIZATION and _TOKEN"
    ),
]


def test_the_projects_of_the_organisation(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__SNYK__TOKEN": TOKEN}
    settings = {"max_pages": 1}
    driver = driver_for_test(SnykApi, root=tmp_path, settings=settings, environ=environ)
    assert "data" in driver.list_org_projects(ORGANIZATION)
