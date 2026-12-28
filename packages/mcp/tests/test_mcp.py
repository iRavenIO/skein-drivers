"""The `mcp` driver against a real server of this machine (`tool_server.py`)."""

from __future__ import annotations

import base64
import gc
import json
import logging
import os
import subprocess
import sys
import time
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein import Driver, Skein
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test, fake
from tool_server import MODERN, TOOLS, VERSION, HttpToolServer, serving

from skein_drivers_mcp import Mcp, McpClient
from skein_drivers_mcp.http import HttpTransport

SERVER = Path(__file__).parent / "tool_server.py"
FIXTURE = Path(__file__).parents[1] / "fixtures" / "mcp.yaml"
OLD = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"]
SECRET = "s3cret/value+1"

# contract_suite returns a test class; pytest collects it by its name.
TestFakeMcp = contract_suite(Mcp, lambda: fake(Mcp, from_yaml=FIXTURE))


class Stdio:
    """A binding with a server that is a process, and what that server saw."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.path = root / "messages.jsonl"

    def make(self, *options: str, **settings: Any) -> McpClient:
        args = [str(SERVER), "--log", str(self.path), *options]
        given = {"command": sys.executable, "args": args, "timeout": 20, **settings}
        return driver_for_test(McpClient, root=self.root, settings=given)

    @property
    def lines(self) -> list[dict[str, Any]]:
        return [json.loads(line) for line in self.path.read_text().splitlines()]

    @property
    def pids(self) -> list[int]:
        return [line["pid"] for line in self.lines if "pid" in line]

    @property
    def methods(self) -> list[str]:
        return [line.get("method", "reply") for line in self.lines if "pid" not in line]


@pytest.fixture
def stdio(tmp_path: Path) -> Stdio:
    return Stdio(tmp_path)


def http(server: HttpToolServer, root: Path, **settings: Any) -> McpClient:
    given = {"url": server.url, "timeout": 5, **settings}
    return driver_for_test(McpClient, root=root, settings=given)


@pytest.fixture(params=["stdio", "stdio old", "http", "http old", "sse", "sse old"])
def client(request: pytest.FixtureRequest, tmp_path: Path) -> Iterator[McpClient]:
    """The driver with every kind of server."""
    kind, _, old = request.param.partition(" ")
    era = OLD[0] if old else MODERN
    if kind == "stdio":
        yield Stdio(tmp_path).make("--era", era)
        return
    with serving(HttpToolServer(era, style="sse" if kind == "sse" else "json")) as server:
        yield http(server, tmp_path)


def failure(call: Callable[..., Any], *args: Any) -> DriverError:
    with pytest.raises(DriverError) as error:
        call(*args)
    return error.value


def gone(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return True
    return False


def test_the_flag_of_every_capability() -> None:
    # A wrong flag makes the core repeat a tool that must not be repeated.
    found: type[Driver] = Mcp
    assert {
        c.name: "read_only" if c.read_only else "idempotent" if c.idempotent else ""
        for c in found.contract().capabilities
    } == {"tools": "read_only", "call_read": "read_only", "call": ""}


# ---- the same on every kind of server -----------------------------------------------------


def test_the_tools_of_every_page(client: McpClient) -> None:
    names = [tool["name"] for tool in client.tools()]
    everything = [tool["name"] for tool in TOOLS]
    # `wrong` asks for a header that the protocol does not allow; the older ones know no such rule
    assert names in (everything, [name for name in everything if name != "wrong"])
    assert client.tools()[0] == TOOLS[0]


def test_the_result_of_a_tool_is_data(client: McpClient) -> None:
    assert client.call("add", {"n": [1, {"é": None}]}) == {
        "text": "one\ntwo",
        "data": {"n": [1, {"é": None}]},
        "content": [
            {"type": "text", "text": "one"},
            {"type": "image", "data": "aGk="},
            {"type": "text", "text": "two"},
        ],
    }
    found = client.call_read("echo", {"text": "line\nline \u2028 é"})
    assert (found["text"], found["data"]) == ("line\nline \u2028 é", None)
    assert client.call("echo")["text"] == ""


def test_a_tool_error_is_a_driver_error(client: McpClient) -> None:
    error = failure(client.call, "fail", {"text": SECRET})
    assert error.kind == "invalid_request"
    assert "fail" in error.message and "no such city" in error.message
    assert error.data["content"][0]["text"].startswith("no such city")
    assert "sent" not in error.data
    assert SECRET not in error.message + str(error.data)


@pytest.mark.parametrize("tool", ["add", "wipe", "hint", "nobody"])
def test_a_tool_that_is_not_marked_read_only(client: McpClient, tool: str) -> None:
    error = failure(client.call_read, tool)
    assert (error.kind, error.data) == ("invalid_request", {"sent": False})
    assert tool in error.message


def test_a_tool_that_nobody_knows(client: McpClient) -> None:
    error = failure(client.call, "nobody")
    assert (error.kind, error.data["code"]) == ("invalid_request", -32602)
    assert "Unknown tool" in error.message


def test_answers_that_are_no_result(client: McpClient) -> None:
    assert "input" in failure(client.call, "ask").message
    assert failure(client.call, "ask").kind == "invalid_request"
    assert "streaming" in failure(client.call, "odd").message


def test_the_record_holds_the_tool_and_no_argument(client: McpClient) -> None:
    records: list[Any] = []
    client.recorder = lambda call, error: records.append(call.extra)
    client.call("echo", {"text": SECRET})
    assert records[0]["tool"] == "echo"
    assert SECRET not in str(records)


# ---- before a call ------------------------------------------------------------------------


@pytest.mark.parametrize(
    "given",
    [("",), (1,), ("echo", ["a"]), ("echo", "text"), ("echo", {1: "a"}), ("echo", {"a": {1, 2}})]
    + [("echo", {"a": float("nan")})],
)
def test_a_call_that_no_server_would_take(given: tuple[Any, ...]) -> None:
    driver: Any = fake(Mcp, from_yaml=FIXTURE)
    for call in (driver.call, driver.call_read):
        with pytest.raises(DriverError) as error:
            call(*given)
        assert error.value.kind == "invalid_request"


# ---- the process --------------------------------------------------------------------------


def test_one_process_lives_as_long_as_the_driver(stdio: Stdio) -> None:
    driver = stdio.make()
    assert not stdio.path.exists()  # nothing starts before the first call
    driver.call("echo")
    driver.call_read("echo")
    driver.tools()
    assert len(stdio.pids) == 1 and not gone(stdio.pids[0])
    del driver
    gc.collect()
    assert gone(stdio.pids[0])


def test_the_process_ends_with_the_worker(stdio: Stdio) -> None:
    code = (
        "from skein.testing import driver_for_test; from skein_drivers_mcp import McpClient;"
        f"kept = driver_for_test(McpClient, root='.', settings={{'command': {sys.executable!r},"
        f"'args': [{str(SERVER)!r}, '--log', {str(stdio.path)!r}]}}); print(kept.call('echo'))"
    )
    subprocess.run([sys.executable, "-c", code], check=True, timeout=30, cwd=stdio.root)
    assert gone(stdio.pids[0])


def test_a_server_that_does_not_want_to_end(stdio: Stdio, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("skein_drivers_mcp.stdio.GRACE_S", 0.3)
    driver = stdio.make("--stays")
    driver.call("echo")
    started = time.monotonic()
    del driver
    gc.collect()
    assert time.monotonic() - started < 30
    assert gone(stdio.pids[0])


def test_the_new_protocol_on_the_wire(stdio: Stdio) -> None:
    stdio.make().call("echo", {"text": "a"})
    assert stdio.methods == ["server/discover", "tools/call"]
    sent = stdio.lines[-1]
    assert sent["jsonrpc"] == "2.0" and sent["params"]["arguments"] == {"text": "a"}
    meta = sent["params"]["_meta"]
    assert meta[VERSION] == MODERN
    assert meta["io.modelcontextprotocol/clientCapabilities"] == {}
    assert meta["io.modelcontextprotocol/clientInfo"]["name"] == "skein-drivers-mcp"


@pytest.mark.parametrize("era", OLD)
@pytest.mark.parametrize("unknown", ["answer", "exit"])
def test_an_older_server(stdio: Stdio, era: str, unknown: str) -> None:
    driver = stdio.make("--era", era, "--unknown", unknown)
    assert driver.call("echo", {"text": "a"})["text"] == "a"
    driver.call("echo")
    del driver  # the server reads everything before it ends
    gc.collect()
    assert stdio.methods == [
        "server/discover",
        "initialize",
        "notifications/initialized",
        "tools/call",
        "reply",  # to the ping of the server
        "tools/call",
        "reply",
    ]
    assert stdio.lines[-1] == {"jsonrpc": "2.0", "id": 1, "result": {}}
    assert all("_meta" not in line.get("params", {}) for line in stdio.lines[3:])
    assert len(stdio.pids) == (2 if unknown == "exit" else 1)


def test_an_older_server_that_says_nothing_before_the_handshake(
    stdio: Stdio, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("skein_drivers_mcp.client.PROBE_S", 0.5)
    driver = stdio.make("--era", OLD[0], "--unknown", "silent")
    assert driver.call("echo", {"text": "a"})["text"] == "a"


@pytest.mark.parametrize("era", [MODERN, OLD[0]])
def test_a_server_that_needs_long_to_start(
    stdio: Stdio, monkeypatch: pytest.MonkeyPatch, era: str
) -> None:
    monkeypatch.setattr("skein_drivers_mcp.client.PROBE_S", 0.1)
    driver = stdio.make("--era", era, "--late", "1")
    assert driver.call("echo", {"text": "a"})["text"] == "a"
    assert ("_meta" in stdio.lines[-1].get("params", {})) == (era == MODERN)


def test_a_server_with_no_common_version(stdio: Stdio) -> None:
    error = failure(stdio.make("--era", MODERN, "--supported", "2031-01-01").call, "echo")
    assert "2031-01-01" in error.message and error.data["sent"] is False
    error = failure(stdio.make("--era", "2031-01-01").call, "echo")
    assert "2031-01-01" in error.message


def test_a_server_that_ends_in_a_call(stdio: Stdio, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("KEY", SECRET)
    driver = stdio.make(env=["KEY:secret"])
    error = failure(driver.call, "quit")
    assert error.kind == "unavailable"
    assert "7" in error.message and "the server fell over ***" in error.message
    assert "sent" not in error.data  # nobody knows what it did before
    assert stdio.methods.count("tools/call") == 1
    assert driver.call("echo", {"text": "again"})["text"] == "again"
    assert len(stdio.pids) == 2


@pytest.mark.parametrize("size", range(150, 320, 7))
def test_the_last_words_of_a_server(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, size: int
) -> None:
    monkeypatch.setenv("KEY", SECRET)
    code = f"import os, sys; sys.exit('early ' * 999 + os.environ['KEY'] + 'x' * {size} + ' end')"
    settings = {"command": sys.executable, "args": ["-c", code], "env": ["KEY:secret"]}
    message = failure(driver_for_test(McpClient, root=tmp_path, settings=settings).tools).message
    assert message.endswith("x end") and "ue+1" not in message


def test_a_tool_that_takes_too_long(stdio: Stdio) -> None:
    driver = stdio.make(timeout=1)
    error = failure(driver.call, "slow", {"text": "1.5"})
    assert error.kind == "timeout" and "sent" not in error.data
    # The late answer to that call is not taken for the one to the next.
    assert driver.call("echo", {"text": "a"})["text"] == "a"
    cancelled = next(line for line in stdio.lines if line.get("method", "").endswith("cancelled"))
    call = next(line for line in stdio.lines if line.get("method") == "tools/call")
    assert cancelled["params"]["requestId"] == call["id"]


def test_a_server_that_cannot_start(tmp_path: Path) -> None:
    for command in ("no-such-command-here", str(tmp_path / "gone")):
        driver = driver_for_test(McpClient, root=tmp_path, settings={"command": command})
        error = failure(driver.call, "echo")
        assert (error.kind, error.data) == ("invalid_request", {"sent": False})
    args = ["-c", "import sys; sys.exit('no config')"]
    driver = driver_for_test(
        McpClient, root=tmp_path, settings={"command": sys.executable, "args": args}
    )
    error = failure(driver.call, "echo")
    assert (error.kind, error.data) == ("unavailable", {"sent": False})
    assert "no config" in error.message


def test_a_server_that_does_not_read(tmp_path: Path) -> None:
    args = ["-c", "import time; time.sleep(60)"]
    settings = {"command": sys.executable, "args": args, "timeout": 0.5}
    driver = driver_for_test(McpClient, root=tmp_path, settings=settings)
    started = time.monotonic()
    assert failure(driver.call, "echo", {"text": "x" * 1_000_000}).kind == "timeout"
    assert time.monotonic() - started < 10


def test_the_folder_and_the_environment(stdio: Stdio, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GIVEN", "yes")
    monkeypatch.setenv("NOT_GIVEN", "no")
    monkeypatch.setenv("KEY", SECRET)
    found = json.loads(stdio.make(env=["GIVEN", "KEY:secret"]).call("environment")["text"])
    # Python and macOS add some of their own.
    added = {"LC_CTYPE", "__CF_USER_TEXT_ENCODING"}
    assert {name: value for name, value in found.items() if name not in added} == {
        "GIVEN": "yes",
        "KEY": "***",
    }
    error = failure(stdio.make(env=["NOT_THERE_AT_ALL"]).call, "echo")
    assert (error.kind, error.data) == ("invalid_request", {"sent": False})
    assert "NOT_THERE_AT_ALL" in error.message


def test_the_step_does_not_name_the_variables(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    for folder in ("steps", "flows", "config/drivers"):
        (tmp_path / folder).mkdir(parents=True)
    (tmp_path / "skein.toml").write_text(
        '[skein]\nflows = "flows/"\n\n[use]\nsteps = ["steps/"]\n\n'
        '[drivers.mcp]\nuse = "skein_drivers_mcp:McpClient"\n'
    )
    settings = {
        "command": sys.executable,
        "args": [str(SERVER), "--log", str(tmp_path / "messages.jsonl")],
        "env": ["NOTES_KEY:secret"],
    }
    # JSON is YAML too.
    (tmp_path / "config" / "drivers" / "mcp.yaml").write_text(json.dumps(settings))
    (tmp_path / "steps" / "notes.py").write_text(
        "import json\n\nfrom skein import Result, when\n\n\n"
        '@when("the environment is read", drivers={"mcp": ["call"]}, outputs={"key": str})\n'
        "def read(ctx):\n"
        '    """Ask the server what it got."""\n'
        '    found = json.loads(ctx.drivers.mcp.call("environment")["text"])\n'
        '    return Result(0, outputs={"key": found["NOTES_KEY"]})\n'
    )
    (tmp_path / "flows" / "notes.skein").write_text(
        "FLOW: Notes\n\n  SCENARIO: Main\n    WHEN the environment is read\n      AS [notes]\n"
    )
    monkeypatch.setenv("NOTES_KEY", SECRET)
    run = Skein(tmp_path).run("flows/notes.skein", executor="local")
    assert run.status == "passed", run.explain()
    assert run.outputs("notes") == {"key": "***"}
    monkeypatch.delenv("NOTES_KEY")
    run = Skein(tmp_path).run("flows/notes.skein", executor="local")
    assert run.status == "invalid"
    assert "P017" in run.explain() and "NOTES_KEY" in run.explain()


def test_a_list_of_tools_that_has_no_end(tmp_path: Path) -> None:
    server = HttpToolServer()
    server.endless = True
    with serving(server):
        assert failure(http(server, tmp_path).tools).kind == "unavailable"


# ---- HTTP ---------------------------------------------------------------------------------


def test_the_headers_of_the_new_protocol(tmp_path: Path) -> None:
    with serving(HttpToolServer()) as server:
        http(server, tmp_path).call("wétter", {"text": "a"})
        assert [name for name, _ in server.requests[:2]] == ["server/discover", "tools/list"]
        headers = server.of("tools/call")[0]
        assert headers["accept"] == "application/json, text/event-stream"
        assert headers["content-type"] == "application/json"
        assert headers["mcp-protocol-version"] == MODERN
        assert headers["mcp-method"] == "tools/call"
        name = base64.b64encode("wétter".encode()).decode()
        assert headers["mcp-name"] == f"=?base64?{name}?="
        assert "mcp-session-id" not in headers
        assert "mcp-name" not in server.of("tools/list")[0]


def test_an_argument_that_belongs_in_a_header(tmp_path: Path) -> None:
    with serving(HttpToolServer()) as server:
        driver = http(server, tmp_path)
        driver.call("region", {"region": "eu ", "deep": {"size": 7}})
        driver.call("region", {"region": "eu-1"})
        first, second = server.of("tools/call")
        assert first["mcp-param-region"] == "=?base64?ZXUg?="
        assert first["mcp-param-size"] == "7"
        assert second["mcp-param-region"] == "eu-1"
        assert "mcp-param-size" not in second
        assert len(server.of("tools/list")) == 3  # one list of three pages for both calls
        error = failure(driver.call, "region", {"region": ["eu"]})
        assert (error.kind, error.data) == ("invalid_request", {"sent": False})


def test_a_tool_with_a_wrong_header_is_left_out(tmp_path: Path) -> None:
    with serving(HttpToolServer()) as server:
        driver = http(server, tmp_path)
        assert "wrong" not in [tool["name"] for tool in driver.tools()]
        assert "wrong" in str(driver.log.records)  # type: ignore[union-attr]
        assert failure(driver.call, "wrong").data == {"sent": False}
        assert not server.of("tools/call")


def test_headers_that_the_server_refuses(tmp_path: Path) -> None:
    with serving(HttpToolServer()) as server:
        driver = http(server, tmp_path)
        server.mismatch = 1
        assert driver.call("echo", {"text": "a"})["text"] == "a"  # the list was read again
        assert len(server.of("tools/list")) == 6
        server.mismatch = 5
        assert failure(driver.call, "echo").data["code"] == -32020
        assert server.mismatch == 3


def test_a_tool_that_is_no_longer_read_only(tmp_path: Path) -> None:
    with serving(HttpToolServer()) as server:
        driver = http(server, tmp_path)
        driver.call_read("echo")
        server.marked, server.mismatch = False, 1  # it changed, and so did its headers
        assert failure(driver.call_read, "echo").data == {"sent": False}
        assert len(server.of("tools/call")) == 2 and server.mismatch == 0


def test_an_older_server_over_http(tmp_path: Path) -> None:
    with serving(HttpToolServer(OLD[1], style="sse")) as server:
        server.ask_first = True
        driver = http(server, tmp_path)
        assert driver.call("echo", {"text": "a"})["text"] == "a"
        assert [name for name, _ in server.requests] == [
            "server/discover",
            "initialize",
            "notifications/initialized",
            "tools/call",
            "reply",
            "reply",
        ]
        ping, roots = (message for message in server.log if "method" not in message)
        assert ping == {"jsonrpc": "2.0", "id": "a", "result": {}}
        assert (roots["id"], roots["error"]["code"]) == ("b", -32601)
        for _, headers in server.requests[2:]:
            assert headers["mcp-session-id"] == "session-1"
            assert headers["mcp-protocol-version"] == OLD[1]
        assert "mcp-session-id" not in server.of("initialize")[0]
        del driver
        gc.collect()
        assert server.of("DELETE")[0]["mcp-session-id"] == "session-1"


def test_a_session_that_ended(tmp_path: Path) -> None:
    with serving(HttpToolServer(OLD[0])) as server:
        driver = http(server, tmp_path)
        driver.call("echo")
        server.sessions = {"another"}
        assert driver.call("add", {"n": 1})["data"] == {"n": 1}
        assert len(server.of("initialize")) == 2
        assert len(server.of("server/discover")) == 1
        assert server.count("tools/call") == 3  # the second was refused before it did anything


@pytest.mark.parametrize("versions", [[OLD[0]], ["2031-01-01", OLD[0]]])
def test_a_new_server_that_names_an_older_version(tmp_path: Path, versions: list[str]) -> None:
    with serving(HttpToolServer(MODERN, supported=versions)) as server:
        assert http(server, tmp_path).call("echo", {"text": "a"})["text"] == "a"
        assert server.of("tools/call")[0]["mcp-protocol-version"] == OLD[0]


@pytest.mark.parametrize(
    ("status", "kind"),
    [(401, "auth"), (403, "auth"), (408, "timeout"), (429, "rate_limit"), (503, "unavailable")]
    + [(302, "invalid_request"), (404, "not_found")],
)
def test_the_kind_of_a_status(tmp_path: Path, status: int, kind: str) -> None:
    with serving(HttpToolServer()) as server:
        driver = http(server, tmp_path)
        driver.call("echo")
        server.refuse = (status, {"Retry_After": "7", "Location": "http://example.com"}, "no way")
        before = len(server.requests)
        error = failure(driver.call, "add")
        assert type(error) is DriverError
        assert (error.kind, error.data["status"]) == (kind, status)
        assert len(server.requests) == before + 1  # it is never sent again
        assert error.retry_after_s == (7 if status in (429, 503) else None)
        assert "sent" not in error.data
        fresh = failure(http(server, tmp_path).call, "add")
        assert (fresh.kind, fresh.data["sent"]) == (kind, False)


def test_a_404_without_a_session_is_never_sent_again(tmp_path: Path) -> None:
    with serving(HttpToolServer(OLD[0])) as server:
        driver = http(server, tmp_path)
        server.anonymous = True
        driver.call("echo")
        server.refuse = (404, {}, "gone")
        assert failure(driver.call, "add").data["status"] == 404
        assert len(server.of("initialize")) == 1


def test_a_server_that_is_not_there(tmp_path: Path) -> None:
    with serving(HttpToolServer()) as server:
        address = server.url
    settings = {"url": address + "?key=abcd"}
    error = failure(driver_for_test(McpClient, root=tmp_path, settings=settings).call, "echo")
    assert (error.kind, error.data) == ("unavailable", {"sent": False})
    assert "abcd" not in error.message


@pytest.mark.parametrize(("style", "kind"), [("cut", "unavailable"), ("trickle", "timeout")])
def test_a_stream_without_an_answer(tmp_path: Path, style: str, kind: str) -> None:
    with serving(HttpToolServer(style=style)) as server:
        started = time.monotonic()
        error = failure(http(server, tmp_path, timeout=1).call, "echo")
        assert error.kind == kind and "sent" not in error.data
        assert server.count("tools/call") == 1
        assert time.monotonic() - started < 30


def test_an_answer_that_is_no_json(tmp_path: Path) -> None:
    with serving(HttpToolServer()) as server:
        driver = http(server, tmp_path)
        driver.call("echo")
        for body in ("<html>", "[]", '{"jsonrpc": "2.0", "id": 0, "result": {}}'):
            server.refuse = (200, {"Content_Type": "application/json"}, body)
            assert failure(driver.call, "echo").kind == "unavailable"


# ---- the secret headers -------------------------------------------------------------------


def with_headers(server: HttpToolServer, root: Path, headers: str) -> McpClient:
    settings = {"url": server.url, "timeout": 5}
    environ = {"SKEIN_DRIVERS__MCP__HEADERS": headers}
    return driver_for_test(McpClient, root=root, settings=settings, environ=environ)


def test_the_headers_go_with_every_request_and_are_never_shown(tmp_path: Path) -> None:
    with serving(HttpToolServer(OLD[0], style="sse")) as server:
        server.secret = SECRET
        given = f"Authorization: Bearer {SECRET}\nX-Team: green-team-key"
        driver = with_headers(server, tmp_path, given)
        assert driver.call("echo", {"text": "is "})["text"] == "is ***"
        error = failure(driver.call, "fail")
        assert SECRET not in error.message + str(error.data)
        for _, headers in server.requests:
            assert headers["authorization"] == f"Bearer {SECRET}"
            assert headers["x-team"] == "green-team-key"


def test_a_cut_message_never_holds_a_part_of_a_secret(tmp_path: Path) -> None:
    with serving(HttpToolServer()) as server:
        driver = with_headers(server, tmp_path, f"Authorization: Bearer {SECRET}")
        for size in range(200, 300, 3):
            server.refuse = (400, {}, "x" * size + SECRET)
            assert "s3c" not in failure(driver.call, "echo").message


@pytest.mark.parametrize(
    "headers",
    ["", "no colon", "A B: c", "A: é", "Accept: text/html", "mcp-session-id: 1", "Host: x"]
    + ["A: 1\nA: 2", "A:"],
)
def test_headers_that_make_no_sense(tmp_path: Path, headers: str) -> None:
    server = HttpToolServer()
    server.url = "https://example.com/mcp"
    with pytest.raises(ValueError) as error:
        with_headers(server, tmp_path, headers or "\n")
    assert "headers" in str(error.value)
    assert "é" not in str(error.value) and "text/html" not in str(error.value)


# ---- the settings -------------------------------------------------------------------------


@pytest.mark.parametrize(
    "settings",
    [
        {},
        {"command": "a", "url": "https://example.com/mcp"},
        {"command": "./server"},
        {"command": "server --port 1"},
        {"url": "ftp://example.com"},
        {"url": "https://ann:key@example.com/mcp"},
        {"url": "https://example.com/#mcp"},
        {"url": "https://example.com/mcp", "args": ["a"]},
        {"url": "https://example.com/mcp", "env": ["PATH"]},
        {"command": "a", "env": ["A=1"]},
        {"command": "a", "timeout": 0},
    ],
)
def test_settings_that_make_no_sense(tmp_path: Path, settings: dict[str, Any]) -> None:
    with pytest.raises(ValueError):
        driver_for_test(McpClient, root=tmp_path, settings=settings)


def test_headers_need_an_address(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__MCP__HEADERS": "A: b"}
    with pytest.raises(ValueError, match="url"):
        driver_for_test(McpClient, root=tmp_path, settings={"command": "a"}, environ=environ)


# ---- which failures say that nothing was sent --------------------------------------------

# The core keeps the record of a line with ONCE after `timeout` and `unavailable`, unless the error
# has `sent: False`: the tool was not called.


def says(call: Callable[..., Any], *args: Any) -> tuple[str, bool]:
    """The kind of a failure, and whether it says that the tool was not called."""
    error = failure(call, *args)
    assert error.data.get("sent", False) is False
    return error.kind, "sent" in error.data


@pytest.mark.parametrize(
    ("refuse", "style", "kind"),
    [
        ((408, {}, "late"), "json", "timeout"),
        ((500, {}, "no"), "json", "unavailable"),
        ((503, {}, "no"), "json", "unavailable"),
        ((200, {"Content_Type": "application/json"}, "<html>"), "json", "unavailable"),
        (None, "cut", "unavailable"),
        (None, "trickle", "timeout"),
    ],
)
def test_a_call_over_http_that_fails(tmp_path: Path, refuse: Any, style: str, kind: str) -> None:
    """Before the conversation began, no tool was called. After that nobody knows."""
    with serving(HttpToolServer(style=style)) as server:
        driver = http(server, tmp_path, timeout=1)
        if refuse:
            server.refuse = refuse
            assert says(driver.call, "echo")[1] is True
            server.refuse = None
        driver.tools()
        server.refuse = refuse
        assert says(driver.call, "echo") == (kind, False)


def test_a_server_that_went_away(tmp_path: Path) -> None:
    with serving(HttpToolServer()) as server:
        driver = http(server, tmp_path)
        driver.tools()
    assert says(driver.call, "echo") == ("unavailable", True)
    with serving(HttpToolServer()) as server:
        secure = {"url": server.url.replace("http:", "https:")}  # it speaks no TLS
        driver = driver_for_test(McpClient, root=tmp_path, settings=secure)
        assert says(driver.call, "echo") == ("unavailable", True)


def test_a_proxy_that_refuses(monkeypatch: pytest.MonkeyPatch) -> None:
    with serving(HttpToolServer()) as server:
        for name in ("HTTPS_PROXY", "https_proxy"):
            monkeypatch.setenv(name, server.url.removesuffix("/mcp"))
        for name in ("NO_PROXY", "no_proxy"):
            monkeypatch.delenv(name, raising=False)
        transport = HttpTransport("https://service.example/mcp", {}, "test")
        assert says(transport.notify, {}, {}, 5.0) == ("unavailable", True)
        assert server.requests == []


@pytest.mark.parametrize("era", [MODERN, OLD[0]])
def test_a_process_that_ended_before_the_call(stdio: Stdio, era: str) -> None:
    driver = stdio.make("--era", era, "--calls", "1")
    assert driver.call("echo", {"text": "a"})["text"] == "a"
    client: Any = driver._client
    end = time.monotonic() + 10
    while not client._transport._running.ended and time.monotonic() < end:
        time.sleep(0.02)
    error = failure(driver.call, "add")
    assert (error.kind, error.data) == ("unavailable", {"sent": False})
    assert "ended with code 3" in error.message
    assert stdio.methods.count("tools/call") == 1
    assert driver.call("echo", {"text": "again"})["text"] == "again"  # a new process


@pytest.mark.parametrize(
    ("tool", "kind"), [("quit", "unavailable"), ("slow", "timeout"), ("odd", "unavailable")]
)
def test_a_call_of_a_process_that_fails(stdio: Stdio, tool: str, kind: str) -> None:
    driver = stdio.make()
    driver.tools()
    driver._client._timeout = 0.5 if tool == "slow" else 20  # type: ignore[union-attr]
    assert says(driver.call, tool) == (kind, False)


@pytest.mark.parametrize(
    ("tool", "arguments"), [("", None), ("echo", ["a"]), ("echo", {"a": float("nan")})]
)
def test_a_call_that_is_refused_before_it_is_sent(stdio: Stdio, tool: str, arguments: Any) -> None:
    assert says(stdio.make().call, tool, arguments) == ("invalid_request", True)
    assert not stdio.path.exists()


@pytest.mark.parametrize("style", ["json", "sse"])
def test_an_answer_above_the_limit_is_refused(tmp_path: Path, style: str) -> None:
    large = {"text": "x" * (2 << 20)}
    with serving(HttpToolServer(style=style)) as server:
        error = failure(http(server, tmp_path, max_answer_mb=1).call, "echo", large)
        assert (error.kind, "sent" in error.data) == ("invalid_request", False)
        assert "above max_answer_mb (1 MB)" in error.message
        assert len(http(server, tmp_path).call("echo", large)["text"]) == 2 << 20


def test_the_limit_is_one_mb_or_more(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="max_answer_mb"):
        settings = {"url": "https://example.com/mcp", "max_answer_mb": 0}
        driver_for_test(McpClient, root=tmp_path, settings=settings)


def test_the_libraries_of_http_log_no_address(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    with serving(HttpToolServer(OLD[0])) as server:
        settings = {"url": server.url + "?key=key-of-the-test"}
        driver = driver_for_test(McpClient, root=tmp_path, settings=settings)
        driver.call("echo")
        del driver
        gc.collect()  # the session is ended with a request too
        assert "key-of-the-test" not in caplog.text and "/mcp" not in caplog.text
        assert "a request to the MCP server" in caplog.text
        caplog.clear()
        httpx.get(server.url + "?key=of-the-program")  # another request of the program
    assert "of-the-program" in caplog.text


def test_the_address_of_a_redirect_is_named_without_what_may_be_secret(tmp_path: Path) -> None:
    with serving(HttpToolServer()) as server:
        server.refuse = (302, {"Location": "http://me:hidden@example.com/a#hidden"}, "")
        error = failure(http(server, tmp_path).call, "add")
        assert "example.com" in error.message and "hid" not in error.message
