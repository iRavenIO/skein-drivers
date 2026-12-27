"""Read-only calls, with SKEIN_SENTRY_TEST_ORGANIZATION and SKEIN_SENTRY_TEST_TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_sentry import SentryApi

ORGANIZATION = os.environ.get("SKEIN_SENTRY_TEST_ORGANIZATION", "")
TOKEN = os.environ.get("SKEIN_SENTRY_TEST_TOKEN", "")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not (ORGANIZATION and TOKEN),
        reason="needs SKEIN_SENTRY_TEST_ORGANIZATION and SKEIN_SENTRY_TEST_TOKEN",
    ),
]


def test_the_issues_and_releases(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__SENTRY__TOKEN": TOKEN}
    sentry = driver_for_test(
        SentryApi, root=tmp_path, settings={"page_size": 2, "max_pages": 2}, environ=environ
    )
    assert isinstance(sentry.list_organization_issues(ORGANIZATION), list)
    assert isinstance(sentry.list_organization_releases(ORGANIZATION), list)
