"""The flag of every operation, read from the descriptions itself. A wrong flag makes the core
repeat a call that must not be repeated."""

import json
from pathlib import Path

from skein_drivers_azure_devops import AzureDevops
from skein_drivers_openapi import flags

VENDOR = Path(__file__).parents[1] / "vendor"
FILES = ("git.json", "workItemTracking.json", "pipelines.json")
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
    texts = [json.loads((VENDOR / file).read_text(encoding="utf-8-sig")) for file in FILES]
    described = {
        (method.upper(), path.partition("?")[0]): FLAG.get(method, "")
        for text in texts
        for path, item in [*text["paths"].items(), *text.get("x-ms-paths", {}).items()]
        for method in item
        if method in (*FLAG, "post", "patch")
    }
    found = flags(AzureDevops)
    assert {name: found.pop(name) for name in RAW} == RAW
    made = {
        (row["method"], row["path"]): found.pop(name)
        for name, row in AzureDevops.operations.items()
    }
    assert found == {}
    assert made == described
