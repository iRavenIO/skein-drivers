"""The flag of every operation, read from Snyk's description itself. A wrong flag makes the core
repeat a call that must not be repeated."""

import json
from pathlib import Path

from skein_drivers_openapi import flags
from skein_drivers_snyk import Snyk

FILE = Path(__file__).parents[1] / "vendor" / "openapi.json"
FLAG = {"get": "read_only", "head": "read_only", "put": "idempotent", "delete": "idempotent"}
RAW = {
    "api_get": "read_only",
    "api_head": "read_only",
    "api_download": "idempotent",
    "api_put": "idempotent",
    "api_delete": "idempotent",
    "api_post": "",
    "api_patch": "",
}


def test_the_flag_of_every_operation() -> None:
    described = {
        (method.upper(), path): FLAG.get(method, "")
        for path, item in json.loads(FILE.read_bytes())["paths"].items()
        for method in item
        if method in (*FLAG, "post", "patch")
    }
    found = flags(Snyk)
    assert {name: found.pop(name) for name in RAW} == RAW
    made = {(row["method"], row["path"]): found.pop(name) for name, row in Snyk.operations.items()}
    assert found == {}
    assert made == described
