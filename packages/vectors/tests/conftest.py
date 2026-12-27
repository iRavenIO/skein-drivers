from __future__ import annotations

import os
import sqlite3
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from skein.testing import driver_for_test

from skein_drivers_vectors import SqliteVectors


@pytest.fixture
def needs_vec1() -> None:
    """Fail where this Python's sqlite3 cannot load any extension, so that no check passes
    without these tests; `SKEIN_ALLOW_NO_VEC1=1` skips them (docs/vectors.md · Tests)."""
    if hasattr(sqlite3.Connection, "enable_load_extension"):
        return
    text = "the sqlite3 module of this Python cannot load extensions"
    if os.environ.get("SKEIN_ALLOW_NO_VEC1") == "1":
        pytest.skip(text)
    pytest.fail(f"{text}: use uv's own Python (docs/vectors.md), or set SKEIN_ALLOW_NO_VEC1=1")


@pytest.fixture
def make(needs_vec1: None, tmp_path: Path) -> Callable[..., SqliteVectors]:
    """A driver with its services set, as the core sets them before a capability runs."""

    def build(**settings: Any) -> SqliteVectors:
        return driver_for_test(SqliteVectors, root=tmp_path, settings=settings)

    return build
