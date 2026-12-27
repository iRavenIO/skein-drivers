"""Read-only calls. As nobody to a public repository on gitea.com and on codeberg.org; with
SKEIN_GITEA_TEST_URL (with /api/v1) and SKEIN_GITEA_TEST_TOKEN to one's own server."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest
from skein.testing import driver_for_test

from skein_drivers_gitea import GiteaApi

pytestmark = pytest.mark.live
URL = os.environ.get("SKEIN_GITEA_TEST_URL", "")
TOKEN = os.environ.get("SKEIN_GITEA_TEST_TOKEN", "")


def make(root: Path, url: str, token: str = "") -> Any:
    settings: dict[str, Any] = {"base_url": url, "page_size": 2, "max_pages": 2}
    environ = {"SKEIN_DRIVERS__GITEA__TOKEN": token} if token else {}
    if not token:
        settings["auth"] = "none"
    return driver_for_test(GiteaApi, root=root, settings=settings, environ=environ)


@pytest.mark.parametrize(
    ("url", "owner", "repo"),
    [
        ("https://gitea.com/api/v1", "gitea", "tea"),
        ("https://codeberg.org/api/v1", "forgejo", "forgejo"),
    ],
)
def test_a_public_repository(tmp_path: Path, url: str, owner: str, repo: str) -> None:
    found = make(tmp_path, url).repo_list_pull_requests(owner, repo, state="all")
    assert len({pull["number"] for pull in found}) == 4


@pytest.mark.skipif(
    not (URL and TOKEN),
    reason="needs a server: set SKEIN_GITEA_TEST_URL and SKEIN_GITEA_TEST_TOKEN",
)
def test_ones_own_server(tmp_path: Path) -> None:
    assert make(tmp_path, URL, TOKEN).user_get_current()["login"]
