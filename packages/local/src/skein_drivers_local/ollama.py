"""The runner `ollama`: text and vision models of Ollama (docs/local.md · Ollama). It uses an Ollama
that runs already, or starts one that ends with the service."""

from __future__ import annotations

import atexit
import http.client
import json
import os
import re
import shutil
import subprocess
import threading
import time
from collections.abc import Iterator
from typing import Any
from urllib.parse import urlsplit

from skein_drivers_local.relay import Relay
from skein_drivers_local.runner import Runner, printable

DEFAULT_PORT = 11434
LOOK_S = 2.0  # how long an Ollama that may run has to answer
START_S = 60.0  # how long one that was started has
LOAD_S = 1800.0  # between two signs of life of a download or of a model that loads
STOP_S = 3.0  # less than the time the executor gives the service itself
ANSWER_S = 600.0  # the driver's timeout: a model without a GPU is slow
DOWNLOAD = "https://ollama.com/download"
_DIGEST = re.compile(r"(sha256:)?[0-9a-f]{8,64}")


def host_of(text: str) -> tuple[str, int]:
    """The address in `OLLAMA_HOST`, in the forms that Ollama takes: `host`, `host:port`,
    `:port`, `http://host:port`."""
    scheme, found, rest = text.strip().rpartition("://")
    try:
        parts = urlsplit(f"//{rest}")
        port = parts.port
    except ValueError:
        raise ValueError(f"{text} is no address of the form host:port") from None
    if (scheme or "http") != "http" or parts.path.strip("/") or parts.query:
        raise ValueError(
            f"{text}: only plain http without a path; give any other address to a binding of "
            "the model driver, as base_url"
        )
    host = parts.hostname or "127.0.0.1"
    if host == "0.0.0.0":  # where it listens, and not where one reaches it
        host = "127.0.0.1"
    return host, port or (80 if found else DEFAULT_PORT)


class OllamaRunner(Runner):
    contract = "model"

    def __init__(self, config: Any) -> None:
        super().__init__(config)
        last = config.model.rpartition("/")[2]
        self.model = config.model if ":" in last else f"{config.model}:latest"
        self.api = _Api(config.reach, config.port)
        self.loaded = threading.Event()
        self.child: subprocess.Popen[bytes] | None = None
        self.relay: Relay | None = None

    @classmethod
    def check(cls, config: Any) -> None:
        if config.device:
            raise ValueError("Ollama chooses the device itself: leave device empty")
        if config.revision and not _DIGEST.fullmatch(config.revision):
            raise ValueError(
                f"revision is {config.revision!r}; for Ollama it is the digest of the model, "
                "or the start of it: the column ID of `ollama list`"
            )
        if config.model.endswith((":cloud", "-cloud")):
            raise ValueError(f"{config.model} does not run on this machine but at Ollama")
        try:
            host_of(config.ollama_host)
        except ValueError as error:
            raise ValueError(f"ollama_host is {error}") from None

    def binding(self, address: str) -> dict[str, Any]:
        settings = {
            "base_url": f"http://{address}/v1",
            "model": self.config.model,
            "profile": "ollama",
            "timeout_s": ANSWER_S,
        }
        return {"use": "skein_drivers_model.openai:LocalModel", "settings": settings}

    def ready(self) -> bool:
        return self.loaded.is_set() and self.api.answers()

    def serve(self) -> None:
        self.refuse_a_taken_port()
        found = host_of(self.config.ollama_host or os.environ.get("OLLAMA_HOST", ""))
        try:
            if _Api(*found).answers():
                self._pass_on(found)
            else:
                self._start()
        finally:
            self.loaded.clear()
            self.stop()

    def stop(self) -> None:
        """End what this runner started. An Ollama that ran before goes on."""
        relay, child = self.relay, self.child
        if relay is not None:
            relay.shutdown()
            relay.server_close()
        if child is not None and child.poll() is None:
            child.terminate()
            try:
                child.wait(STOP_S)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()

    # ---- an Ollama ---------------------------------------------------------------------------

    def _pass_on(self, found: tuple[str, int]) -> None:
        self.note(f"uses the Ollama that runs at {found[0]}:{found[1]}")
        self.relay = Relay((self.config.bind, self.config.port), found)
        running = threading.Thread(target=self.relay.serve_forever, args=(0.1,), daemon=True)
        running.start()
        self._load()
        running.join()

    def _start(self) -> None:
        command = shutil.which("ollama")
        if command is None:
            raise RuntimeError(
                f"there is no command `ollama` on this machine. Install it ({DOWNLOAD}), or name "
                "an Ollama that runs in the setting ollama_host"
            )
        address = f"{self.config.bind}:{self.config.port}"
        more = {"OLLAMA_HOST": address, "OLLAMA_KEEP_ALIVE": "-1", "OLLAMA_NO_CLOUD": "1"}
        if self.config.cache is not None:
            more["OLLAMA_MODELS"] = str(self.config.cache)
        self.note(f"starts `ollama serve` at {address}")
        self.child = subprocess.Popen([command, "serve"], env={**os.environ, **more})
        atexit.register(self.stop)  # `serve` runs in a thread that the end of the job cuts off
        until = time.monotonic() + START_S
        while not self.api.answers():
            self._refuse_the_end(self.child.poll())
            if time.monotonic() > until:
                raise RuntimeError(f"`ollama serve` does not answer after {START_S:g} s")
            time.sleep(0.05)
        self._load()
        self._refuse_the_end(self.child.wait())

    def _refuse_the_end(self, status: int | None) -> None:
        if status is not None:
            raise RuntimeError(f"`ollama serve` ended with status {status}; its output is above")

    # ---- the model ---------------------------------------------------------------------------

    def _load(self) -> None:
        """Bring the model to this machine and into memory."""
        digest = self._digest()
        if digest is None:
            self._pull()
            digest = self._digest()
        if digest is None:
            raise RuntimeError(f"Ollama does not list {self.model} after it was pulled")
        wanted = self.config.revision.removeprefix("sha256:")
        if not digest.startswith(wanted):
            raise RuntimeError(
                f"{self.model} has the revision {printable(digest[:12])}, not {wanted}. "
                "`ollama pull` brings "
                "the newest one; an older one needs a name of its own"
            )
        self.note(f"{self.model} has the revision {digest[:12]}")
        self._asked(self.api.post("/api/generate", {"model": self.model}))
        self.loaded.set()

    def _digest(self) -> str | None:
        """The digest of the model, or None when it is not on this machine."""
        for one in self.api.get("/api/tags").get("models") or []:
            if one.get("name") == self.model:
                return str(one.get("digest", "")).removeprefix("sha256:")
        return None

    def _pull(self) -> None:
        self.note(f"pulls {self.model}")
        said = ""
        for state in self.api.post("/api/pull", {"model": self.model}):
            self._asked([state])
            text = str(state.get("status", ""))
            if state.get("total"):  # one note for each tenth of a part
                text += f" {state.get('completed', 0) * 10 // state['total'] * 10} %"
            if text != said:
                self.note(text)
                said = text

    def _asked(self, answers: Iterator[dict[str, Any]] | list[dict[str, Any]]) -> None:
        for answer in answers:
            if "error" in answer:
                raise RuntimeError(printable(f"Ollama cannot use {self.model}: {answer['error']}"))


class _Api:
    """The few calls of Ollama's API. It uses no proxy: the server is near."""

    def __init__(self, host: str, port: int) -> None:
        self.host, self.port = host, port

    def answers(self) -> bool:
        try:
            found: object = self.get("/api/version", LOOK_S)
            return isinstance(found, dict) and "version" in found
        except (OSError, http.client.HTTPException, ValueError):
            return False

    def get(self, path: str, seconds: float = LOAD_S) -> dict[str, Any]:
        return next(self._lines("GET", path, None, seconds), {})

    def post(self, path: str, body: dict[str, Any]) -> Iterator[dict[str, Any]]:
        """The lines of the answer. An error has the key `error`, whatever its status is."""
        return self._lines("POST", path, json.dumps(body), LOAD_S)

    def _lines(
        self, method: str, path: str, body: str | None, seconds: float
    ) -> Iterator[dict[str, Any]]:
        connection = http.client.HTTPConnection(self.host, self.port, timeout=seconds)
        try:
            connection.request(method, path, body, {"Content-Type": "application/json"})
            for line in connection.getresponse():
                if line.strip():
                    yield json.loads(line)
        finally:
            connection.close()
