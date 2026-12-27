"""Read-only calls to Jira Cloud. With SKEIN_JIRA_TEST_URL, SKEIN_JIRA_TEST_EMAIL and
SKEIN_JIRA_TEST_TOKEN they go to that site; without them to a public one, as nobody."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_jira import JiraApi

pytestmark = pytest.mark.live
URL = os.environ.get("SKEIN_JIRA_TEST_URL", "")
EMAIL = os.environ.get("SKEIN_JIRA_TEST_EMAIL", "")
TOKEN = os.environ.get("SKEIN_JIRA_TEST_TOKEN", "")
OWN = bool(URL and EMAIL and TOKEN)
PUBLIC, PROJECT = "https://hibernate.atlassian.net", "HHH"
own = pytest.mark.skipif(
    not OWN,
    reason="needs a site: set SKEIN_JIRA_TEST_URL, SKEIN_JIRA_TEST_EMAIL, SKEIN_JIRA_TEST_TOKEN",
)
public = pytest.mark.skipif(OWN, reason="asks for a project of a public site")


def make(root: Path, **more: Any) -> Any:
    settings = {"base_url": URL, "email": EMAIL} if OWN else {"base_url": PUBLIC, "auth": "none"}
    environ = {"SKEIN_DRIVERS__JIRA__TOKEN": TOKEN} if OWN else {}
    return driver_for_test(JiraApi, root=root, settings=settings | more, environ=environ)


@own
def test_a_site(tmp_path: Path) -> None:
    jira = make(tmp_path, page_size=2, max_pages=2)
    assert jira.get_current_user()["accountId"]
    assert isinstance(jira.search_projects()["values"], list)


@public
def test_a_search_of_more_than_one_page(tmp_path: Path) -> None:
    jira = make(tmp_path, page_size=2, max_pages=2)
    found = jira.search_and_reconsile_issues_using_jql(
        f"project = {PROJECT} order by created", fields=["summary", "status"]
    )
    assert len({issue["key"] for issue in found["issues"]}) == 4
    assert found["issues"][0]["fields"].keys() == {"summary", "status"}


@public
def test_a_list_of_more_than_one_page(tmp_path: Path) -> None:
    jira = make(tmp_path, page_size=2, max_pages=2)
    assert len({project["id"] for project in jira.search_projects()["values"]}) == 4
    assert len({comment["id"] for comment in jira.get_comments(f"{PROJECT}-1")["comments"]}) == 4


@public
def test_a_list_to_its_end(tmp_path: Path) -> None:
    found = make(tmp_path, page_size=20).get_comments(f"{PROJECT}-1")
    assert len({comment["id"] for comment in found["comments"]}) == found["total"] > 20


@public
def test_an_issue_that_does_not_exist(tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="does not exist") as error:
        make(tmp_path).get_issue(f"{PROJECT}-0")
    assert error.value.kind == "not_found"


@public
def test_a_call_that_needs_a_token(tmp_path: Path) -> None:
    with pytest.raises(DriverError) as error:
        make(tmp_path).get_current_user()
    assert error.value.kind == "auth"
