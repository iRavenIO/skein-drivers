"""Read-only calls, with SKEIN_MATTERMOST_TEST_URL and SKEIN_MATTERMOST_TEST_TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_mattermost import MattermostApi

URL = os.environ.get("SKEIN_MATTERMOST_TEST_URL", "")
TOKEN = os.environ.get("SKEIN_MATTERMOST_TEST_TOKEN", "")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not (URL and TOKEN),
        reason="needs SKEIN_MATTERMOST_TEST_URL and SKEIN_MATTERMOST_TEST_TOKEN",
    ),
]


def test_who_the_token_is(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__MATTERMOST__TOKEN": TOKEN}
    mattermost = driver_for_test(
        MattermostApi, root=tmp_path, settings={"base_url": URL}, environ=environ
    )
    me = mattermost.api_get("/api/v4/users/me")
    assert mattermost.get_user_by_email(me["email"])["id"] == me["id"]
