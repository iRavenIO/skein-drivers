"""Read-only calls, with SKEIN_DISCORD_TEST_TOKEN and SKEIN_DISCORD_TEST_CHANNEL."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_discord import DiscordApi

TOKEN = os.environ.get("SKEIN_DISCORD_TEST_TOKEN", "")
CHANNEL = os.environ.get("SKEIN_DISCORD_TEST_CHANNEL", "")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not (TOKEN and CHANNEL),
        reason="needs SKEIN_DISCORD_TEST_TOKEN and SKEIN_DISCORD_TEST_CHANNEL",
    ),
]


def test_the_messages_of_a_channel(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__DISCORD__TOKEN": TOKEN}
    discord = driver_for_test(DiscordApi, root=tmp_path, settings={}, environ=environ)
    assert discord.get_channel(CHANNEL)["id"] == CHANNEL
    assert isinstance(discord.list_messages(CHANNEL, limit=3), list)
