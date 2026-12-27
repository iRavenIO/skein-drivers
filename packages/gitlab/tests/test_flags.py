"""The flag of every operation, read from the description of GitLab itself. A wrong flag makes
the core repeat a call that must not be repeated."""

import functools
from collections import Counter
from pathlib import Path
from typing import Any

import yaml

from skein_drivers_gitlab import GitLab
from skein_drivers_openapi import flags

FILE = Path(__file__).parents[1] / "vendor" / "openapi_v3.yaml"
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

# Not safe to repeat, whatever the method says (docs/gitlab.md · Flags).
UNSAFE = {
    ("PUT", "/api/v4/projects/{id}/merge_requests/{merge_request_iid}/reset_approvals"),
    ("GET", "/api/v4/projects/{id}/merge_requests/{merge_request_iid}/merge_ref"),
    ("PUT", "/api/v4/projects/{id}/merge_requests/{merge_request_iid}/rebase"),
}


@functools.cache
def described() -> dict[tuple[str, str], str]:
    """The method and path of every operation of the description, with the flag it must have."""
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    paths: dict[str, dict[str, Any]] = yaml.load(FILE.read_bytes(), loader)["paths"]
    return {
        (method.upper(), path.replace("(-/)", "")): FLAG.get(method, "")
        for path, item in paths.items()
        for method in item
        if method in METHODS
    }


def test_the_flag_of_every_operation() -> None:
    found = flags(GitLab)
    assert {name: found.pop(name) for name in BY_HAND} == BY_HAND
    made = {
        (row["method"], row["path"]): found.pop(name) for name, row in GitLab.operations.items()
    }
    assert found == {}  # every capability is an operation or one of BY_HAND
    assert made == described() | dict.fromkeys(UNSAFE, "")


def test_how_many_have_each_flag() -> None:
    assert Counter(described().values()) == {"read_only": 886, "idempotent": 595, "": 492}
