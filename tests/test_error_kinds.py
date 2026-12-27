"""Every `DriverError` a package raises says its kind (core docs/08 · Errors)."""

from __future__ import annotations

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_every_driver_error_names_its_kind() -> None:
    without = []
    sources = [*ROOT.glob("packages/*/src/**/*.py"), *ROOT.glob("templates/*/src/**/*.py")]
    assert sources
    for path in sources:
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if not isinstance(node, ast.Call):
                continue
            name = node.func.id if isinstance(node.func, ast.Name) else ""
            if name == "DriverError" and "kind" not in {k.arg for k in node.keywords}:
                without.append(f"{path.relative_to(ROOT)}:{node.lineno}")
    assert without == []
