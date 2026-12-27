"""The tests that need vec1 do not disappear in silence (docs/vectors.md · Tests)."""

from __future__ import annotations

import sqlite3

import pytest


@pytest.fixture(autouse=True)
def no_extensions(monkeypatch: pytest.MonkeyPatch) -> None:
    """A Python like the one from python.org for macOS: its `sqlite3` loads no extension."""
    monkeypatch.setattr(sqlite3, "Connection", object)


def test_a_python_without_extensions_fails_the_tests(
    request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("SKEIN_ALLOW_NO_VEC1", raising=False)
    with pytest.raises(pytest.fail.Exception, match="SKEIN_ALLOW_NO_VEC1=1"):
        request.getfixturevalue("needs_vec1")


def test_the_variable_allows_the_skip(
    request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("SKEIN_ALLOW_NO_VEC1", "1")
    with pytest.raises(pytest.skip.Exception, match="cannot load extensions"):
        request.getfixturevalue("needs_vec1")
