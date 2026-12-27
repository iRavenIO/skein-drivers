"""What a driver refuses as the answer of `api_get`, `api_download` does not save.

The drivers are found: every one that reads answers its own way, through `_send` or `_data`."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_openapi import OpenApiDriver

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "packages" / "openapi" / "tests"))

from pets import Asked, Reply, service  # noqa: E402


def _overriding() -> dict[str, type[OpenApiDriver]]:
    found = {}
    for module in sorted(ROOT.glob("packages/*/src/skein_drivers_*/driver.py")):
        folder = module.parents[2].name
        for value in vars(importlib.import_module(f"{module.parent.name}.driver")).values():
            if (
                isinstance(value, type)
                and issubclass(value, OpenApiDriver)
                and value.__module__.startswith(module.parent.name)
                and {"_send", "_data"} & set(vars(value))
                and hasattr(value, "api_get")
            ):
                found[folder] = value
    return found


DRIVERS = _overriding()
SETTINGS: dict[str, dict[str, Any]] = {
    "jenkins": {"user": "mia"},
    "nexus": {"user": "mia"},
    "oci": {"user": "mia"},
}
PATHS = {"oci": "/v2/_catalog", "telegram": "getMe", "slack": "/pins.list", "jenkins": "/api/json"}
PAGE = "<!DOCTYPE html><html><body>Sign in</body></html>"
HTML = {"Content-Type": "text/html; charset=utf-8"}
# These say of a web page that the sign-in of a proxy answered.
REFUSE_PAGES = ("argo_cd", "argo_workflows", "snyk")


def test_the_drivers_are_found() -> None:
    assert {*REFUSE_PAGES, "azure_devops", "slack", "telegram"} <= set(DRIVERS)


def make(folder: str, root: Path, url: str) -> Any:
    name = f"SKEIN_DRIVERS__{folder.replace('_', '').upper()}__TOKEN"
    other = f"SKEIN_DRIVERS__{folder.upper()}__TOKEN"
    token = "123456:token-of-the-test-0123456789"
    return driver_for_test(
        DRIVERS[folder],
        root=root,
        settings={"base_url": url, **SETTINGS.get(folder, {})},
        environ={name: token, other: token},
    )


def kind_of_error(call: Any) -> str:
    try:
        call()
    except DriverError as error:
        return str(error.kind)
    return ""


def both(folder: str, root: Path, answer: Any, path: str = "") -> tuple[str, str]:
    path = path or PATHS.get(folder, "/things")
    with service(answer) as web:
        api = make(folder, root, web.url)
        read = kind_of_error(lambda: api.api_get(path))
        saved = kind_of_error(lambda: api.api_download(path, "out"))
    return read, saved


@pytest.mark.parametrize("folder", sorted(DRIVERS))
def test_a_web_page_is_saved_only_where_api_get_takes_it(folder: str, tmp_path: Path) -> None:
    read, saved = both(folder, tmp_path, lambda asked: Reply(200, PAGE, HTML))
    assert saved == read
    assert (tmp_path / "out").exists() == (not read)
    if folder in REFUSE_PAGES:
        assert read == "auth"


def test_azure_devops_status_203_is_no_file(tmp_path: Path) -> None:
    answer = lambda asked: Reply(203, PAGE, HTML)  # noqa: E731
    assert both("azure_devops", tmp_path, answer) == ("auth", "auth")
    assert not (tmp_path / "out").exists()


def test_azure_devops_a_moved_page_is_no_file(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path == "/signin":
            return Reply(200, PAGE, HTML)
        return Reply(302, "", {"Location": "/signin"})

    assert both("azure_devops", tmp_path, answer) == ("auth", "auth")
    assert not (tmp_path / "out").exists()
