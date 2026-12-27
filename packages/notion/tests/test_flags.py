"""The flag of every operation, read from Notion's description itself. A wrong flag makes the
core repeat a call that must not be repeated."""

import functools
import json
from collections import Counter
from pathlib import Path

from skein_drivers_notion import Notion
from skein_drivers_openapi import flags

FILE = Path(__file__).parents[1] / "vendor" / "openapi.json"
FLAG = {"get": "read_only", "head": "read_only", "put": "idempotent", "delete": "idempotent"}
METHODS = (*FLAG, "post", "patch")
RAW = {
    "api_get": "read_only",
    "api_head": "read_only",
    "api_download": "idempotent",
    "api_put": "idempotent",
    "api_delete": "idempotent",
    "api_post": "",
    "api_patch": "",
}


@functools.cache
def described() -> dict[tuple[str, str], str]:
    """The method and path of every operation of the description, with the flag it must have."""
    paths = json.loads(FILE.read_bytes())["paths"]
    return {
        (method.upper(), path): FLAG.get(method, "")
        for path, item in paths.items()
        for method in item
        if method in METHODS and not path.startswith("/v1/oauth/")
    }


def test_the_flag_of_every_operation() -> None:
    found = flags(Notion)
    assert {name: found.pop(name) for name in RAW} == RAW
    made = {
        (row["method"], row["path"]): found.pop(name) for name, row in Notion.operations.items()
    }
    assert found == {}  # every capability is an operation or a raw call
    assert made == described()


def test_how_many_have_each_flag() -> None:
    assert Counter(described().values()) == {"read_only": 27, "idempotent": 5, "": 35}
