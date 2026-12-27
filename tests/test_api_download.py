"""Every driver with `api_get` has `api_download`: idempotent, never read_only."""

import importlib
from pathlib import Path

import pytest

from skein_drivers_openapi import flags

PACKAGES = {
    path.parents[2].name: path.parent.name
    for path in Path(__file__).parents[1].glob("packages/*/src/skein_drivers_*/__init__.py")
}
WITH_RAW = {
    "argo_cd",
    "argo_workflows",
    "artifactory",
    "azure_devops",
    "bitbucket",
    "confluence",
    "discord",
    "gitea",
    "github",
    "gitlab",
    "jenkins",
    "jira",
    "mattermost",
    "nexus",
    "notion",
    "oci",
    "sentry",
    "slack",
    "snyk",
    "sonarqube",
    "teams",
    "telegram",
    "youtrack",
}


@pytest.mark.parametrize("folder", sorted(PACKAGES))
def test_api_download_stands_beside_api_get(folder: str) -> None:
    module = importlib.import_module(PACKAGES[folder])
    found = [
        flags(value)
        for value in vars(module).values()
        if isinstance(value, type) and hasattr(value, "api_get") and hasattr(value, "contract")
    ]
    assert bool(found) == (folder in WITH_RAW)
    for one in found:
        assert one["api_download"] == "idempotent"
