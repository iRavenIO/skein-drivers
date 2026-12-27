"""The runner `transformers`, with a stand-in for the package `timestral` and a tiny model that is
made here (docs/local.md · Timestral)."""

from __future__ import annotations

import http.client
import json
import os
import shutil
import sys
import threading
import time
from collections.abc import Callable, Iterator
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from skein import Skein
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test, run_flow, service_contract
from skein.testing.services import free_port

from skein_drivers_forecast.local import LocalForecast
from skein_drivers_local import ModelServer
from skein_drivers_local.timestral import Timestral, between
from skein_drivers_local.transformers import MAX_BODY, TransformersRunner

HERE = Path(__file__).parent
PROJECT = HERE / "project"
HUB_MODEL = "mistralai/Timestral-5M"
COMMIT = "bdd20cfc15a3fea0e4cb5ccef37f8d3ca7aa335f"
Config: Any = ModelServer.Config


@pytest.fixture(autouse=True)
def stand_in(monkeypatch: pytest.MonkeyPatch) -> None:
    """`import timestral` finds the stand-in, also in the process of a service."""
    folder = str(HERE / "stand_ins")
    monkeypatch.syspath_prepend(folder)
    more = os.environ.get("PYTHONPATH")
    monkeypatch.setenv("PYTHONPATH", os.pathsep.join([folder, *([more] if more else [])]))
    monkeypatch.delitem(sys.modules, "timestral", raising=False)


@pytest.fixture
def tiny(tmp_path: Path) -> Path:
    return tiny_model(tmp_path)


def tiny_model(folder: Path) -> Path:
    model = folder / "timestral-tiny"
    model.mkdir()
    (model / "config.json").write_text(
        json.dumps({"quantile_knots": [0.01, 0.1, 0.5, 0.9, 0.99], "drift": 10.0})
    )
    return model


def service(model: Path | str, **settings: Any) -> Any:
    server = ModelServer()
    server.config = Config(**{"runner": "transformers", "model": str(model), **settings})
    return server


# ---- as a service of a run -------------------------------------------------------------------

PORT = free_port()


class TestTimestral(
    service_contract(lambda: service(TestTimestral.model, port=PORT))  # type: ignore[misc]
):
    model: Path

    @pytest.fixture(autouse=True)
    def _model(self, tiny: Path) -> None:
        type(self).model = tiny


def test_a_flow_forecasts(tiny: Path) -> None:
    result = run_flow(
        PROJECT / "flows" / "predict.skein",
        {"sales": [1.0, 2.0, 3.0]},
        settings={
            "services.trend.port": free_port(),
            "services.trend.model": str(tiny),
            "services.trend.revision": "",
        },
        root=PROJECT,
    )
    assert result.status == "passed", result.explain()
    assert result.outputs("next") == {"middle": [13.5, 23.5], "model": "timestral-tiny"}


HUB = '''"""A stand-in for `huggingface_hub`, for the process of a service."""

import os
from pathlib import Path

HERE = Path(__file__).parent


def snapshot_download(name, **given):
    token = os.environ.get("HF_TOKEN", "")
    print("the token is", token)
    (HERE / "asked.txt").write_text(f"{token[::-1]} {os.environ.get('HTTPS_PROXY')}")
    return (HERE / "model.txt").read_text()
'''


def test_a_token_and_a_proxy_reach_the_download(
    tiny: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    modules = tmp_path / "modules"
    modules.mkdir()
    (modules / "huggingface_hub.py").write_text(HUB)
    (modules / "model.txt").write_text(str(tiny))
    monkeypatch.syspath_prepend(str(modules))
    monkeypatch.setenv("PYTHONPATH", f"{modules}{os.pathsep}{os.environ['PYTHONPATH']}")
    monkeypatch.setenv("HF_TOKEN", "swordfish-2")
    monkeypatch.setenv("HTTPS_PROXY", "http://proxy.example:3128")
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root)
    run = Skein(
        root,
        settings={
            "services.trend.port": free_port(),
            "services.trend.env": ["HF_TOKEN:secret", "HTTPS_PROXY"],
        },
    ).run(root / "flows" / "predict.skein", {"sales": [1.0, 2.0, 3.0]})
    assert run.status == "passed", (run.problems, run.explain())
    # The stand-in turns the token around, so that the test can look for the token itself.
    asked = (modules / "asked.txt").read_text()
    assert asked == "2-hsifdrows http://proxy.example:3128"
    held = [
        path for path in root.rglob("*") if path.is_file() and b"swordfish-2" in path.read_bytes()
    ]
    assert held == []


def test_a_fake_from_a_file_has_the_contract_forecast(tmp_path: Path) -> None:
    """The contract of the service follows from its settings, and the core asks for it."""
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root)
    script = HERE.parent.parent / "forecast" / "fixtures" / "forecast.yaml"
    run = Skein(root, drivers={"trend": f"fake:{script}"}).run(
        root / "flows" / "predict.skein", {"sales": [1.0, 2.0, 3.0]}
    )
    assert run.status == "passed", (run.problems, run.explain())
    assert run.outputs("next") == {"middle": [4.0, 5.0], "model": "fake"}
    assert not list(root.rglob("service.json"))  # no service started


# ---- the server ------------------------------------------------------------------------------


class Served:
    def __init__(self, runner: TransformersRunner) -> None:
        self.runner = runner
        self.error: Exception | None = None
        self.thread = threading.Thread(target=self._serve, daemon=True)
        self.thread.start()

    def _serve(self) -> None:
        try:
            self.runner.serve()
        except Exception as error:
            self.error = error

    def until_ready(self) -> TransformersRunner:
        until = time.monotonic() + 20
        while not self.runner.ready():
            assert self.error is None, self.error
            assert time.monotonic() < until, "not ready after 20 s"
            time.sleep(0.02)
        return self.runner

    def until_failed(self) -> str:
        self.thread.join(20)
        assert self.error is not None
        return str(self.error)


Serve = Callable[..., Served]


@pytest.fixture
def serve(tiny: Path) -> Iterator[Serve]:
    made: list[Served] = []

    def start(**settings: Any) -> Served:
        given = {"model": tiny, "port": free_port(), **settings}
        made.append(Served(service(**given).runner))
        return made[-1]

    yield start
    for one in made:
        one.runner.stop()
        one.thread.join(20)
        assert not one.thread.is_alive()


def driver(runner: TransformersRunner, folder: Path) -> LocalForecast:
    binding = runner.binding(f"127.0.0.1:{runner.config.port}")
    assert binding["use"] == "skein_drivers_forecast.local:LocalForecast"
    return driver_for_test(LocalForecast, root=folder, settings=binding["settings"])


def test_a_forecast(serve: Serve, tmp_path: Path, capfd: Any) -> None:
    result = driver(serve().until_ready(), tmp_path).forecast([1, 2, 3], 2)
    assert result.quantiles == {0.1: [13.1, 23.1], 0.5: [13.5, 23.5], 0.9: [13.9, 23.9]}
    assert result.model == "timestral-tiny"
    assert "loads timestral-tiny" in capfd.readouterr().out


def test_several_series_and_covariates(serve: Serve, tmp_path: Path) -> None:
    result = driver(serve().until_ready(), tmp_path).forecast(
        {"sales": [1.0, 2.0], "visits": [5.0, 100.0]},
        1,
        covariates={"price": [7.0, 1000.0], "holiday": [0.0, 0.0, 10000.0]},
        quantiles=(0.5,),
    )
    assert result.quantiles == {0.5: [2.0 + 100 + 1000 + 10000 + 10 + 0.5]}


def test_a_quantile_between_two_of_the_model(serve: Serve, tmp_path: Path) -> None:
    result = driver(serve().until_ready(), tmp_path).forecast([0.0], 1, quantiles=(0.2, 0.75))
    assert result.quantiles[0.2] == pytest.approx([10.2])
    assert result.quantiles[0.75] == pytest.approx([10.75])


def test_between() -> None:
    assert between((0.1, 0.5), [1.0, 3.0], 0.1) == 1.0
    assert between((0.1, 0.5), [1.0, 3.0], 0.5) == 3.0
    assert between((0.1, 0.5), [1.0, 3.0], 0.2) == pytest.approx(1.5)


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ({"quantiles": (0.001, 0.5)}, "the quantile 0.001: this model gives 0.01 to 0.99"),
        ({"series": [1.0, 1e300]}, "1e+300 is too large for this model"),
        ({"series": [1.0], "covariates": {"price": [-1e300]}}, "too large for this model"),
    ],
)
def test_what_the_model_cannot_do(
    serve: Serve, tmp_path: Path, change: dict[str, Any], message: str
) -> None:
    with pytest.raises(DriverError) as error:
        driver(serve().until_ready(), tmp_path).forecast(
            **{"series": [1.0, 2.0], "horizon": 1, **change}
        )
    assert error.value.kind == "invalid_request" and message in error.value.message


def ask(runner: TransformersRunner, method: str, path: str, body: Any, **headers: str) -> Any:
    connection = http.client.HTTPConnection("127.0.0.1", runner.config.port, timeout=10)
    connection.request(method, path, body, headers)
    answer = connection.getresponse()
    return answer.status, json.loads(answer.read())


def test_requests_that_are_no_forecast(serve: Serve) -> None:
    runner = serve().until_ready()
    good = {"series": [1.0], "horizon": 1, "covariates": {}, "quantiles": [0.5]}
    assert ask(runner, "POST", "/v1/forecast", json.dumps(good))[0] == 200
    for bad in ("{", "[]", "{}", json.dumps({**good, "horizon": "x"}), '{"series": NaN}'):
        status, body = ask(runner, "POST", "/v1/forecast", bad)
        assert status == 400 and body["error"], bad
    assert ask(runner, "GET", "/", None)[0] == 404
    assert ask(runner, "POST", "/other", "{}")[0] == 404
    large = {"Content-Length": str(MAX_BODY + 1)}
    assert ask(runner, "POST", "/v1/forecast", None, **large)[0] == 413
    assert ask(runner, "GET", "/health", None) == (200, {"model": "timestral-tiny"})


def test_a_model_that_fails_is_an_error_of_the_server(
    serve: Serve, monkeypatch: pytest.MonkeyPatch, capfd: Any
) -> None:
    runner = serve().until_ready()

    def fail(*given: Any) -> Any:
        raise RuntimeError("out of memory")

    monkeypatch.setattr(Timestral, "forecast", fail)
    good = {"series": [1.0], "horizon": 1, "covariates": {}, "quantiles": [0.5]}
    status, body = ask(runner, "POST", "/v1/forecast", json.dumps(good))
    assert (status, body) == (500, {"error": "RuntimeError: out of memory"})
    assert "out of memory" in capfd.readouterr().out


def test_a_port_that_is_taken(serve: Serve) -> None:
    port = serve().until_ready().config.port
    assert f"port {port} is in use" in serve(port=port).until_failed()


# ---- the model -------------------------------------------------------------------------------


@pytest.fixture
def hub(tiny: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> list[dict[str, Any]]:
    """A stand-in for `huggingface_hub`: a download gives a folder named after the commit."""
    calls: list[dict[str, Any]] = []
    snapshot = tmp_path / "snapshots" / COMMIT
    snapshot.parent.mkdir()
    snapshot.symlink_to(tiny)

    def snapshot_download(name: str, **given: Any) -> str:
        calls.append({"name": name, **given})
        if name != HUB_MODEL:
            raise OSError(f"404 Client Error: {name}")
        return str(snapshot)

    module = SimpleNamespace(snapshot_download=snapshot_download)
    monkeypatch.setitem(sys.modules, "huggingface_hub", module)
    return calls


def test_a_model_comes_from_hugging_face_at_its_revision(
    serve: Serve, hub: list[dict[str, Any]], tmp_path: Path, capfd: Any
) -> None:
    served = serve(model=HUB_MODEL, revision=COMMIT, cache_dir=str(tmp_path / "models"))
    result = driver(served.until_ready(), tmp_path).forecast([1.0], 1)
    assert hub == [
        {
            "name": HUB_MODEL,
            "revision": COMMIT,
            "cache_dir": tmp_path / "models",
            "allow_patterns": ["config.json", "model.safetensors"],
        }
    ]
    assert result.model == f"{HUB_MODEL}@{COMMIT[:12]}"
    assert f"{HUB_MODEL}@{COMMIT}" in capfd.readouterr().out


def test_without_a_revision_the_log_and_the_answer_name_it(
    serve: Serve, hub: list[dict[str, Any]], tmp_path: Path
) -> None:
    result = driver(serve(model=HUB_MODEL).until_ready(), tmp_path).forecast([1.0], 1)
    assert hub[0]["revision"] is None and hub[0]["cache_dir"] is None
    assert result.model == f"{HUB_MODEL}@{COMMIT[:12]}"


def test_a_model_that_is_not_there(serve: Serve, hub: list[dict[str, Any]]) -> None:
    said = serve(model="mistralai/Timestral-1M").until_failed()
    assert "cannot get mistralai/Timestral-1M from Hugging Face" in said and "404" in said


def test_without_the_packages_it_says_what_to_install(
    serve: Serve, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setitem(sys.modules, "timestral", None)
    said = serve().until_failed()
    assert "skein-drivers-local[transformers]" in said
    assert "timestral @ git+https://github.com/mistralai/timestral@" in said


def test_a_device(serve: Serve) -> None:
    serve(device="cuda").until_ready()
    assert "Expected one of cpu, cuda device type: tpu" in serve(device="tpu").until_failed()


# ---- the settings ----------------------------------------------------------------------------


def test_the_binding() -> None:
    made = service(HUB_MODEL, driver={"timeout_s": 30.0})
    assert made.contract == "forecast"
    assert made.binding("10.0.0.7:18080") == {
        "use": "skein_drivers_forecast.local:LocalForecast",
        "settings": {"base_url": "http://10.0.0.7:18080", "timeout_s": 30.0},
    }


def test_the_source_is_enough() -> None:
    assert Config(source="huggingface", model=HUB_MODEL).chosen == "transformers"


@pytest.mark.parametrize(
    ("settings", "message"),
    [
        ({"model": "google/some-model"}, "the runner transformers knows Timestral models only"),
        ({"model": "/models/timestral-5m", "revision": "main"}, "a folder has no revision"),
        ({"ollama_host": "10.0.0.7"}, "ollama_host is for the runner ollama"),
    ],
)
def test_wrong_settings(settings: dict[str, Any], message: str) -> None:
    with pytest.raises(ValueError) as error:
        Config(**{"runner": "transformers", "model": HUB_MODEL, **settings})
    assert message in str(error.value)
