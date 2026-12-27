"""Run a suite of a contract over a wrong implementation, and say which of its tests fail."""

from __future__ import annotations

import inspect
from typing import Any

import pytest


def caught(suite: type, make: Any) -> set[str]:
    """The tests that fail. `make` gives a new fixture value for each. Tests with more
    arguments, and slow ones, are left out."""
    found = set()
    for name, test in vars(suite).items():
        if not name.startswith("test_") or "million" in name:
            continue
        if len(inspect.signature(test).parameters) != 2:
            continue
        try:
            test(suite(), make())
        except pytest.skip.Exception:
            pass
        except (Exception, pytest.fail.Exception):
            found.add(name)
    return found
