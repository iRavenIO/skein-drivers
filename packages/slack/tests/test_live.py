"""Read-only calls to Slack. With SKEIN_SLACK_TEST_TOKEN they ask for that workspace; without it
only what Slack says to a token that is not one."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_slack import SlackApi

pytestmark = pytest.mark.live
TOKEN = os.environ.get("SKEIN_SLACK_TEST_TOKEN", "")
own = pytest.mark.skipif(not TOKEN, reason="needs a workspace: set SKEIN_SLACK_TEST_TOKEN")


def make(root: Path, token: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__SLACK__TOKEN": token}
    return driver_for_test(SlackApi, root=root, settings=settings, environ=environ)


@own
def test_a_workspace(tmp_path: Path) -> None:
    slack = make(tmp_path, TOKEN, page_size=2, max_pages=2)
    assert slack.api_get("/auth.test")["team_id"]
    assert isinstance(slack.conversations_list()["channels"], list)


@pytest.mark.parametrize("name", ["conversations_list", "chat_post_message"])
def test_a_token_that_is_not_one(tmp_path: Path, name: str) -> None:
    given = {"channel": "C0", "text": "x"} if name == "chat_post_message" else {}
    with pytest.raises(DriverError, match="invalid_auth") as error:
        getattr(make(tmp_path, "not-a-token"), name)(**given)
    assert error.value.kind == "auth"


def test_a_method_that_does_not_exist(tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="unknown_method") as error:
        make(tmp_path, "not-a-token").api_post("/no.method")
    assert error.value.kind == "invalid_request"
