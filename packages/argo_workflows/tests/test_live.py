"""Read-only calls, with SKEIN_ARGO_TEST_URL and SKEIN_ARGO_TEST_TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_argo_workflows import ArgoWorkflowsApi

URL = os.environ.get("SKEIN_ARGO_TEST_URL", "")
TOKEN = os.environ.get("SKEIN_ARGO_TEST_TOKEN", "")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not (URL and TOKEN), reason="needs SKEIN_ARGO_TEST_URL and _TOKEN"),
]


def test_the_version_of_the_server(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__ARGOWORKFLOWS__TOKEN": TOKEN}
    settings = {"base_url": URL}
    driver = driver_for_test(ArgoWorkflowsApi, root=tmp_path, settings=settings, environ=environ)
    assert "version" in driver.info_service_get_version()
