"""The flag of every operation, read from the description of GitHub itself. A wrong flag makes
the core repeat a call that must not be repeated."""

import json
from collections import Counter
from pathlib import Path
from typing import Any

from skein_drivers_github import GitHub
from skein_drivers_openapi import flags

VENDOR = Path(__file__).parents[1] / "vendor"
FLAG = {"get": "read_only", "head": "read_only", "put": "idempotent", "delete": "idempotent"}
METHODS = (*FLAG, "post", "patch")
BY_HAND = {
    "api_get": "read_only",
    "api_head": "read_only",
    "api_download": "idempotent",
    "api_put": "idempotent",
    "api_delete": "idempotent",
    "api_post": "",
    "api_patch": "",
    "graphql": "",
    "graphql_read": "read_only",
}

# Not safe to repeat, whatever the method says (docs/github.md · Flags).
UNSAFE = {
    ("GET", "/repos/{owner}/{repo}/dependency-graph/sbom/generate-report"),
    ("PUT", "/notifications"),
    ("PUT", "/repos/{owner}/{repo}/notifications"),
    ("PUT", "/repos/{owner}/{repo}/import"),
    ("PUT", "/repos/{owner}/{repo}/pulls/{pull_number}/update-branch"),
}


def described() -> dict[tuple[str, str], str]:
    """The method and path of every operation of the description, with the flag it must have."""
    (file,) = VENDOR.glob("*.json")
    paths: dict[str, dict[str, Any]] = json.loads(file.read_text(encoding="utf-8"))["paths"]
    return {
        (method.upper(), path): FLAG.get(method, "")
        for path, item in paths.items()
        for method in item
        if method in METHODS
    }


def test_the_flag_of_every_operation() -> None:
    found = flags(GitHub)
    assert {name: found.pop(name) for name in BY_HAND} == BY_HAND
    made = {
        (row["method"], row["path"]): found.pop(name) for name, row in GitHub.operations.items()
    }
    assert found == {}  # every capability is an operation or one of BY_HAND
    assert made == described() | dict.fromkeys(UNSAFE, "")


def test_how_many_have_each_flag() -> None:
    assert Counter(described().values()) == {"read_only": 675, "idempotent": 344, "": 288}
