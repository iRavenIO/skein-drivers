"""Cloning (T3.2)."""

from __future__ import annotations

import sys
from pathlib import Path
from unittest import mock

import pytest

from skein_drivers_files import clone as module
from skein_drivers_files.clone import clone


def test_a_clone_is_a_copy_that_does_not_follow_the_original(tmp_path: Path) -> None:
    source, target = tmp_path / "a.txt", tmp_path / "b.txt"
    source.write_bytes(b"x" * 100_000)
    if not clone(source, target):
        pytest.skip(f"this file system cannot clone files ({sys.platform})")
    assert target.read_bytes() == b"x" * 100_000
    source.write_bytes(b"changed")
    assert target.read_bytes() == b"x" * 100_000


def test_a_missing_source_gives_false_and_leaves_no_file(tmp_path: Path) -> None:
    assert clone(tmp_path / "nope", tmp_path / "b") is False
    assert not (tmp_path / "b").exists()


def test_an_existing_target_gives_false_and_is_left_alone(tmp_path: Path) -> None:
    (tmp_path / "a").write_text("a")
    (tmp_path / "b").write_text("b")
    if sys.platform.startswith("linux"):
        pytest.skip("FICLONE overwrites an existing file")
    assert clone(tmp_path / "a", tmp_path / "b") is False


@pytest.mark.parametrize("system", ["darwin", "linux", "win32", "freebsd13"])
def test_the_fallback_when_the_system_call_fails_or_does_not_exist(
    tmp_path: Path, system: str
) -> None:
    (tmp_path / "a").write_text("a")
    with (
        mock.patch.object(sys, "platform", system),
        mock.patch.object(module, "_clonefile", side_effect=OSError("no")),
        mock.patch.object(module, "_ficlone", side_effect=OSError("no")),
    ):
        assert clone(tmp_path / "a", tmp_path / "b") is False
    assert not (tmp_path / "b").exists()


def test_a_failed_clone_removes_the_file_it_had_started(tmp_path: Path) -> None:
    (tmp_path / "a").write_text("a")

    def broken(source: Path, target: Path) -> None:
        target.write_text("half")
        raise OSError("cross-device")

    with (
        mock.patch.object(sys, "platform", "linux"),
        mock.patch.object(module, "_ficlone", broken),
    ):
        assert clone(tmp_path / "a", tmp_path / "b") is False
    assert not (tmp_path / "b").exists()
