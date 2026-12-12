"""Every package is at version 0.1.0 of interface 0, in its metadata and in its module."""

from __future__ import annotations

import importlib
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PACKAGES = {
    "files": "skein_drivers_files",
    "model": "skein_drivers_model",
    "search": "skein_drivers_search",
}


@pytest.mark.parametrize("folder", list(PACKAGES))
def test_the_version_and_the_interface_of_a_package(folder: str) -> None:
    project = tomllib.loads((ROOT / "packages" / folder / "pyproject.toml").read_text())["project"]
    module = importlib.import_module(PACKAGES[folder])
    assert project["version"] == module.__version__ == "0.1.0"
    assert module.SKEIN_INTERFACE == 0
    assert project["name"] == f"skein-drivers-{folder}"
    assert any(dep.startswith("skein>=0.2.1,<1") for dep in project["dependencies"])


def test_the_lock_file_has_the_three_packages_at_0_1_0() -> None:
    lock = tomllib.loads((ROOT / "uv.lock").read_text())["package"]
    found = {p["name"]: p["version"] for p in lock if p["name"].startswith("skein-drivers-")}
    assert found["skein-drivers-files"] == found["skein-drivers-model"] == "0.1.0"
    assert found["skein-drivers-search"] == "0.1.0"


def test_the_changelog_has_an_entry_for_each_package() -> None:
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    for name in ("skein-drivers-files", "skein-drivers-model", "skein-drivers-search"):
        assert f"{name} 0.1.0" in text
