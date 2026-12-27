"""A stand-in for the command `ollama`, written from the documents of Ollama's API: `ollama serve`
listens on `OLLAMA_HOST` and keeps the names of its models in the folder `OLLAMA_MODELS`. It
imports nothing of the package under test. The names of some models are switches for a test."""

from __future__ import annotations

import hashlib
import json
import os
import signal
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

UNKNOWN = "nothing-like-this"  # the pull fails
BROKEN = "broken"  # it is pulled and cannot be loaded


def digest(name: str) -> str:
    return hashlib.sha256(name.encode()).hexdigest()


class Ollama(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address: tuple[str, int], folder: Path) -> None:
        super().__init__(address, _Handler)
        self.folder = folder
        self.folder.mkdir(parents=True, exist_ok=True)

    @property
    def names(self) -> list[str]:
        return [path.read_text() for path in sorted(self.folder.glob("*.model"))]

    def add(self, name: str) -> None:
        (self.folder / f"{digest(name)}.model").write_text(name)

    def told(self, what: str) -> None:
        with (self.folder / "calls.txt").open("a") as calls:
            calls.write(f"{what}\n")

    @property
    def calls(self) -> list[str]:
        path = self.folder / "calls.txt"
        return path.read_text().splitlines() if path.exists() else []


class _Handler(BaseHTTPRequestHandler):
    server: Ollama

    def do_GET(self) -> None:
        if self.path == "/api/version":
            self._answer(200, {"version": "0.99.0"})
        elif self.path == "/api/tags":
            models = [{"name": n, "model": n, "digest": digest(n)} for n in self.server.names]
            self._answer(200, {"models": models})
        else:
            self._answer(404, {"error": f"no such path {self.path}"})

    def do_POST(self) -> None:
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        name = body["model"]
        if ":" not in name:
            name = f"{name}:latest"
        short = name.partition(":")[0]
        self.server.told(f"{self.path} {name}")
        if self.path == "/api/pull":
            lines: list[dict[str, Any]] = [{"status": "pulling manifest"}]
            if short == UNKNOWN:
                lines.append({"error": "pull model manifest: file does not exist"})
            else:
                part = {"status": "pulling aeda25e63ebd", "total": 100}
                lines += [{**part, "completed": done} for done in (10, 60, 100)]
                lines.append({"status": "success"})
                self.server.add(name)
            data = b"".join(json.dumps(line).encode() + b"\n" for line in lines)
            self._send(200, data, "application/x-ndjson")
        elif name not in self.server.names:
            self._answer(404, {"error": f"model '{name}' not found"})
        elif self.path == "/api/generate" and short == BROKEN:
            self._answer(500, {"error": "model requires more system memory than is available"})
        elif self.path == "/api/generate":
            self._answer(200, {"model": name, "response": "", "done": True, "done_reason": "load"})
        elif self.path == "/v1/chat/completions":
            self._answer(200, self._completion(body))
        else:
            self._answer(404, {"error": f"no such path {self.path}"})

    def _completion(self, body: dict[str, Any]) -> dict[str, Any]:
        content = body["messages"][-1]["content"]
        parts = content if isinstance(content, list) else [{"type": "text", "text": content}]
        images = sum(part["type"] == "image_url" for part in parts)
        text = f"{images} images, {body['max_tokens']} tokens: {parts[-1]['text']}"
        choice = {
            "index": 0,
            "message": {"role": "assistant", "content": text},
            "finish_reason": "stop",
        }
        return {
            "id": "chatcmpl-1",
            "object": "chat.completion",
            "created": 1,
            "model": body["model"],
            "choices": [choice],
            "usage": {"prompt_tokens": 5, "completion_tokens": 3, "total_tokens": 8},
        }

    def _answer(self, status: int, body: dict[str, Any]) -> None:
        self._send(status, json.dumps(body).encode(), "application/json")

    def _send(self, status: int, data: bytes, kind: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format: str, *args: Any) -> None:
        """No line per request."""


def main() -> int:
    if sys.argv[1:] != ["serve"]:
        print(f"unknown command {sys.argv[1:]}", file=sys.stderr)
        return 2
    if os.environ.get("OLLAMA_KEEP_ALIVE") != "-1":
        print("the model would be unloaded after 5 minutes", file=sys.stderr)
        return 2
    host, _, port = os.environ["OLLAMA_HOST"].partition(":")
    server = Ollama((host, int(port)), Path(os.environ["OLLAMA_MODELS"]))
    (server.folder / "pid").write_text(str(os.getpid()))
    signal.signal(signal.SIGTERM, lambda number, frame: sys.exit(0))
    print(f"Listening on {host}:{port}", flush=True)
    server.serve_forever(poll_interval=0.05)
    return 0


if __name__ == "__main__":
    sys.exit(main())
