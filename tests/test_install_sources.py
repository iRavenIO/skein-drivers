"""The packages install from GitHub: no source may point outside this repository."""

from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
GITHUB = "https://github.com/iRavenIO/"


def _sources() -> dict[str, Any]:
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    sources: dict[str, Any] = data["tool"]["uv"]["sources"]
    return sources


def test_every_source_is_a_member_or_a_public_github_repository() -> None:
    # A path such as ../Core breaks `uv add "...@ git+https://github.com/...#subdirectory=..."`:
    # uv reads these sources from the clone, where ../Core does not exist.
    for name, source in _sources().items():
        if source.get("workspace") is True:
            continue
        assert set(source) <= {"git", "branch", "tag", "rev", "subdirectory"}, name
        assert source["git"].startswith(GITHUB), name


def test_the_core_comes_from_github() -> None:
    assert _sources()["skein-core"]["git"] == GITHUB + "Skein"
