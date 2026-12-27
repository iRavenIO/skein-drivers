"""`probe`: which way of asking for a structured answer works on a server (T12.8)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein.cli import main
from skein.sdk.driver import DriverError

from skein_drivers_model import Completion
from skein_drivers_model.openai import OpenAIModel

ANSWER = Completion("{}", {}, "served-model", 1, 1, "stop")


def mode_of(sent: dict[str, Any]) -> str:
    if "tool_choice" in sent:
        return "tool"
    return "native" if {"response_format", "output_config"} & set(sent) else "json"


def test_one_row_per_mode(server: Any, tmp_path: Path) -> None:
    asked: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        if "temperature" in body:
            asked.append("temperature")
            return server.error(400, "temperature is deprecated")  # type: ignore[no-any-return]
        mode = mode_of(body)
        asked.append(mode)
        if mode == "native":
            return server.error(400, "no such format")  # type: ignore[no-any-return]
        if mode == "tool":
            return httpx.Response(200, json=server.tool_calls(("probe", {"ok": True})))
        return httpx.Response(200, json=server.text('{"ok": "yes"}'))

    model = server.make(tmp_path, handler, structured_mode="tool")
    rows = {row.name: row for row in model.probe()}
    assert asked == ["native", "tool", "json", "temperature"] == list(rows)
    assert [row.works for row in rows.values()] == [False, True, False, False]
    assert (
        rows["native"].error_kind == "invalid_request" and "no such format" in rows["native"].detail
    )
    assert rows["tool"].error_kind == "" and rows["tool"].detail == server.text()["model"]
    assert rows["json"].error_kind == "invalid_request" and "does not fit" in rows["json"].detail
    assert all(row.seconds >= 0 for row in rows.values())
    assert model.config.structured_mode == "tool"  # the binding itself did not change


def test_a_wrong_key_shows_its_kind_and_not_itself(server: Any, tmp_path: Path) -> None:
    model = server.make(tmp_path, lambda _: server.error(401, f"bad key {server.key}"))
    rows = model.probe()
    assert [row.error_kind for row in rows] == ["auth"] * 4
    assert not any(server.key in row.detail for row in rows)


def test_skein_config_prints_the_probe(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    key = "sk-pr0be-2b7c"

    def refused(self: OpenAIModel, *args: object, **kwargs: object) -> Completion:
        if self.config.structured_mode != "json":
            raise DriverError(f"no such format for {key}", kind="invalid_request")
        return ANSWER

    monkeypatch.setattr(OpenAIModel, "structured", refused)
    monkeypatch.setattr(OpenAIModel, "complete", lambda *_, **__: ANSWER)
    monkeypatch.setenv("SKEIN_DRIVERS__MODEL__API_KEY", key)
    monkeypatch.setenv("SKEIN_DRIVERS__MODEL__MODEL", "some-model")
    (tmp_path / "skein.toml").write_text(
        '[skein]\n[drivers.model]\nuse = "skein_drivers_model.openai:OpenAIModel"\n'
    )
    monkeypatch.chdir(tmp_path)
    assert main(["config", "model", "--probe"]) == 0
    captured = capsys.readouterr()
    assert key not in captured.out + captured.err
    rows = [line.split() for line in captured.out.splitlines()]
    assert [(row[0], row[1], row[3]) for row in rows[1:]] == [
        ("native", "no", "invalid_request"),
        ("tool", "no", "invalid_request"),
        ("json", "yes", "-"),
        ("temperature", "yes", "-"),
    ]
