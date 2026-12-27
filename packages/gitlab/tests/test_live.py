"""Read-only calls to a GitLab. With SKEIN_GITLAB_TEST_URL and SKEIN_GITLAB_TEST_TOKEN they go to
that instance; without them to a public project on gitlab.com, as nobody."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_gitlab import GitLabApi

pytestmark = pytest.mark.live
URL = os.environ.get("SKEIN_GITLAB_TEST_URL", "")
TOKEN = os.environ.get("SKEIN_GITLAB_TEST_TOKEN", "")
OWN = bool(URL and TOKEN)
PROJECT = "gitlab-org/gitlab-runner"
own = pytest.mark.skipif(
    not OWN, reason="needs an instance: set SKEIN_GITLAB_TEST_URL and SKEIN_GITLAB_TEST_TOKEN"
)
public = pytest.mark.skipif(OWN, reason="asks for a project on gitlab.com")


def make(root: Path, **more: Any) -> Any:
    settings = {"base_url": URL} if OWN else {"auth": "none"}
    environ = {"SKEIN_DRIVERS__GITLAB__TOKEN": TOKEN} if OWN else {}
    return driver_for_test(GitLabApi, root=root, settings=settings | more, environ=environ)


@own
def test_an_instance(tmp_path: Path) -> None:
    gitlab = make(tmp_path, page_size=2, max_pages=2)
    assert gitlab.get_version()["version"]
    assert isinstance(gitlab.get_projects(membership=True, order_by="id"), list)
    assert gitlab.graphql_read("{ currentUser { username } }")["currentUser"]["username"]


@public
@pytest.mark.parametrize(
    "name", ["get_projects_issues", "get_projects_merge_requests", "get_projects_repository_tree"]
)
def test_a_list_of_more_than_one_page(tmp_path: Path, name: str) -> None:
    found = getattr(make(tmp_path, page_size=2, max_pages=2), name)(PROJECT)
    assert len({one["id"] for one in found}) == 4


@public
def test_several_values(tmp_path: Path) -> None:
    found = make(tmp_path).get_projects_merge_requests(PROJECT, iids=[1, 2])
    assert {one["iid"] for one in found} == {1, 2}


@public
def test_a_file_in_a_folder(tmp_path: Path) -> None:
    path = "docs/_index.md"
    found = make(tmp_path).get_projects_repository_files_by_file_path(PROJECT, path, "main")
    assert found["file_path"] == path


@public
def test_a_project_that_does_not_exist(tmp_path: Path) -> None:
    with pytest.raises(DriverError) as error:
        make(tmp_path).get_projects_by_id("gitlab-org/there-is-no-such-project")
    assert error.value.kind == "not_found"


@public
def test_graphql(tmp_path: Path) -> None:
    document = "query P($path: ID!) { project(fullPath: $path) { fullPath } }"
    found = make(tmp_path).graphql_read(document, {"path": PROJECT})
    assert found == {"project": {"fullPath": PROJECT}}
