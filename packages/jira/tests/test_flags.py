"""The flag of every operation, read from Atlassian's description itself. A wrong flag makes the
core repeat a call that must not be repeated."""

import functools
import json
from collections import Counter
from pathlib import Path

from skein_drivers_jira import Jira
from skein_drivers_openapi import flags

FILE = Path(__file__).parents[1] / "vendor" / "swagger-v3.v3.json"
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
}

# Not safe to repeat, whatever the method says (docs/jira.md · Flags).
UNSAFE = {
    ("PUT", "/rest/api/3/issue/{issueIdOrKey}"),
}


@functools.cache
def described() -> dict[tuple[str, str], str]:
    """The method and path of every operation of the description, with the flag it must have."""
    paths = json.loads(FILE.read_bytes())["paths"]
    return {
        (method.upper(), path): FLAG.get(method, "")
        for path, item in paths.items()
        for method in item
        if method in METHODS
    }


def test_the_flag_of_every_operation() -> None:
    found = flags(Jira)
    assert {name: found.pop(name) for name in BY_HAND} == BY_HAND
    made = {(row["method"], row["path"]): found.pop(name) for name, row in Jira.operations.items()}
    assert found == {}  # every capability is an operation or one of BY_HAND
    assert made == described() | dict.fromkeys(UNSAFE, "")


def test_how_many_have_each_flag() -> None:
    assert Counter(described().values()) == {"read_only": 281, "idempotent": 209, "": 142}
