"""The contract suite over the fake, and that `generated.py` is what the generator writes."""

import json
import shutil
from collections import Counter
from pathlib import Path

from skein_drivers_jira import ScriptedJira
from skein_drivers_openapi.generate import main
from skein_drivers_openapi.testing import openapi_contract

PACKAGE = Path(__file__).parents[1]
GENERATED = Path("src", "skein_drivers_jira", "generated.py")

# openapi_contract returns a test class; pytest collects it by its name.
TestJira = openapi_contract(ScriptedJira)


def test_nobody_changed_the_output_by_hand(tmp_path: Path) -> None:
    shutil.copytree(PACKAGE / "vendor", tmp_path / "vendor")
    version = (PACKAGE / "vendor" / "VERSION").read_text(encoding="utf-8")
    file = version.partition("file: ")[2].splitlines()[0]
    command = [str(tmp_path / "vendor" / file), "--package", str(tmp_path), "--name", "jira"]
    assert main(command) == 0
    assert (tmp_path / GENERATED).read_bytes() == (PACKAGE / GENERATED).read_bytes()
    assert (tmp_path / "vendor" / "VERSION").read_text(encoding="utf-8") == version


def test_the_document_counts_the_operations() -> None:
    paths = json.loads((PACKAGE / "vendor" / "swagger-v3.v3.json").read_bytes())["paths"]
    operations = [operation for item in paths.values() for operation in item.values()]
    tags = Counter((operation.get("tags") or ["other"])[0] for operation in operations)
    text = (PACKAGE.parents[1] / "docs" / "jira.md").read_text(encoding="utf-8")
    assert f"{len(operations)} operations" in text
    for tag, count in tags.items():
        assert f"{tag} ({count})" in text
    old = sum(bool(operation.get("deprecated")) for operation in operations)
    assert f"{old} of them are deprecated" in text


def test_the_fake_answers_the_common_calls() -> None:
    jira = ScriptedJira()
    found = jira.search_and_reconsile_issues_using_jql("project = EX")
    assert [issue["key"] for issue in found["issues"]] == ["EX-1", "EX-2"]
    assert jira.create_issue({"fields": {}})["key"] == "EX-3"
