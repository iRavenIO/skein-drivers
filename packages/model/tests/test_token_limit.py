"""The setting `token_limit` against a server on this machine that refuses the other field
(docs/model.md · token_limit)."""

from __future__ import annotations

import json
import threading
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model.compatible import TOKEN_LIMITS, profiles
from skein_drivers_model.openai import LocalModel, OpenAIModel

DOCS = Path(__file__).parents[3] / "docs" / "model.md"
SCHEMA = {"type": "object", "properties": {"ok": {"type": "boolean"}}, "required": ["ok"]}
OLD, NEW = TOKEN_LIMITS


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _Handler)
        self.takes = OLD
        self.seen: list[dict[str, Any]] = []

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.server_address[1]}/v1"


class _Handler(BaseHTTPRequestHandler):
    server: Server

    def do_POST(self) -> None:
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.seen.append(body)
        other = NEW if self.server.takes == OLD else OLD
        if body.get(other) is not None:
            error = {"message": f"Unsupported parameter: '{other}'", "param": other}
            self.answer(400, {"error": error})
            return
        message = {"role": "assistant", "content": '{"ok": true}'}
        self.answer(
            200,
            {
                "id": "chatcmpl-1",
                "object": "chat.completion",
                "created": 1,
                "model": "m",
                "choices": [{"index": 0, "message": message, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 4, "completion_tokens": 2, "total_tokens": 6},
            },
        )

    def answer(self, status: int, answer: dict[str, Any]) -> None:
        data = json.dumps(answer).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format: str, *args: Any) -> None:
        """No line per request."""


@pytest.fixture
def server() -> Iterator[Server]:
    server = Server()
    thread = threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True)
    thread.start()
    yield server
    server.shutdown()
    server.server_close()


def make(folder: Path, server: Server, cls: type[Any] = OpenAIModel, **settings: Any) -> Any:
    return driver_for_test(
        cls,
        folder,
        {"base_url": server.url, "model": "m", "max_tokens": 700, **settings},
        {"SKEIN_DRIVERS__MODEL__API_KEY": "sk-test-key-0123456789"},
    )


def limits(body: dict[str, Any]) -> dict[str, Any]:
    return {name: body[name] for name in TOKEN_LIMITS if name in body}


@pytest.mark.parametrize("cls", [OpenAIModel, LocalModel])
@pytest.mark.parametrize("name", TOKEN_LIMITS)
def test_the_setting_names_the_field(
    tmp_path: Path, server: Server, cls: type[Any], name: str
) -> None:
    server.takes = name
    model = make(tmp_path, server, cls, token_limit=name)
    model.complete("Say ok.")
    model.complete("Say ok.", max_tokens=9)
    model.structured("Set ok to true.", SCHEMA, max_tokens=11)
    assert [limits(body) for body in server.seen] == [{name: 700}, {name: 9}, {name: 11}]


def test_without_the_setting_a_server_that_takes_the_new_name_refuses(
    tmp_path: Path, server: Server
) -> None:
    server.takes = NEW
    with pytest.raises(DriverError, match="Unsupported parameter: 'max_tokens'"):
        make(tmp_path, server).complete("Say ok.")
    assert [limits(body) for body in server.seen] == [{OLD: 700}]


@pytest.mark.parametrize("profile", ["groq", "kimi"])
def test_a_profile_gives_the_field_and_a_setting_beats_it(
    tmp_path: Path, server: Server, profile: str
) -> None:
    server.takes = NEW
    make(tmp_path, server, profile=profile).complete("Say ok.", max_tokens=9)
    server.takes = OLD
    make(tmp_path, server, profile=profile, token_limit=OLD).complete("Say ok.", max_tokens=9)
    assert [limits(body) for body in server.seen] == [{NEW: 9}, {OLD: 9}]


def test_openrouter_keeps_the_old_name_unless_set(tmp_path: Path, server: Server) -> None:
    make(tmp_path, server, profile="openrouter").complete("Say ok.", max_tokens=9)
    server.takes = NEW
    make(tmp_path, server, profile="openrouter", token_limit=NEW).complete("Say ok.", max_tokens=9)
    assert [limits(body) for body in server.seen] == [{OLD: 9}, {NEW: 9}]


@pytest.mark.parametrize(("name", "other"), [(OLD, NEW), (NEW, OLD)])
def test_a_limit_in_extra_params_wins(
    tmp_path: Path, server: Server, name: str, other: str
) -> None:
    server.takes = other
    model = make(tmp_path, server, token_limit=name, extra_params={other: 55})
    model.complete("Say ok.", max_tokens=9)
    assert [limits(body) for body in server.seen] == [{other: 55}]


@pytest.mark.parametrize("settings", [{}, {"token_limit": NEW}, {"profile": "kimi"}])
def test_the_way_out_of_before_still_works(
    tmp_path: Path, server: Server, settings: dict[str, Any]
) -> None:
    server.takes = NEW
    model = make(tmp_path, server, extra_params={OLD: None, NEW: 4000}, **settings)
    model.complete("Say ok.", max_tokens=9)
    assert server.seen[0][NEW] == 4000 and server.seen[0].get(OLD) is None


@pytest.mark.parametrize("cls", [OpenAIModel, LocalModel])
def test_another_value_is_refused(tmp_path: Path, server: Server, cls: type[Any]) -> None:
    with pytest.raises(ValueError) as error:
        make(tmp_path, server, cls, token_limit="max_output_tokens")
    assert "token_limit is max_tokens or max_completion_tokens, not 'max_output_tokens'" in str(
        error.value
    )
    assert not server.seen


def test_the_table_in_the_docs_has_every_profile_and_what_it_sends(tmp_path: Path) -> None:
    section = DOCS.read_text(encoding="utf-8").split("### `token_limit`", 1)[1]
    rows = [line.split("|") for line in section.split("\n###", 1)[0].splitlines()]
    documented = {r[1].strip(" `"): r[2].strip(" `") for r in rows if len(r) > 2}
    documented = {name: field for name, field in documented.items() if name in profiles()}
    sent = {}
    for name, profile in profiles().items():
        model = driver_for_test(
            OpenAIModel,
            tmp_path,
            {"model": "m", "profile": name, "base_url": profile.get("base_url", "https://x.test")},
            {"SKEIN_DRIVERS__MODEL__API_KEY": "sk-test-key-0123456789"},
        )
        sent[name] = model._limit_key()
    assert documented == sent
