"""Text from outside cannot move the cursor or change colours."""

from __future__ import annotations

import json
import re
import threading
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

import pytest

from skein_drivers_local import ModelServer, transformers
from skein_drivers_local.ollama import OllamaRunner

# ESC, BEL, NUL, a new line, CSI, the override of the writing direction; then text to keep.
HOSTILE = "a\x1b]0;title\x07b\x00c\nd\x9b31me\u202ef Gr\u00fc\u00dfe \U0001f469\u200d\U0001f4bb"
KEPT = "Gr\u00fc\u00dfe \U0001f469\u200d\U0001f4bb"
UNSAFE = re.compile("[\x00-\x08\x0b-\x1f\x7f-\x9f\u202e]")


def safe(text: str) -> None:
    assert not UNSAFE.search(text), repr(text)
    assert KEPT in text, repr(text)


Config: Any = ModelServer.Config


class _Ollama(BaseHTTPRequestHandler):
    def log_message(self, *_: Any) -> None:
        pass

    def do_POST(self) -> None:
        self.rfile.read(int(self.headers["Content-Length"]))
        lines = [{"status": HOSTILE}, {"error": HOSTILE}]
        data = b"".join(json.dumps(line).encode() + b"\n" for line in lines)
        self.send_response(200)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


@pytest.fixture
def port() -> Iterator[int]:
    server = ThreadingHTTPServer(("127.0.0.1", 0), _Ollama)
    threading.Thread(target=server.serve_forever, args=(0.05,), daemon=True).start()
    yield server.server_address[1]
    server.shutdown()
    server.server_close()


def test_the_status_and_the_error_of_ollama(port: int, capsys: pytest.CaptureFixture[str]) -> None:
    runner = OllamaRunner(Config(runner="ollama", model="m", port=port))
    with pytest.raises(RuntimeError) as error:
        runner._pull()
    # The line breaks stay, as in a traceback.
    safe(capsys.readouterr().out)
    safe(str(error.value))


def test_the_error_of_hugging_face(monkeypatch: pytest.MonkeyPatch) -> None:
    def failing(*_: Any, **__: Any) -> str:
        raise OSError(HOSTILE)

    hub = type("Hub", (), {"snapshot_download": staticmethod(failing)})
    monkeypatch.setattr(transformers, "import_module", lambda name: hub)
    runner = transformers.TransformersRunner(
        Config(runner="transformers", model="mistralai/Timestral-TEST")
    )
    with pytest.raises(RuntimeError) as error:
        runner._folder()
    safe(str(error.value))
