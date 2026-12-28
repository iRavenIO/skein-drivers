"""The runner `transformers`: models of Hugging Face that are no chat models (docs/local.md ·
Timestral). It loads the model and serves the API that `LocalForecast` speaks (docs/forecast.md ·
The API of a local model)."""

from __future__ import annotations

import http.client
import json
import threading
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib import import_module
from pathlib import Path
from socketserver import TCPServer
from typing import Any

from skein_drivers_local.runner import Runner, printable
from skein_drivers_local.timestral import FILES, INSTALL, Timestral, package

MAX_BODY = 64 * 1024 * 1024
ANSWER_S = 600.0  # the driver's timeout: a long horizon without a GPU is slow
EXTRA = "skein-drivers-local[transformers]"


class TransformersRunner(Runner):
    contract = "forecast"

    def __init__(self, config: Any) -> None:
        super().__init__(config)
        self.loaded = threading.Event()
        self.server: _Server | None = None

    @classmethod
    def check(cls, config: Any) -> None:
        if "timestral" not in config.model.rpartition("/")[2].lower():
            raise ValueError(
                f"the runner transformers knows Timestral models only, not {config.model}"
            )
        if Path(config.model).is_absolute() and config.revision:
            raise ValueError("a folder has no revision: leave it empty")
        if config.ollama_host:
            raise ValueError("ollama_host is for the runner ollama")

    def binding(self, address: str) -> dict[str, Any]:
        settings = {"base_url": f"http://{address}", "timeout_s": ANSWER_S}
        return {"use": "skein_drivers_forecast.local:LocalForecast", "settings": settings}

    def ready(self) -> bool:
        if not self.loaded.is_set():
            return False
        connection = http.client.HTTPConnection(self.config.reach, self.config.port, timeout=5)
        try:
            connection.request("GET", "/health")
            return connection.getresponse().status == 200
        finally:
            connection.close()

    def serve(self) -> None:
        self.refuse_a_taken_port()
        try:
            package()
        except ImportError as error:
            raise RuntimeError(
                f"the packages for this model are missing ({error}). Install {EXTRA}, and the "
                f"package of the model: {INSTALL}"
            ) from None
        folder, name = self._folder()
        self.note(f"loads {name}")
        model = Timestral(folder, self.config.device or "cpu")
        with _Server((self.config.bind, self.config.port), model, name, self.note) as server:
            self.server = server
            self.loaded.set()
            try:
                server.serve_forever(poll_interval=0.1)
            finally:
                self.loaded.clear()

    def stop(self) -> None:
        if self.loaded.is_set() and self.server is not None:
            self.server.shutdown()

    def _folder(self) -> tuple[Path, str]:
        """The folder with the files of the model, and the name of the model for an answer. A
        model of Hugging Face is downloaded when it is not in the cache."""
        given = Path(self.config.model)
        if given.is_absolute():
            return given, given.name
        try:
            found = import_module("huggingface_hub").snapshot_download(
                self.config.model,
                revision=self.config.revision or None,
                cache_dir=self.config.cache,
                allow_patterns=FILES,
            )
        except Exception as error:  # the package has many kinds, and all mean the same here
            raise RuntimeError(
                printable(
                    f"cannot get {self.config.model} from Hugging Face: "
                    f"{type(error).__name__}: {error}"
                )
            ) from None
        folder = Path(found)  # its name is the commit
        self.note(f"has {self.config.model}@{folder.name}")
        return folder, f"{self.config.model}@{folder.name[:12]}"


class _Server(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address: tuple[str, int], model: Timestral, name: str, note: Any) -> None:
        self.model, self.name, self.note = model, name, note
        self.one_at_a_time = threading.Lock()  # the model uses all cores for one forecast
        super().__init__(address, _Handler)

    def server_bind(self) -> None:
        TCPServer.server_bind(self)  # without the search for the name of this machine
        self.server_name, self.server_port = self.server_address[:2]  # type: ignore[assignment]

    def forecast(self, body: bytes) -> dict[str, Any]:
        """Raises `ValueError` for a request that is no use."""
        try:
            asked = json.loads(body)
            series, horizon = asked["series"], int(asked["horizon"])
            covariates, quantiles = asked["covariates"], asked["quantiles"]
            with self.one_at_a_time:
                values = self.model.forecast(series, horizon, covariates, quantiles)
        except (KeyError, TypeError, AttributeError, IndexError) as error:
            raise ValueError(
                f"the request is no forecast: {type(error).__name__} {error}"
            ) from None
        return {"quantiles": quantiles, "values": values, "model": self.name}


class _Handler(BaseHTTPRequestHandler):
    server: _Server

    def do_GET(self) -> None:
        if self.path == "/health":
            self._answer(200, {"model": self.server.name})
        else:
            self._answer(404, {"error": f"no such path {self.path}"})

    def do_POST(self) -> None:
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = -1
        if length < 0:  # read(-1) would wait until the caller hangs up
            self._answer(400, {"error": "Content-Length is not a length"})
        elif self.path != "/v1/forecast":
            self._answer(404, {"error": f"no such path {self.path}"})
        elif length > MAX_BODY:
            self._answer(413, {"error": f"more than {MAX_BODY} bytes"})
        else:
            try:
                answer = self.server.forecast(self.rfile.read(length))
            except ValueError as error:
                self._answer(400, {"error": str(error)})
            except Exception as error:
                self._failed(error)
            else:
                try:
                    self._answer(200, answer)
                except (TypeError, ValueError) as error:  # NaN from the model, for one
                    self._failed(error)

    def _failed(self, error: Exception) -> None:
        self.server.note(traceback.format_exc())
        self._answer(500, {"error": f"{type(error).__name__}: {error}"})

    def _answer(self, status: int, body: dict[str, Any]) -> None:
        data = json.dumps(body, allow_nan=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format: str, *args: Any) -> None:
        """No line per request."""
