"""The runner `ollama`, with a stand-in for the command and for its server (docs/local.md)."""

from __future__ import annotations

import os
import shutil
import sys
import threading
import time
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Any

import fake_ollama
import pytest
from skein.cli import main
from skein.testing import driver_for_test, fake, run_flow, service_contract
from skein.testing.services import free_port

from skein_drivers_local import ModelServer
from skein_drivers_local.ollama import OllamaRunner, host_of
from skein_drivers_model import Model
from skein_drivers_model.openai import LocalModel

HERE = Path(__file__).parent
PROJECT = HERE / "project"
NOBODY = "127.0.0.1:1"  # nothing answers there: a test never finds a real Ollama
Config: Any = ModelServer.Config


@pytest.fixture(scope="module")
def folder(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return tmp_path_factory.mktemp("ollama")


@pytest.fixture(autouse=True)
def command(folder: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """`ollama` on the PATH is the stand-in, also for the process of a service."""
    file = folder / "bin" / "ollama"
    if not file.exists():
        file.parent.mkdir()
        file.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{fake_ollama.__file__}" "$@"\n')
        file.chmod(0o755)
    monkeypatch.setenv("PATH", f"{file.parent}{os.pathsep}/bin{os.pathsep}/usr/bin")
    monkeypatch.delenv("OLLAMA_HOST", raising=False)
    return file


@pytest.fixture
def running(tmp_path: Path) -> Iterator[fake_ollama.Ollama]:
    """An Ollama that somebody else started."""
    server = fake_ollama.Ollama(("127.0.0.1", 0), tmp_path / "theirs")
    thread = threading.Thread(target=server.serve_forever, args=(0.05,), daemon=True)
    thread.start()
    yield server
    server.shutdown()
    server.server_close()


def host(server: fake_ollama.Ollama) -> str:
    return f"127.0.0.1:{server.server_address[1]}"


def config(folder: Path, **settings: Any) -> Any:
    given = {"model": "gemma4", "port": free_port(), "ollama_host": NOBODY}
    return Config(**{"runner": "ollama", "cache_dir": str(folder), **given, **settings})


class Served:
    """A runner that serves in a thread of the test."""

    def __init__(self, settings: Any) -> None:
        self.runner = OllamaRunner(settings)
        self.error: Exception | None = None
        self.thread = threading.Thread(target=self._serve, daemon=True)
        self.thread.start()

    def _serve(self) -> None:
        try:
            self.runner.serve()
        except Exception as error:
            self.error = error

    def until_ready(self) -> OllamaRunner:
        until = time.monotonic() + 20
        while time.monotonic() < until:
            assert self.error is None, self.error
            try:
                if self.runner.ready():
                    return self.runner
            except OSError:
                pass
            time.sleep(0.02)
        raise AssertionError("not ready after 20 s")

    def until_failed(self) -> str:
        self.thread.join(20)
        assert self.error is not None
        return str(self.error)

    def stop(self) -> None:
        self.runner.stop()
        self.thread.join(20)
        assert not self.thread.is_alive()


Serve = Callable[..., Served]


@pytest.fixture
def serve(tmp_path: Path) -> Iterator[Serve]:
    made: list[Served] = []

    def start(**settings: Any) -> Served:
        made.append(Served(config(tmp_path / "own", **settings)))
        return made[-1]

    yield start
    for one in made:
        one.stop()


# ---- as a service of a run -------------------------------------------------------------------

STARTED_PORT, FOUND_PORT = free_port(), free_port()


class TestStarted(
    service_contract(  # type: ignore[misc]
        lambda: _service(port=STARTED_PORT, cache_dir=str(TestStarted.folder))
    )
):
    """It starts an Ollama of its own."""

    folder: Path

    @pytest.fixture(autouse=True)
    def _models(self, tmp_path: Path) -> None:
        type(self).folder = tmp_path / "models"


class TestFound(
    service_contract(  # type: ignore[misc]
        lambda: _service(port=FOUND_PORT, ollama_host=TestFound.host)
    )
):
    """It finds one that runs."""

    host: str

    @pytest.fixture(autouse=True)
    def _running(self, running: fake_ollama.Ollama) -> None:
        type(self).host = host(running)


def _service(**settings: Any) -> Any:
    server = ModelServer()
    server.config = Config(
        **{"runner": "ollama", "model": "gemma4", "ollama_host": NOBODY, **settings}
    )
    return server


def test_a_flow_asks_the_model(tmp_path: Path, running: fake_ollama.Ollama) -> None:
    result = run_flow(
        PROJECT / "flows" / "ask.skein",
        {"text": "Is it warm?"},
        settings={
            "services.assistant.port": free_port(),
            "services.assistant.ollama_host": host(running),
        },
        root=PROJECT,
    )
    assert result.status == "passed", result.explain()
    assert result.outputs("answer")["text"] == "0 images, 77 tokens: Is it warm?"
    assert running.calls[0] == "/api/pull gemma4:latest"


def test_ollama_host_reaches_a_service_that_names_it(
    running: fake_ollama.Ollama, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OLLAMA_HOST", host(running))
    result = run_flow(
        PROJECT / "flows" / "ask.skein",
        {"text": "Is it warm?"},
        settings={
            "services.assistant.port": free_port(),
            "services.assistant.env": ["OLLAMA_HOST"],
        },
        root=PROJECT,
    )
    assert result.status == "passed", result.explain()
    assert running.calls[0] == "/api/pull gemma4:latest"


def test_the_setting_wins_over_the_variable(
    serve: Serve, running: fake_ollama.Ollama, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OLLAMA_HOST", NOBODY)
    serve(ollama_host=host(running), env=["OLLAMA_HOST"]).until_ready()
    assert running.names == ["gemma4:latest"]


def test_a_fake_answers_in_place_of_the_service() -> None:
    answer = {"text": "Yes.", "data": None, "model": "fake", "input_tokens": 1, "output_tokens": 1}
    result = run_flow(
        PROJECT / "flows" / "ask.skein",
        {"text": "Is it warm?"},
        drivers={"assistant": fake(Model, {"complete": {**answer, "stop_reason": "stop"}})},
        root=PROJECT,
    )
    assert result.status == "passed", result.explain()
    assert result.outputs("answer")["text"] == "Yes."


def test_a_fake_from_the_command_line(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root)
    monkeypatch.chdir(root)
    script = HERE.parent.parent / "model" / "fixtures" / "model.yaml"
    given = ["--input", "text=Is it warm?", "--driver", f"assistant=fake:{script}"]
    assert main(["run", "flows/ask.skein", *given]) == 0, capsys.readouterr()
    [result] = root.rglob("result.json")
    assert "Hello from the fake." in result.read_text()
    assert not list(root.rglob("service.json"))  # no service started


# ---- an Ollama of its own --------------------------------------------------------------------


def test_it_starts_ollama_and_pulls_the_model(serve: Serve, tmp_path: Path, capfd: Any) -> None:
    served = serve()
    runner = served.until_ready()
    calls = (tmp_path / "own" / "calls.txt").read_text().splitlines()
    assert calls == ["/api/pull gemma4:latest", "/api/generate gemma4:latest"]
    said = capfd.readouterr().out
    assert "starts `ollama serve`" in said
    assert "pulls gemma4:latest" in said and "pulling aeda25e63ebd 100 %" in said
    assert f"gemma4:latest has the revision {fake_ollama.digest('gemma4:latest')[:12]}" in said
    assert runner.contract == "model"


def test_a_model_that_is_there_is_not_pulled(serve: Serve, tmp_path: Path) -> None:
    serve().until_ready()
    again = serve()
    again.until_ready()
    calls = (tmp_path / "own" / "calls.txt").read_text().splitlines()
    assert [call for call in calls if "pull" in call] == ["/api/pull gemma4:latest"]


def test_its_ollama_ends_with_it(serve: Serve, tmp_path: Path) -> None:
    served = serve()
    served.until_ready()
    pid = int((tmp_path / "own" / "pid").read_text())
    os.kill(pid, 0)
    served.stop()
    with pytest.raises(ProcessLookupError):
        os.kill(pid, 0)


def test_the_end_of_ollama_is_the_end_of_the_service(serve: Serve, tmp_path: Path) -> None:
    served = serve()
    served.until_ready()
    os.kill(int((tmp_path / "own" / "pid").read_text()), 9)
    assert "`ollama serve` ended with status -9" in served.until_failed()


def test_ollama_that_does_not_start(serve: Serve, command: Path, monkeypatch: Any) -> None:
    broken = command.parent.parent / "broken" / "ollama"
    broken.parent.mkdir(exist_ok=True)
    broken.write_text("#!/bin/sh\nexit 3\n")
    broken.chmod(0o755)
    monkeypatch.setenv("PATH", str(broken.parent))
    assert "`ollama serve` ended with status 3" in serve().until_failed()


def test_without_the_command_it_says_so(serve: Serve, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PATH", "/nowhere")
    said = serve().until_failed()
    assert "there is no command `ollama` on this machine" in said
    assert "https://ollama.com/download" in said and "ollama_host" in said


def test_a_port_that_is_taken(serve: Serve, running: fake_ollama.Ollama) -> None:
    port = running.server_address[1]
    assert f"port {port} is in use" in serve(port=port).until_failed()
    assert f"port {port} is in use" in serve(port=port, ollama_host=host(running)).until_failed()
    assert running.calls == []


# ---- the model -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("model", "message"),
    [
        (fake_ollama.UNKNOWN, "pull model manifest: file does not exist"),
        (fake_ollama.BROKEN, "model requires more system memory than is available"),
    ],
)
def test_a_model_that_cannot_be_used(serve: Serve, model: str, message: str) -> None:
    said = serve(model=model).until_failed()
    assert model in said and message in said


def test_the_revision_is_the_digest_of_the_model(serve: Serve) -> None:
    digest = fake_ollama.digest("gemma4:latest")
    serve(revision=digest[:12]).until_ready()
    serve(revision=f"sha256:{digest}").until_ready()


def test_another_revision_is_an_error(serve: Serve, running: fake_ollama.Ollama) -> None:
    running.add("gemma4:latest")
    said = serve(revision="0123456789ab", ollama_host=host(running)).until_failed()
    assert "gemma4:latest has the revision" in said and "not 0123456789ab" in said
    assert running.calls == []  # another version is not pulled over the one of somebody else


def test_the_names_of_models(serve: Serve, running: fake_ollama.Ollama) -> None:
    for name in ("gemma4:12b", "hf.co/somebody/some-model"):
        serve(model=name, ollama_host=host(running)).until_ready()
    assert set(running.names) == {"gemma4:12b", "hf.co/somebody/some-model:latest"}


# ---- an Ollama that runs ---------------------------------------------------------------------


def test_it_uses_the_ollama_that_runs(
    serve: Serve, running: fake_ollama.Ollama, tmp_path: Path
) -> None:
    served = serve(ollama_host=host(running))
    runner = served.until_ready()
    assert running.calls == ["/api/pull gemma4:latest", "/api/generate gemma4:latest"]
    assert not (tmp_path / "own").exists()  # none was started
    model = _driver(runner, tmp_path)
    assert model.complete("Hello?").text == "0 images, 1024 tokens: Hello?"
    served.stop()
    assert running.names == ["gemma4:latest"]  # it still runs


def test_the_variable_of_ollama_names_it(
    serve: Serve, running: fake_ollama.Ollama, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OLLAMA_HOST", f"http://{host(running)}")
    serve(ollama_host="").until_ready()
    assert running.names == ["gemma4:latest"]


@pytest.mark.parametrize(
    ("text", "found"),
    [
        ("", ("127.0.0.1", 11434)),
        ("0.0.0.0", ("127.0.0.1", 11434)),
        (":9000", ("127.0.0.1", 9000)),
        ("models.example", ("models.example", 11434)),
        ("http://models.example", ("models.example", 80)),
        ("http://10.0.0.7:9000/", ("10.0.0.7", 9000)),
        ("[::1]:9000", ("::1", 9000)),
    ],
)
def test_the_forms_of_ollama_host(text: str, found: tuple[str, int]) -> None:
    assert host_of(text) == found


# ---- the driver ------------------------------------------------------------------------------


def _driver(runner: OllamaRunner, folder: Path) -> Any:
    binding = runner.binding(f"127.0.0.1:{runner.config.port}")
    assert binding["use"] == "skein_drivers_model.openai:LocalModel"
    return driver_for_test(LocalModel, root=folder, settings=binding["settings"])


def test_the_binding(tmp_path: Path) -> None:
    runner = OllamaRunner(config(tmp_path))
    assert runner.binding("10.0.0.7:18080") == {
        "use": "skein_drivers_model.openai:LocalModel",
        "settings": {
            "base_url": "http://10.0.0.7:18080/v1",
            "model": "gemma4",
            "profile": "ollama",
            "timeout_s": 600.0,
        },
    }


def test_more_settings_of_the_driver() -> None:
    server = _service(driver={"max_tokens": 4096, "timeout_s": 30.0})
    settings = server.binding("10.0.0.7:18080")["settings"]
    assert (settings["max_tokens"], settings["timeout_s"]) == (4096, 30.0)
    assert settings["model"] == "gemma4"
    server._check_driver()


def test_a_picture(serve: Serve, tmp_path: Path) -> None:
    picture = tmp_path / "dot.png"
    picture.write_bytes(b"\x89PNG\r\n\x1a\n" + b"\0" * 32)
    model = _driver(serve().until_ready(), tmp_path)
    assert model.complete("What is it?", images=[str(picture)]).text.startswith("1 images")


# ---- the settings ----------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("settings", "message"),
    [
        ({"device": "cuda"}, "Ollama chooses the device itself"),
        ({"revision": "main"}, "revision is 'main'; for Ollama it is the digest"),
        ({"ollama_host": "https://models.example"}, "ollama_host is https://models.example"),
        ({"ollama_host": "models.example/ollama"}, "ollama_host is models.example/ollama"),
        ({"ollama_host": "models.example:many"}, "ollama_host is models.example:many"),
        ({"model": "gemma4:cloud"}, "gemma4:cloud does not run on this machine"),
        ({"model": "gemma4:120b-cloud"}, "gemma4:120b-cloud does not run on this machine"),
    ],
)
def test_wrong_settings(tmp_path: Path, settings: dict[str, Any], message: str) -> None:
    with pytest.raises(ValueError) as error:
        config(tmp_path, **settings)
    assert message in str(error.value)


def test_the_source_is_enough() -> None:
    assert Config(source="ollama", model="gemma4").chosen == "ollama"
