"""Read-only calls to GitHub itself, on public repositories. With SKEIN_GITHUB_TEST_TOKEN they
use it; without it they ask as nobody, which GitHub allows 60 times an hour."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_github import GitHubApi

pytestmark = pytest.mark.live
TOKEN = os.environ.get("SKEIN_GITHUB_TEST_TOKEN", "")
REPO = ("octocat", "Hello-World")


def make(root: Path, **more: Any) -> Any:
    settings = more if TOKEN else {"auth": "none", **more}
    environ = {"SKEIN_DRIVERS__GITHUB__TOKEN": TOKEN} if TOKEN else {}
    return driver_for_test(GitHubApi, root=root, settings=settings, environ=environ)


@pytest.fixture
def github(tmp_path: Path) -> Any:
    return make(tmp_path)


def test_a_repository(github: Any) -> None:
    assert github.repos_get(*REPO)["full_name"] == "octocat/Hello-World"


def test_a_list_of_more_than_one_page(tmp_path: Path) -> None:
    # The repository has three branches or more.
    github = make(tmp_path, page_size=1, max_pages=2)
    assert len(github.repos_list_branches(*REPO)) == 2


def test_a_file_in_a_folder(github: Any) -> None:
    repo = ("github", "rest-api-description")
    found = github.repos_get_content(*repo, "descriptions/api.github.com/CHANGELOG.md")
    assert (found["type"], found["name"]) == ("file", "CHANGELOG.md")


def test_a_repository_that_does_not_exist(github: Any) -> None:
    with pytest.raises(DriverError) as error:
        github.repos_get("octocat", "there-is-no-such-repository")
    assert error.value.kind == "not_found"


def test_a_raw_call(github: Any) -> None:
    assert "hooks" in github.api_get("/meta")


@pytest.mark.skipif(not TOKEN, reason="GraphQL needs a token: set SKEIN_GITHUB_TEST_TOKEN")
def test_graphql(github: Any) -> None:
    document = '{ repository(owner: "octocat", name: "Hello-World") { nameWithOwner } }'
    assert github.graphql_read(document) == {"repository": {"nameWithOwner": "octocat/Hello-World"}}
