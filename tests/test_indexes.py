"""Each index names all that is in its folder, and nothing else."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# The first cell of a row of an index: a link.
ROW = re.compile(r"^\| \[[^\]]+\]\(([^)#]+)\) \|", re.MULTILINE)


def rows(folder: str) -> list[str]:
    return ROW.findall((ROOT / folder / "README.md").read_text(encoding="utf-8"))


def test_the_index_of_the_documents_names_every_document() -> None:
    documents = {p.name for p in (ROOT / "docs").glob("*.md")} - {"README.md"}
    listed = [link for link in rows("docs") if not link.endswith("/README.md")]
    assert sorted(listed) == sorted(documents)


def test_the_index_of_the_packages_names_every_package() -> None:
    packages = [f"{p.parent.name}/README.md" for p in (ROOT / "packages").glob("*/pyproject.toml")]
    assert sorted(rows("packages")) == sorted(packages)
