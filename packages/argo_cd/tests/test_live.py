"""Read-only calls, with SKEIN_ARGOCD_TEST_URL and SKEIN_ARGOCD_TEST_TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_argo_cd import ArgoCdApi

URL = os.environ.get("SKEIN_ARGOCD_TEST_URL", "")
TOKEN = os.environ.get("SKEIN_ARGOCD_TEST_TOKEN", "")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not (URL and TOKEN), reason="needs SKEIN_ARGOCD_TEST_URL and _TOKEN"),
]


def test_the_version_of_the_server(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__ARGOCD__TOKEN": TOKEN}
    driver = driver_for_test(ArgoCdApi, root=tmp_path, settings={"base_url": URL}, environ=environ)
    assert "Version" in driver.version_service_version()
