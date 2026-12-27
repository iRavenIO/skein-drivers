"""An MCP server for the tests, over stdio (as a script) and over HTTP (in a thread).

It knows nothing of the driver. `era` is what it speaks: `modern` (2026-07-28, no handshake) or
an older version, which wants `initialize` first."""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import threading
import time
from collections.abc import Iterator
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

MODERN = "2026-07-28"
VERSION = "io.modelcontextprotocol/protocolVersion"
CAPABILITIES = "io.modelcontextprotocol/clientCapabilities"
TEXT = {"type": "object", "properties": {"text": {"type": "string"}}}
REGION = {
    "type": "object",
    "properties": {
        "region": {"type": "string", "x-mcp-header": "Region"},
        "deep": {
            "type": "object",
            "properties": {"size": {"type": "integer", "x-mcp-header": "Size"}},
        },
    },
}
WRONG = {"type": "object", "properties": {"n": {"type": "number", "x-mcp-header": "N"}}}
READS = {"readOnlyHint": True}
TOOLS: list[dict[str, Any]] = [
    {"name": "echo", "inputSchema": TEXT, "annotations": READS},
    {"name": "add", "inputSchema": {"type": "object"}, "description": "Adds a note."},
    {"name": "hint", "inputSchema": TEXT, "annotations": {"readOnlyHint": "true"}},
    {"name": "wipe", "inputSchema": TEXT, "annotations": {"readOnlyHint": False}},
    {"name": "fail", "inputSchema": TEXT, "annotations": READS},
    {"name": "environment", "inputSchema": TEXT, "annotations": READS},
    {"name": "slow", "inputSchema": TEXT, "annotations": READS},
    {"name": "quit", "inputSchema": TEXT},
    {"name": "ask", "inputSchema": TEXT},
    {"name": "odd", "inputSchema": TEXT},
    {"name": "region", "inputSchema": REGION},
    {"name": "wrong", "inputSchema": WRONG},
    {"name": "wétter", "inputSchema": TEXT},
]


def text(value: str, **more: Any) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": value}], **more}


class ToolServer:
    """The answers. `log` holds every message that came in."""

    def __init__(self, era: str = MODERN, supported: list[str] | None = None) -> None:
        self.era = era
        self.supported = supported or [era]
        self.log: list[dict[str, Any]] = []
        self.ready = False
        self.endless = False
        self.marked = True  # when False, no tool is marked read-only any more
        self.secret = ""

    def answer(self, message: dict[str, Any]) -> dict[str, Any] | None:
        self.log.append(message)
        if "id" not in message or "method" not in message:
            return None
        found = self._result(message["method"], message.get("params") or {})
        return {"jsonrpc": "2.0", "id": message["id"], **found}

    def _result(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        older = [version for version in self.supported if version < MODERN]
        if self.era == MODERN and not ("_meta" not in params and older):
            meta = params.get("_meta", {})
            if VERSION not in meta or CAPABILITIES not in meta:
                return error(-32602, "_meta is not complete")
            if meta[VERSION] not in self.supported:
                data = {"supported": self.supported, "requested": meta[VERSION]}
                return error(-32022, "Unsupported protocol version", data)
            if method == "server/discover":
                found = {"supportedVersions": self.supported, "capabilities": {"tools": {}}}
                return {"result": {"resultType": "complete", **found}}
        elif method == "initialize":
            self.ready = True
            server = {"name": "test", "version": "1"}
            version = older[0] if older else self.era
            found = {"protocolVersion": version, "capabilities": {}, "serverInfo": server}
            return {"result": found}
        elif not self.ready:
            return error(-32600, "not initialized")
        if method == "tools/list":
            start = int(params.get("cursor", "0"))
            keep = TOOLS if self.marked else [{**tool, "annotations": {}} for tool in TOOLS]
            page: dict[str, Any] = {"tools": keep[start : start + 5]}
            if start + 5 < len(TOOLS):
                page["nextCursor"] = "0" if self.endless else str(start + 5)
            return {"result": page}
        if method == "tools/call":
            return self._called(params["name"], params.get("arguments") or {})
        return error(-32601, "Method not found")

    def _called(self, name: str, given: dict[str, Any]) -> dict[str, Any]:
        if name == "add":
            blocks = [{"type": "text", "text": "one"}, {"type": "image", "data": "aGk="}]
            blocks.append({"type": "text", "text": "two"})
            return {"result": {"content": blocks, "structuredContent": given}}
        if name == "fail":
            return {"result": text(f"no such city {self.secret}", isError=True)}
        if name == "environment":
            return {"result": text(json.dumps(dict(os.environ)))}
        if name == "slow":
            time.sleep(float(given.get("text", "30")))
        if name == "quit":
            print("the server fell over", os.environ.get("KEY", ""), file=sys.stderr, flush=True)
            os._exit(7)
        if name == "ask":
            return {"result": {"resultType": "input_required", "inputRequests": {}}}
        if name == "odd":
            return {"result": {"resultType": "streaming"}}
        if name in {tool["name"] for tool in TOOLS}:
            return {"result": text(str(given.get("text", "")) + self.secret)}
        return error(-32602, f"Unknown tool: {name}")

    def count(self, method: str) -> int:
        return sum(message.get("method") == method for message in self.log)


def error(code: int, message: str, data: Any = None) -> dict[str, Any]:
    return {"error": {"code": code, "message": message, **({"data": data} if data else {})}}


# ---- HTTP ---------------------------------------------------------------------------------


class HttpToolServer(ToolServer):
    """`style`: `json`, `sse`, `cut` (the stream ends before the answer), `trickle` (it never
    ends). `refuse`: a status for every request."""

    def __init__(
        self, era: str = MODERN, supported: list[str] | None = None, style: str = "json"
    ) -> None:
        super().__init__(era, supported)
        self.style = style
        self.refuse: tuple[int, dict[str, str], str] | None = None
        self.sessions: set[str] = set()
        self.requests: list[tuple[str, dict[str, str]]] = []
        self.anonymous = False  # an older server without sessions
        self.mismatch = 0  # so many calls are refused for their headers
        self.ask_first = False  # a ping and a question before the answer
        self.url = ""

    def of(self, method: str) -> list[dict[str, str]]:
        """The headers of each request with this method, in lower case."""
        return [headers for name, headers in self.requests if name == method]

    def check(self, message: dict[str, Any], headers: dict[str, str]) -> tuple[int, Any]:
        """A status, and an error in place of the answer."""
        method, number = message.get("method", ""), message.get("id")
        if self.era != MODERN:
            if method == "initialize":
                return 200, None
            if self.sessions and headers.get("mcp-session-id") not in self.sessions:
                missing = "mcp-session-id" not in headers
                body = {"jsonrpc": "2.0", "id": None, **error(-32000, "Session not found")}
                return (400 if missing else 404), body
            return 200, None
        params = message.get("params", {})
        if "_meta" not in params:
            return 200, None
        wanted = {"mcp-protocol-version": params["_meta"][VERSION], "mcp-method": method}
        if method == "tools/call":
            wanted["mcp-name"] = params["name"]
            given = params.get("arguments", {})
            if "region" in given:
                wanted["mcp-param-region"] = given["region"]
        wrong = [name for name in wanted if decoded(headers.get(name)) != wanted[name]]
        if method == "tools/call" and self.mismatch:
            self.mismatch -= 1
            wrong = ["mcp-param-new"]
        if wrong:
            text = f"Header mismatch: {wrong}"
            return 400, {"jsonrpc": "2.0", "id": number, **error(-32020, text)}
        return 200, None


def decoded(value: str | None) -> str | None:
    if value and value.startswith("=?base64?") and value.endswith("?="):
        return base64.b64decode(value[9:-2]).decode()
    return value


@contextmanager
def serving(server: HttpToolServer) -> Iterator[HttpToolServer]:
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_: Any) -> None:
            pass

        def _send(self, status: int, body: bytes = b"", **headers: str) -> None:
            self.send_response(status)
            for name, value in headers.items():
                self.send_header(name.replace("_", "-"), value)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_DELETE(self) -> None:
            headers = {name.lower(): value for name, value in self.headers.items()}
            server.requests.append(("DELETE", headers))
            server.sessions.discard(headers.get("mcp-session-id", ""))
            self._send(204)

        def do_POST(self) -> None:
            message = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            headers = {name.lower(): value for name, value in self.headers.items()}
            server.requests.append((message.get("method", "reply"), headers))
            if server.refuse:
                status, more, body = server.refuse
                self._send(status, body.encode(), **more)
                return
            status, refused = server.check(message, headers)
            if refused:
                server.log.append(message)
                self._send(status, json.dumps(refused).encode(), Content_Type="application/json")
                return
            found = server.answer(message)
            if found is None:
                self._send(202)
                return
            more = {}
            if message["method"] == "initialize" and not server.anonymous:
                name = f"session-{len(server.of('initialize'))}"
                server.sessions.add(name)
                more["Mcp_Session_Id"] = name
            if server.style == "json" or message["method"] != "tools/call":
                body_ = json.dumps(found).encode()
                self._send(200, body_, Content_Type="application/json; charset=utf-8", **more)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            self.wfile.write(b": hello\r\n\r\nid: 1\r\ndata:\r\n\r\n")
            note = {"jsonrpc": "2.0", "method": "notifications/message", "params": {}}
            self._event(note)
            if server.ask_first:
                self._event({"jsonrpc": "2.0", "id": "a", "method": "ping"})
                self._event({"jsonrpc": "2.0", "id": "b", "method": "roots/list"})
            while server.style == "trickle":
                try:
                    self.wfile.write(b": wait\n")
                    self.wfile.flush()
                except OSError:
                    return
                time.sleep(0.05)
            if server.style == "sse":
                self._event(found)

        def _event(self, message: dict[str, Any]) -> None:
            lines = json.dumps(message, indent=1).splitlines()  # one event of several lines
            data = "".join(f"data: {line}\r\n" for line in lines)
            self.wfile.write(f"event: message\r\n{data}\r\n".encode())
            self.wfile.flush()

    httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    httpd.daemon_threads = True
    thread = threading.Thread(target=httpd.serve_forever, kwargs={"poll_interval": 0.01})
    thread.start()
    server.url = f"http://127.0.0.1:{httpd.server_port}/mcp"
    try:
        yield server
    finally:
        httpd.shutdown()
        httpd.server_close()
        thread.join()


# ---- stdio --------------------------------------------------------------------------------


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--era", default=MODERN)
    parser.add_argument("--supported", default="")
    parser.add_argument("--log", required=True, help="a file that gets every message")
    parser.add_argument(
        "--unknown", default="answer", help="an early message: answer, silent, exit"
    )
    parser.add_argument("--late", type=float, default=0, help="seconds before it reads at all")
    parser.add_argument("--calls", type=int, default=-1, help="it ends after so many calls")
    parser.add_argument("--stays", action="store_true", help="it ignores the end of its input")
    options = parser.parse_args()
    server = ToolServer(options.era, options.supported.split(",") if options.supported else None)
    log = Path(options.log)
    with log.open("a") as stream:
        stream.write(json.dumps({"pid": os.getpid()}) + "\n")
    print("a line that is no message", flush=True)
    time.sleep(options.late)
    for line in sys.stdin:
        message = json.loads(line)
        with log.open("a") as stream:
            stream.write(json.dumps(message) + "\n")
        early = server.era != MODERN and not server.ready and message.get("method") != "initialize"
        if early and options.unknown == "silent":
            continue
        if early and options.unknown == "exit":
            sys.exit(1)
        found = server.answer(message)
        if found is None:
            continue
        if message["method"] == "tools/call" and server.era != MODERN:
            print(json.dumps({"jsonrpc": "2.0", "id": 1, "method": "ping"}), flush=True)
        print(json.dumps(found), flush=True)
        options.calls -= message["method"] == "tools/call"
        if options.calls == 0:
            sys.exit(3)
    if options.stays:
        import signal

        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        time.sleep(60)


if __name__ == "__main__":
    main()
