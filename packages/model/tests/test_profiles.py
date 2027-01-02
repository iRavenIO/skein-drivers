"""Profiles of compatible servers."""

from __future__ import annotations

import datetime
from pathlib import Path
from typing import Any

import pytest
from skein.testing import driver_for_test

from skein_drivers_model.anthropic import AnthropicModel
from skein_drivers_model.compatible import STRUCTURED_MODES, TOKEN_LIMITS, profiles
from skein_drivers_model.openai import OpenAIModel

NAMES = {
    "deepseek", "kimi", "glm", "qwen", "mistral", "openrouter", "together", "fireworks",
    "groq", "ollama", "vllm", "lmstudio", "odin",
}  # fmt: skip
DOCS = Path(__file__).parents[3] / "docs" / "model.md"
START, END = "<!-- profiles: made by test_profiles.py -->\n", "<!-- end of profiles -->\n"


def make(folder: Path, cls: type[Any] = OpenAIModel, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__MODEL__API_KEY": "sk-test-key-0123456789"}
    return driver_for_test(cls, folder, {"model": "m", **settings}, environ)


def address(model: Any) -> str:
    return str(model._client().base_url).rstrip("/")


def test_every_profile_is_complete() -> None:
    assert set(profiles()) == NAMES
    for name, profile in profiles().items():
        assert set(profile) - {"base_url", "token_limit", "gateway"} == {
            "api", "structured_mode", "notes", "checked", "source",
        }, name  # fmt: skip
        assert profile["api"] in ("openai", "anthropic"), name
        assert profile["structured_mode"] in STRUCTURED_MODES, name
        assert profile.get("token_limit", "max_tokens") in TOKEN_LIMITS, name
        assert isinstance(profile["checked"], datetime.date), name
        assert profile["source"].startswith("https://"), name
        if "base_url" not in profile:
            assert "address" in profile["notes"], name


def test_a_profile_gives_the_address_and_the_mode(tmp_path: Path) -> None:
    model = make(tmp_path, profile="deepseek")
    assert address(model) == "https://api.deepseek.com"
    assert model._mode() == "json" and model._limit_key() == "max_tokens"


def test_a_setting_beats_the_profile(tmp_path: Path) -> None:
    model = make(
        tmp_path,
        profile="deepseek",
        base_url="https://proxy.example.test/v1",
        structured_mode="tool",
    )
    assert address(model) == "https://proxy.example.test/v1" and model._mode() == "tool"


def test_without_a_profile_nothing_changes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("OPENAI_BASE_URL", raising=False)
    model = make(tmp_path)
    assert address(model) == "https://api.openai.com/v1"
    assert model._mode() == "native" and model._limit_key() == "max_completion_tokens"


@pytest.mark.parametrize(
    ("cls", "settings", "message"),
    [
        (OpenAIModel, {"profile": "nobody"}, "unknown profile 'nobody'; known: deepseek, "),
        (
            AnthropicModel,
            {"profile": "deepseek"},
            "profile deepseek speaks the API of openai: use skein_drivers_model.openai:OpenAIModel",
        ),
        (OpenAIModel, {"profile": "qwen"}, "profile qwen needs base_url: The address has"),
    ],
)
def test_a_profile_that_cannot_be_used(
    tmp_path: Path, cls: type[Any], settings: dict[str, Any], message: str
) -> None:
    with pytest.raises(ValueError) as error:
        make(tmp_path, cls, **settings)
    assert message in str(error.value)


def table() -> str:
    lines = [
        "| Profile | API | `base_url` | `structured_mode` | Notes | Read on |",
        "|---|---|---|---|---|---|",
    ]
    for name, p in profiles().items():
        url = f"`{p['base_url']}`" if "base_url" in p else "set it yourself"
        notes = p["notes"].replace("<", "&lt;").replace(">", "&gt;")
        lines.append(
            f"| `{name}` | {p['api']} | {url} | `{p['structured_mode']}` | {notes} "
            f"| [{p['checked']:%-d %B %Y}]({p['source']}) |"
        )
    return "\n".join(lines) + "\n"


def test_the_table_in_the_docs_is_the_file() -> None:
    text = DOCS.read_text(encoding="utf-8")
    assert text.split(START, 1)[1].split(END, 1)[0] == table()
