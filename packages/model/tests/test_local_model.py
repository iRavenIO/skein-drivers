"""`LocalModel`: a server that speaks OpenAI's API and asks for no key (docs/model.md · A server
without a key)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import httpx2 as httpx
import openai
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model.openai import LocalModel, OpenAIModel

ANSWER = json.loads((Path(__file__).parent / "responses" / "openai_chat.json").read_text())
SETTINGS = {"model": "gemma4", "base_url": "http://127.0.0.1:18080/v1"}


def made(folder: Path, handler: Any = None, **settings: Any) -> LocalModel:
    model = driver_for_test(LocalModel, root=folder, settings={**SETTINGS, **settings})
    if handler is not None:
        real, http = model._client, httpx.Client(transport=httpx.MockTransport(handler))
        model._client = lambda: real().with_options(http_client=http)  # type: ignore[method-assign]
    return model


def test_it_needs_no_key(tmp_path: Path) -> None:
    client = made(tmp_path)._client()
    assert isinstance(client, openai.OpenAI)
    assert str(client.base_url) == "http://127.0.0.1:18080/v1/"


def test_it_does_not_take_the_key_of_openai(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "sk-of-somebody")
    assert made(tmp_path)._client().api_key == "none"


def test_an_answer(tmp_path: Path) -> None:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(200, json=ANSWER)

    answer = made(tmp_path, handler).complete("Say hello.")
    assert answer.text == ANSWER["choices"][0]["message"]["content"]
    assert requests[0].headers["authorization"] == "Bearer none"


def test_an_error_keeps_its_words(tmp_path: Path) -> None:
    """The stand-in for a key is no secret, so nothing is cut out of a message."""

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(404, json={"error": {"message": "none of the models fits"}})

    with pytest.raises(DriverError, match="none of the models fits"):
        made(tmp_path, handler).complete("Say hello.")


def test_a_key_that_is_set_is_sent_and_masked(tmp_path: Path) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.headers["authorization"] == "Bearer sk-own-server"
        return httpx.Response(401, json={"error": {"message": "wrong key sk-own-server"}})

    model = made(tmp_path, handler)
    settings: Any = LocalModel.Config
    model.config = settings(**SETTINGS, api_key="sk-own-server")
    with pytest.raises(DriverError) as error:
        model.complete("Say hello.")
    assert error.value.kind == "auth" and "sk-own-server" not in error.value.message


@pytest.mark.parametrize("settings", [{"base_url": ""}, {"base_url": "", "profile": "qwen"}])
def test_it_never_goes_to_openai(settings: dict[str, str]) -> None:
    config: Any = LocalModel.Config
    with pytest.raises(ValueError, match="base_url"):
        config(**{**SETTINGS, **settings})


def test_a_profile_can_give_the_address(tmp_path: Path) -> None:
    model = made(tmp_path, base_url="", profile="ollama")
    assert str(model._client().base_url) == "http://localhost:11434/v1/"


def test_the_key_of_openai_is_still_required() -> None:
    config: Any = OpenAIModel.Config
    with pytest.raises(TypeError, match="api_key"):
        config(model="gpt-test")


@pytest.mark.parametrize(("status", "kind"), [(401, "auth"), (0, "timeout")])
def test_without_a_key_the_real_reason_comes_through(
    tmp_path: Path, status: int, kind: str
) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if not status:
            raise httpx.ConnectError("nothing listens there")
        return httpx.Response(status, json={"error": {"message": "a key is asked for"}})

    with pytest.raises(DriverError) as error:
        made(tmp_path, handler).complete("Say hello.")
    assert error.value.kind == kind
