"""Read-only calls to a Nexus server, with SKEIN_NEXUS_TEST_URL, SKEIN_NEXUS_TEST_USER and
SKEIN_NEXUS_TEST_PASSWORD."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_nexus import NexusApi

pytestmark = pytest.mark.live
URL = os.environ.get("SKEIN_NEXUS_TEST_URL", "")
USER = os.environ.get("SKEIN_NEXUS_TEST_USER", "")
PASSWORD = os.environ.get("SKEIN_NEXUS_TEST_PASSWORD", "")


@pytest.mark.skipif(not (URL and USER and PASSWORD), reason="needs a server: set the variables")
def test_a_server(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__NEXUS__TOKEN": PASSWORD}
    api = driver_for_test(
        NexusApi, root=tmp_path, settings={"base_url": URL, "user": USER}, environ=environ
    )
    assert api.list_status() == {"available": True}
    assert isinstance(api.list_repositories(), list)
