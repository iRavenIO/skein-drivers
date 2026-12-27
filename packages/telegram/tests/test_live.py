"""A read-only call to Telegram, with SKEIN_TELEGRAM_TEST_TOKEN."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_telegram import TelegramApi

pytestmark = pytest.mark.live
TOKEN = os.environ.get("SKEIN_TELEGRAM_TEST_TOKEN", "")


@pytest.mark.skipif(not TOKEN, reason="needs a bot: set SKEIN_TELEGRAM_TEST_TOKEN")
def test_the_bot(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__TELEGRAM__TOKEN": TOKEN}
    telegram = driver_for_test(TelegramApi, root=tmp_path, environ=environ)
    assert telegram.api_get("getMe")["is_bot"]
