"""Read-only calls, with SKEIN_AZURE_DEVOPS_TEST_ORGANIZATION and _TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_azure_devops import AzureDevopsApi

ORGANIZATION = os.environ.get("SKEIN_AZURE_DEVOPS_TEST_ORGANIZATION", "")
TOKEN = os.environ.get("SKEIN_AZURE_DEVOPS_TEST_TOKEN", "")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not (ORGANIZATION and TOKEN), reason="needs SKEIN_AZURE_DEVOPS_TEST_ORGANIZATION and _TOKEN"
    ),
]


def test_the_projects_of_the_organisation(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__AZUREDEVOPS__TOKEN": TOKEN}
    driver = driver_for_test(AzureDevopsApi, root=tmp_path, settings={}, environ=environ)
    assert "value" in driver.api_get(f"/{ORGANIZATION}/_apis/projects")
