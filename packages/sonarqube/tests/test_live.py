"""Read-only calls. As nobody to a public project on sonarcloud.io; with
SKEIN_SONARQUBE_TEST_URL and SKEIN_SONARQUBE_TEST_TOKEN to one's own server."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest
from skein.testing import driver_for_test

from skein_drivers_sonarqube import SonarQubeApi

pytestmark = pytest.mark.live
URL = os.environ.get("SKEIN_SONARQUBE_TEST_URL", "")
TOKEN = os.environ.get("SKEIN_SONARQUBE_TEST_TOKEN", "")


def make(root: Path, url: str, token: str = "") -> Any:
    settings: dict[str, Any] = {"base_url": url, "page_size": 2, "max_pages": 2}
    environ = {"SKEIN_DRIVERS__SONARQUBE__TOKEN": token} if token else {}
    if not token:
        settings["auth"] = "none"
    return driver_for_test(SonarQubeApi, root=root, settings=settings, environ=environ)


def test_a_public_project(tmp_path: Path) -> None:
    sonar = make(tmp_path, "https://sonarcloud.io")
    project = "SonarSource_sonarqube"
    assert sonar.api_qualitygates_project_status(projectKey=project)["projectStatus"]
    assert len(sonar.api_issues_search(componentKeys=project)["issues"]) == 4


@pytest.mark.skipif(
    not (URL and TOKEN),
    reason="needs a server: set SKEIN_SONARQUBE_TEST_URL and SKEIN_SONARQUBE_TEST_TOKEN",
)
def test_ones_own_server(tmp_path: Path) -> None:
    assert isinstance(make(tmp_path, URL, TOKEN).api_get("/api/webservices/list"), dict)
