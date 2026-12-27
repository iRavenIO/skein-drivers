"""T10.2: `Model.embed` (docs/model.md · Embeddings)."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import openai
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test, fake

from skein_drivers_model import Embeddings, Model
from skein_drivers_model.anthropic import AnthropicModel
from skein_drivers_model.minimax import MiniMaxModel
from skein_drivers_model.openai import OpenAIModel

KEY = "sk-test-key-0123456789"
Handler = Callable[[httpx.Request], httpx.Response]


def make(tmp_path: Path, handler: Handler, cls: type = OpenAIModel, **settings: Any) -> Any:
    driver: Any = driver_for_test(
        cls,
        root=tmp_path,
        settings={"model": "gpt-test", **settings},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY},
    )
    http = httpx.Client(transport=httpx.MockTransport(handler))
    client = openai.OpenAI(api_key=KEY, max_retries=0, http_client=http)
    driver._client = lambda: client
    return driver


def vectors_answer(vectors: list[list[float]], tokens: int = 8) -> dict[str, Any]:
    data = [{"object": "embedding", "index": n, "embedding": v} for n, v in enumerate(vectors)]
    return {
        "object": "list",
        "data": list(reversed(data)),  # the API gives an index; the order is not promised
        "model": "text-embedding-3-small",
        "usage": {"prompt_tokens": tokens, "total_tokens": tokens},
    }


def never(request: httpx.Request) -> httpx.Response:
    raise AssertionError("no request expected")


def test_the_features_of_the_docs() -> None:
    assert "embeddings" in Model.features and "embeddings" in OpenAIModel.features
    assert "embeddings" not in AnthropicModel.features | MiniMaxModel.features


def test_embed_sends_the_texts_and_gives_the_vectors_in_order(tmp_path: Path) -> None:
    sent: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(json.loads(request.content))
        assert request.url.path == "/v1/embeddings"
        return httpx.Response(200, json=vectors_answer([[0.1, 0.2], [0.3, 0.4]]))

    model = make(tmp_path, handler, embedding_model="text-embedding-3-small")
    answer = model.embed(["first", "second"])
    assert answer == Embeddings([[0.1, 0.2], [0.3, 0.4]], "text-embedding-3-small", 8)
    assert sent[0]["model"] == "text-embedding-3-small"
    assert sent[0]["input"] == ["first", "second"]


def test_embed_needs_the_embedding_model_setting(tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="set embedding_model") as error:
        make(tmp_path, never).embed(["x"])
    assert error.value.retryable is False


@pytest.mark.parametrize(
    ("texts", "message"),
    [([], "at least one text"), (["a", ""], "text 2 is empty"), (["a"] * 2049, "2049 texts")],
)
def test_the_limits_before_any_request(tmp_path: Path, texts: list[str], message: str) -> None:
    model = make(tmp_path, never, embedding_model="m")
    with pytest.raises(DriverError, match=message) as error:
        model.embed(texts)
    assert error.value.retryable is False


def test_2048_texts_are_allowed(tmp_path: Path) -> None:
    answer = vectors_answer([[0.0]] * 2048)
    model = make(tmp_path, lambda r: httpx.Response(200, json=answer), embedding_model="m")
    assert len(model.embed(["a"] * 2048).vectors) == 2048


@pytest.mark.parametrize(
    ("cls", "name"), [(AnthropicModel, "anthropic"), (MiniMaxModel, "minimax")]
)
def test_providers_without_embeddings_fail_before_any_request(
    tmp_path: Path, cls: type, name: str
) -> None:
    driver: Any = driver_for_test(
        cls, root=tmp_path, settings={"model": "m"}, environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY}
    )
    driver._client = lambda: pytest.fail("no request may be sent")
    with pytest.raises(DriverError, match=f"{name} does not offer embeddings") as error:
        driver.embed(["x"])
    assert error.value.retryable is False


def test_a_status_error(tmp_path: Path) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(429, json={"error": {"message": "slow down", "type": "x"}})

    with pytest.raises(DriverError, match="status 429") as error:
        make(tmp_path, handler, embedding_model="m").embed(["x"])
    assert error.value.retryable is True


def test_the_log_record_and_the_usage(tmp_path: Path) -> None:
    answer = vectors_answer([[0.1], [0.2], [0.3]], tokens=12)
    model = make(tmp_path, lambda r: httpx.Response(200, json=answer), embedding_model="m")
    calls: list[Any] = []
    model.recorder = lambda call, error: calls.append(call)
    model.embed(["a", "b", "c"])
    [record] = model.log.records
    fields = record["fields"]
    assert (fields["capability"], fields["texts"], fields["input_tokens"]) == ("embed", 3, 12)
    assert [(call.input_tokens, call.output_tokens) for call in calls] == [(12, None)]


def test_a_fake_answers_from_the_script() -> None:
    script = Path(__file__).parent.parent / "fixtures" / "model.yaml"
    model: Any = fake(Model, from_yaml=script)
    answer = model.embed(["a", "b"])
    assert isinstance(answer, Embeddings) and answer.model == "fake"
