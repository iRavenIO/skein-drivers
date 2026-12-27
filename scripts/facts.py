"""Cut an OpenAPI description to the facts that a driver is made from.

    uv run python scripts/facts.py <description> <out>

For a description whose licence does not let a copy stand here. What stays: the paths, methods,
names, titles of the operations, parameters and the types of what is sent and answered. What goes:
every description, example and note, so no text of the service stands in this repository."""

import json
import sys
from pathlib import Path
from typing import Any

import yaml

PROSE = {"description", "example", "examples", "externalDocs", "termsOfService", "contact"}
NAMES = {
    "properties",
    "patternProperties",
    "paths",
    "schemas",
    "parameters",
    "responses",
    "requestBodies",
    "headers",
    "securitySchemes",
    "callbacks",
    "links",
    "mapping",
}


def facts(node: Any, names: bool = False) -> Any:
    """`names` says that the keys of this node are names of the API, not words of OpenAPI."""
    if isinstance(node, list):
        return [facts(item) for item in node]
    if not isinstance(node, dict):
        return node
    kept = {
        key: facts(value, not names and key in NAMES and isinstance(value, dict))
        for key, value in node.items()
        if names or not (key in PROSE or str(key).startswith("x-"))
    }
    return kept


def main() -> int:
    source, out = map(Path, sys.argv[1:])
    text = source.read_text(encoding="utf-8")
    described = json.loads(text) if source.suffix == ".json" else yaml.safe_load(text)
    kept = facts(described)
    kept["info"] = {key: described["info"][key] for key in ("title", "version")}
    kept.pop("tags", None)
    if out.suffix == ".json":
        text = json.dumps(kept, indent=1, ensure_ascii=False) + "\n"
    else:
        text = yaml.safe_dump(kept, sort_keys=False, allow_unicode=True, width=100)
    out.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
