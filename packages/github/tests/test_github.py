"""The contract suite over the fake, and that `generated.py` is what the generator writes."""

import json
import shutil
from collections import Counter
from pathlib import Path

from skein_drivers_github import ScriptedGitHub
from skein_drivers_openapi.generate import main
from skein_drivers_openapi.testing import openapi_contract

PACKAGE = Path(__file__).parents[1]
GENERATED = Path("src", "skein_drivers_github", "generated.py")

# openapi_contract returns a test class; pytest collects it by its name.
TestGitHub = openapi_contract(ScriptedGitHub)


def test_nobody_changed_the_output_by_hand(tmp_path: Path) -> None:
    shutil.copytree(PACKAGE / "vendor", tmp_path / "vendor")
    version = (PACKAGE / "vendor" / "VERSION").read_text(encoding="utf-8")
    file = version.partition("file: ")[2].splitlines()[0]
    command = [str(tmp_path / "vendor" / file), "--package", str(tmp_path), "--name", "github"]
    assert main(command) == 0
    assert (tmp_path / GENERATED).read_bytes() == (PACKAGE / GENERATED).read_bytes()
    assert (tmp_path / "vendor" / "VERSION").read_text(encoding="utf-8") == version


def test_the_fake_knows_the_repository_of_its_pull_request() -> None:
    fake = ScriptedGitHub()
    repository = fake.repos_get("octocat", "Hello-World")
    request = fake.pulls_create("octocat", "Hello-World", {})
    assert isinstance(repository["id"], int)
    assert repository["full_name"] == "octocat/Hello-World"
    assert repository["default_branch"] == request["base"]["ref"]
    assert request["html_url"].startswith(repository["html_url"] + "/")


def test_the_document_counts_the_operations() -> None:
    (file,) = (PACKAGE / "vendor").glob("*.json")
    paths = json.loads(file.read_text(encoding="utf-8"))["paths"]
    tags = Counter(operation["tags"][0] for item in paths.values() for operation in item.values())
    text = (PACKAGE.parents[1] / "docs" / "github.md").read_text(encoding="utf-8")
    assert f"{sum(tags.values())} operations" in text
    for tag, count in tags.items():
        assert f"| `{tag}` | {count} |" in text
