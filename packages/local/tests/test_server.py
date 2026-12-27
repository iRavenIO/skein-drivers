"""`ModelServer`: its settings, and what it leaves to a runner (docs/local.md)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
from local_runners import EchoRunner, EchoServer
from skein.sdk.settings import settings_defs
from skein.testing import service_contract
from skein.testing.services import free_port

from skein_drivers_local import ModelServer

PORT = free_port()
Config: Any = EchoServer.Config


def made(**settings: Any) -> Any:
    server = EchoServer()
    server.config = Config(**{"runner": "echo", "model": "small", **settings})
    return server


# service_contract returns a test class; pytest collects it by its name.
TestModelServer = service_contract(lambda: made(port=PORT))


def test_the_runner_gives_the_contract_and_the_binding() -> None:
    server = made(port=PORT)
    assert server.contract == "skein.testing.services:Echo"
    assert server.port == PORT
    assert server.binding("10.0.0.7:80")["settings"] == {"base_url": "http://10.0.0.7:80"}


def test_a_server_has_one_runner() -> None:
    server = made()
    assert isinstance(server.runner, EchoRunner)
    assert server.runner is server.runner


@pytest.mark.parametrize("settings", [{"runner": "echo"}, {"source": "nowhere"}])
def test_the_runner_or_the_source_is_enough(settings: dict[str, str]) -> None:
    assert Config(model="small", **settings).chosen == "echo"


def test_the_defaults() -> None:
    config = Config(runner="echo", model="small")
    assert (config.port, config.bind) == (18080, "127.0.0.1")
    assert (config.revision, config.device, config.cache) == ("", "", None)
    assert config.env == []


def test_the_core_knows_which_setting_names_variables() -> None:
    assert [item.name for item in settings_defs(ModelServer.Config) if item.variables] == ["env"]


@pytest.mark.parametrize(
    ("bind", "reach"), [("127.0.0.1", "127.0.0.1"), ("0.0.0.0", "127.0.0.1"), ("10.1.2.3",) * 2]
)
def test_where_the_server_finds_itself(bind: str, reach: str) -> None:
    assert made(bind=bind).config.reach == reach


@pytest.mark.parametrize("name", ["max_token", "base_url"])
def test_a_setting_that_the_driver_does_not_take(name: str) -> None:
    with pytest.raises(ValueError, match=f"driver: EchoClient takes no {name} here"):
        made(port=free_port(), driver={name: "x"}).serve()


def test_the_cache_folder_may_start_at_home() -> None:
    assert made(cache_dir="~/models").config.cache == Path.home() / "models"


@pytest.mark.parametrize(
    ("settings", "message"),
    [
        ({}, "set runner: echo"),
        ({"runner": "vllm"}, "unknown runner 'vllm'; known: echo"),
        ({"source": "disk"}, "no runner takes models from 'disk'; known: nowhere"),
        ({"runner": "echo", "source": "disk"}, "the runner echo takes models from nowhere"),
        ({"runner": "echo", "port": 0}, "port is 0; use 1 to 65535"),
        ({"runner": "echo", "port": 70000}, "port is 70000"),
        ({"runner": "echo", "bind": "localhost"}, "bind is 'localhost'; give an address"),
        ({"runner": "echo", "cache_dir": "models"}, "cache_dir is 'models'; give a whole path"),
        ({"runner": "echo", "model": ""}, "model is empty"),
        ({"runner": "echo", "model": "unknown"}, "the runner echo has no model unknown"),
    ],
)
def test_wrong_settings(settings: dict[str, Any], message: str) -> None:
    with pytest.raises(ValueError) as error:
        Config(**{"model": "small", **settings})
    assert message in str(error.value)


def test_a_model_server_of_a_project_does_not_know_the_runners_of_a_test() -> None:
    config: Any = ModelServer.Config
    with pytest.raises(ValueError, match="unknown runner 'echo'"):
        config(runner="echo", model="small")
