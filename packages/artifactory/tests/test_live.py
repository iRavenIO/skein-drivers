"""Read-only calls to an Artifactory server, with SKEIN_ARTIFACTORY_TEST_URL and
SKEIN_ARTIFACTORY_TEST_TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_artifactory import ArtifactoryApi

pytestmark = pytest.mark.live
URL = os.environ.get("SKEIN_ARTIFACTORY_TEST_URL", "")
TOKEN = os.environ.get("SKEIN_ARTIFACTORY_TEST_TOKEN", "")


@pytest.mark.skipif(not (URL and TOKEN), reason="needs a server: set the two variables")
def test_a_server(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__ARTIFACTORY__TOKEN": TOKEN}
    api = driver_for_test(
        ArtifactoryApi, root=tmp_path, settings={"base_url": URL}, environ=environ
    )
    assert isinstance(api.api_get("/api/repositories"), list)
    assert "results" in api.search('items.find({"type": "file"}).limit(1)')
