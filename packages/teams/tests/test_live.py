"""Calls to Teams: SKEIN_TEAMS_TEST_WEBHOOK posts one message to a channel for tests. With
SKEIN_TEAMS_TEST_TENANT, _CLIENT_ID, _CLIENT_SECRET and _TEAM the channels of a team are read."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_teams import TeamsApi

pytestmark = pytest.mark.live
HOOK = os.environ.get("SKEIN_TEAMS_TEST_WEBHOOK", "")
TENANT, CLIENT, SECRET, TEAM = (
    os.environ.get(f"SKEIN_TEAMS_TEST_{name}", "")
    for name in ("TENANT", "CLIENT_ID", "CLIENT_SECRET", "TEAM")
)


@pytest.mark.skipif(not HOOK, reason="needs a webhook of a channel for tests")
def test_one_message(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__TEAMS__WEBHOOK_URL": HOOK}
    api = driver_for_test(TeamsApi, root=tmp_path, settings={}, environ=environ)
    assert api.post_webhook("A test of skein-drivers-teams.")["accepted"]


@pytest.mark.skipif(not (TENANT and CLIENT and SECRET and TEAM), reason="needs an app and a team")
def test_the_channels(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__TEAMS__CLIENT_SECRET": SECRET}
    settings = {"tenant": TENANT, "client_id": CLIENT}
    api = driver_for_test(TeamsApi, root=tmp_path, settings=settings, environ=environ)
    assert api.channels(TEAM)["channels"]
