"""Whether every package that changed since the last tag has a new version.

    uv run python scripts/versions.py

A package counts as changed when its source or its `pyproject.toml` is another one. Tests and pages
do not count. It needs git, and the tags.
"""

from __future__ import annotations

import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git(root: Path, *arguments: str) -> str:
    run = subprocess.run(["git", *arguments], cwd=root, capture_output=True, text=True)
    if run.returncode:
        raise ValueError(f"git {arguments[0]}: {run.stderr.strip()}")
    return run.stdout


def forgotten(root: Path) -> list[str]:
    """One line for each package that changed since the last tag and has the version of then."""
    try:
        tag = git(root, "describe", "--tags", "--abbrev=0").strip()
    except ValueError as error:
        raise ValueError(
            f"there is no last tag to compare with: git fetch --tags ({error})"
        ) from None
    problems = []
    for project in sorted(root.glob("packages/*/pyproject.toml")):
        folder = project.parent.relative_to(root).as_posix()
        file = f"{folder}/pyproject.toml"
        # Also what is not committed yet, and files that git does not know yet.
        changed = git(root, "diff", "--name-only", tag, "--", f"{folder}/src", file)
        changed += git(root, "ls-files", "--others", "--exclude-standard", "--", f"{folder}/src")
        if not changed or not git(root, "ls-tree", tag, "--", file):
            continue
        version = tomllib.loads(project.read_text(encoding="utf-8"))["project"]["version"]
        if version == tomllib.loads(git(root, "show", f"{tag}:{file}"))["project"]["version"]:
            problems.append(
                f"{folder} changed since {tag} and still has the version {version}. Give it a new "
                "one in pyproject.toml, in __init__.py and in tests/test_versions.py, run "
                "`uv lock`, and write in CHANGELOG.md what changed."
            )
    return problems


if __name__ == "__main__":
    try:
        found = forgotten(ROOT)
    except ValueError as error:
        found = [str(error)]
    print("\n".join(found) or "every package that changed has a new version")
    sys.exit(bool(found))
