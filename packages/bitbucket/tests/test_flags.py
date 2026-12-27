"""The flag of every operation, read from Atlassian's description itself. A wrong flag makes the
core repeat a call that must not be repeated."""

import functools
import json
from collections import Counter
from pathlib import Path

from skein_drivers_bitbucket import Bitbucket
from skein_drivers_openapi import flags

FILE = Path(__file__).parents[1] / "vendor" / "swagger.v3.json"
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
# The method promises that twice is the same as once, and the operation does not keep that.
UNSAFE = {
    ("PUT", "/addon"),  # installs the app again
    # A new name or key moves it, and the same request then makes a second one at the old place.
    ("PUT", "/repositories/{workspace}/{repo_slug}"),
    ("PUT", "/workspaces/{workspace}/projects/{project_key}"),
    ("PUT", "/snippets/{workspace}/{encoded_id}"),  # each one is a new revision
    # By name, not by id: a cache that was made in between goes too.
    ("DELETE", "/repositories/{workspace}/{repo_slug}/pipelines-config/caches"),
}


@functools.cache
def described() -> dict[tuple[str, str], str]:
    """The method and path of every operation of the description, with the flag it must have."""
    paths = json.loads(FILE.read_bytes())["paths"]
    return {
        (method.upper(), path): "" if (method.upper(), path) in UNSAFE else FLAG.get(method, "")
        for path, item in paths.items()
        for method in item
        if method in METHODS
    }


def test_the_flag_of_every_operation() -> None:
    found = flags(Bitbucket)
    assert {name: found.pop(name) for name in RAW} == RAW
    made = {
        (row["method"], row["path"]): found.pop(name) for name, row in Bitbucket.operations.items()
    }
    assert found == {}  # every capability is an operation or a raw call
    assert made == described()
    assert described().keys() >= UNSAFE


def test_how_many_have_each_flag() -> None:
    assert Counter(described().values()) == {"read_only": 158, "idempotent": 89, "": 51}
