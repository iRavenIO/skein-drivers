"""What the log of the HTTP libraries says of a request: not the whole address."""

from __future__ import annotations

import logging
from collections.abc import Callable
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import httpx2
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model.anthropic import AnthropicModel
from skein_drivers_model.gemini import GeminiModel
from skein_drivers_model.minimax import MiniMaxSpeech
from skein_drivers_model.openai import sdk_call

ADDRESS = "http://model.invalid/hidden-path?key=hidden-query"


def ask() -> Any:
    """A request as an SDK sends one."""
    answer = httpx2.Response(200)
    with httpx2.Client(transport=httpx2.MockTransport(lambda request: answer)) as client:
        client.get(ADDRESS)
    return {}


def made(cls: type[Any], folder: Path) -> Any:
    binding = "SPEECH" if cls is MiniMaxSpeech else "MODEL"
    environ = {f"SKEIN_DRIVERS__{binding}__API_KEY": "k-of-test"}
    return driver_for_test(cls, root=folder, settings={"model": "m"}, environ=environ)


def openai_way(folder: Path) -> None:
    sdk_call("openai", "m", str, ask)


def gemini_way(folder: Path) -> None:
    made(GeminiModel, folder)._sdk("m", ask)


def anthropic_way(folder: Path) -> None:
    model = made(AnthropicModel, folder)
    messages = SimpleNamespace(create=lambda **given: ask())
    model._client = lambda: SimpleNamespace(messages=messages)
    model._request({})


def minimax_way(folder: Path) -> None:
    speech = made(MiniMaxSpeech, folder)
    transport = httpx2.MockTransport(lambda request: httpx2.Response(200, json={}))
    speech._http = lambda: httpx2.Client(transport=transport)
    speech._post(ADDRESS, {})


@pytest.mark.parametrize("way", [openai_way, gemini_way, anthropic_way, minimax_way])
def test_the_log_of_a_call_has_no_whole_address(
    tmp_path: Path, caplog: pytest.LogCaptureFixture, way: Callable[[Path], None]
) -> None:
    caplog.set_level(logging.INFO)
    way(tmp_path)
    assert "http://model.invalid " in caplog.text and "hidden" not in caplog.text
    ask()
    assert ADDRESS in caplog.text  # a request of the program's own is logged as before


def test_a_base_url_that_is_no_address(tmp_path: Path) -> None:
    speech = made(MiniMaxSpeech, tmp_path)
    with pytest.raises(DriverError, match="base_url is not an address") as error:
        speech._post("http://me:hid/den@model.invalid", {})
    assert "hid" not in error.value.message and error.value.kind == "invalid_request"
