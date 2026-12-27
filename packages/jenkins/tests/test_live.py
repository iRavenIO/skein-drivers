"""Read-only calls to a Jenkins server, with SKEIN_JENKINS_TEST_URL, SKEIN_JENKINS_TEST_USER and
SKEIN_JENKINS_TEST_TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_jenkins import JenkinsApi

pytestmark = pytest.mark.live
URL = os.environ.get("SKEIN_JENKINS_TEST_URL", "")
USER = os.environ.get("SKEIN_JENKINS_TEST_USER", "")
TOKEN = os.environ.get("SKEIN_JENKINS_TEST_TOKEN", "")


@pytest.mark.skipif(not (URL and USER and TOKEN), reason="needs a server: set the three variables")
def test_a_server(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__JENKINS__TOKEN": TOKEN}
    jenkins = driver_for_test(
        JenkinsApi, root=tmp_path, settings={"base_url": URL, "user": USER}, environ=environ
    )
    assert "jobs" in jenkins.api_get("/api/json", {"tree": "jobs[name]"})
