"""The vendored source, and what the driver says when vec1 cannot be used."""

from __future__ import annotations

import hashlib
import sqlite3
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_vectors import SqliteVectors
from skein_drivers_vectors import sqlite as module

VENDOR = Path(__file__).parent.parent / "vendor"


def test_the_vendored_files_are_the_pinned_ones() -> None:
    lines = (VENDOR / "VERSION").read_text(encoding="utf-8").splitlines()
    pinned = {line[66:]: line[:64] for line in lines if not line.startswith("#")}
    assert set(pinned) == {"vec1.c", "sqlite3.h", "sqlite3ext.h"}
    for name, digest in pinned.items():
        assert hashlib.sha256((VENDOR / name).read_bytes()).hexdigest() == digest


def test_the_license_is_the_public_domain() -> None:
    assert "disclaims copyright" in (VENDOR / "vec1.c").read_text(encoding="utf-8")[:300]
    assert "public domain" in (VENDOR / "LICENSE").read_text(encoding="utf-8")


class NoExtensions:
    """A connection of a Python whose sqlite3 was built without extensions."""


def message_of(connection: Any, path: str = "") -> str:
    with pytest.raises(DriverError) as error:
        module.load_extension(connection, path)
    assert (error.value.kind, error.value.retryable) == ("invalid_request", False)
    assert "a Python whose sqlite3 allows extensions" in error.value.message
    assert "extension_path" in error.value.message
    return error.value.message


def test_a_python_without_extensions() -> None:
    assert "cannot load extensions" in message_of(NoExtensions())


class Extensions:
    def enable_load_extension(self, on: bool) -> None: ...

    def execute(self, sql: str, params: Any) -> None:
        raise sqlite3.OperationalError("image not found")


def test_no_library(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(module, "library", lambda: None)
    assert "vec1 was not compiled" in message_of(Extensions())


def test_a_library_that_does_not_load() -> None:
    assert "cannot load /x/vec1.so: image not found" in message_of(Extensions(), "/x/vec1.so")


def test_the_capabilities_say_it_too(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(sqlite3, "connect", lambda *_, **__: Closing())
    driver = driver_for_test(SqliteVectors, root=tmp_path)
    with pytest.raises(DriverError, match="cannot load extensions"):
        driver.upsert("n.db", "notes", ["a"], [[1.0]])


class Closing:
    def close(self) -> None: ...


@pytest.mark.parametrize(
    ("settings", "message"),
    [
        ({"metric": "dot"}, "metric is one of cosine, l2, not 'dot'"),
        ({"index": "hnsw"}, "index is one of flat, ann"),
        ({"quantizer": "x"}, "quantizer is one of none, pq, opq, bq"),
        ({"overfetch": 0}, "overfetch is 1 or more"),
        ({"nbucket": 1}, "nbucket is 0 or 2 to 65536"),
        ({"codesize": 257}, "codesize is 0 to 256"),
        ({"nprobe": 0}, "nprobe is more than 0"),
    ],
)
def test_wrong_settings(settings: dict[str, Any], message: str, tmp_path: Path) -> None:
    with pytest.raises(Exception, match=message):
        driver_for_test(SqliteVectors, root=tmp_path, settings=settings)
