"""Read-only calls to Bitbucket Cloud. As nobody to a public repository; with
SKEIN_BITBUCKET_TEST_TOKEN also to the private one in SKEIN_BITBUCKET_TEST_REPOSITORY."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest
from skein.testing import driver_for_test

from skein_drivers_bitbucket import BitbucketApi

pytestmark = pytest.mark.live
TOKEN = os.environ.get("SKEIN_BITBUCKET_TEST_TOKEN", "")
REPOSITORY = os.environ.get("SKEIN_BITBUCKET_TEST_REPOSITORY", "")  # workspace/repository


def make(root: Path, token: str = "") -> Any:
    settings = {"page_size": 2, "max_pages": 2} | ({} if token else {"auth": "none"})
    environ = {"SKEIN_DRIVERS__BITBUCKET__TOKEN": token} if token else {}
    return driver_for_test(BitbucketApi, root=root, settings=settings, environ=environ)


def test_a_public_repository(tmp_path: Path) -> None:
    found = make(tmp_path).get_repositories_pullrequests("atlassian", "python-bitbucket")
    assert isinstance(found["values"], list)


@pytest.mark.skipif(
    not (TOKEN and REPOSITORY),
    reason="needs SKEIN_BITBUCKET_TEST_TOKEN and SKEIN_BITBUCKET_TEST_REPOSITORY",
)
def test_a_private_repository(tmp_path: Path) -> None:
    workspace, name = REPOSITORY.split("/")
    assert make(tmp_path, TOKEN).get_repositories_by_repo_slug(workspace, name)["slug"] == name
