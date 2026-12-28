"""`scripts/versions.py`: a package that changed since the last tag needs a new version."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from versions import forgotten  # noqa: E402

PROJECT = '[project]\nname = "skein-drivers-a"\nversion = "0.1.0"\ndependencies = []\n'


def git(root: Path, *arguments: str) -> None:
    who = ["-c", "user.name=t", "-c", "user.email=t@t.invalid", "-c", "core.hooksPath=/dev/null"]
    subprocess.run(["git", *who, *arguments], cwd=root, check=True, capture_output=True)


@pytest.fixture
def root(tmp_path: Path) -> Path:
    for path, text in {"src/a.py": "A = 1\n", "tests/test_a.py": "", "README.md": "a\n"}.items():
        file = tmp_path / "packages" / "a" / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")
    (tmp_path / "packages/a/pyproject.toml").write_text(PROJECT, encoding="utf-8")
    git(tmp_path, "init", "-q")
    git(tmp_path, "add", ".")
    git(tmp_path, "commit", "-qm", "one")
    git(tmp_path, "tag", "0.1.0")
    return tmp_path


def write(root: Path, path: str, text: str) -> None:
    (root / "packages" / "a" / path).write_text(text, encoding="utf-8")


def test_nothing_changed(root: Path) -> None:
    assert forgotten(root) == []


@pytest.mark.parametrize("path", ["src/a.py", "src/new.py"])
@pytest.mark.parametrize("committed", [False, True])
def test_a_changed_package_needs_a_new_version(root: Path, path: str, committed: bool) -> None:
    write(root, path, "A = 2\n")
    if committed:
        git(root, "add", ".")
        git(root, "commit", "-qm", "two")
    (problem,) = forgotten(root)
    assert problem.startswith("packages/a changed since 0.1.0 and still has the version 0.1.0. ")
    write(root, "pyproject.toml", PROJECT.replace("0.1.0", "0.1.1"))
    assert forgotten(root) == []


def test_another_dependency_is_a_change(root: Path) -> None:
    write(root, "pyproject.toml", PROJECT.replace("[]", '["skein-core>=1"]'))
    assert len(forgotten(root)) == 1


def test_tests_and_pages_do_not_count(root: Path) -> None:
    write(root, "tests/test_a.py", "A = 2\n")
    write(root, "README.md", "b\n")
    assert forgotten(root) == []


def test_a_new_package_has_no_version_before(root: Path) -> None:
    new = root / "packages" / "b"
    (new / "src").mkdir(parents=True)
    (new / "src/b.py").write_text("", encoding="utf-8")
    (new / "pyproject.toml").write_text(PROJECT, encoding="utf-8")
    assert forgotten(root) == []


def test_without_a_tag_it_says_what_to_do(root: Path) -> None:
    git(root, "tag", "-d", "0.1.0")
    with pytest.raises(ValueError, match="git fetch --tags"):
        forgotten(root)
