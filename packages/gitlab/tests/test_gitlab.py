"""The contract suite over the fake, and that `generated.py` is what the generator writes."""

import shutil
from collections import Counter
from pathlib import Path

import yaml

from skein_drivers_gitlab import ScriptedGitLab
from skein_drivers_openapi.generate import main
from skein_drivers_openapi.testing import openapi_contract

PACKAGE = Path(__file__).parents[1]
GENERATED = Path("src", "skein_drivers_gitlab", "generated.py")

# openapi_contract returns a test class; pytest collects it by its name.
TestGitLab = openapi_contract(ScriptedGitLab)


def test_nobody_changed_the_output_by_hand(tmp_path: Path) -> None:
    shutil.copytree(PACKAGE / "vendor", tmp_path / "vendor")
    version = (PACKAGE / "vendor" / "VERSION").read_text(encoding="utf-8")
    file = version.partition("file: ")[2].splitlines()[0]
    command = [str(tmp_path / "vendor" / file), "--package", str(tmp_path), "--name", "gitlab"]
    assert main(command) == 0
    assert (tmp_path / GENERATED).read_bytes() == (PACKAGE / GENERATED).read_bytes()
    assert (tmp_path / "vendor" / "VERSION").read_text(encoding="utf-8") == version


def test_the_fake_knows_the_project_of_its_merge_request() -> None:
    fake = ScriptedGitLab()
    project = fake.get_projects_by_id("my-group/my-project")
    request = fake.post_projects_merge_requests("my-group/my-project", {})
    assert project["id"] == request["project_id"]
    assert project["path_with_namespace"] == "my-group/my-project"
    assert project["default_branch"] == request["target_branch"]
    assert request["web_url"].startswith(project["web_url"] + "/")


def test_the_document_counts_the_operations() -> None:
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    paths = yaml.load((PACKAGE / "vendor" / "openapi_v3.yaml").read_bytes(), loader)["paths"]
    tags = Counter(operation["tags"][0] for item in paths.values() for operation in item.values())
    text = (PACKAGE.parents[1] / "docs" / "gitlab.md").read_text(encoding="utf-8")
    assert f"{sum(tags.values())} operations" in text
    for tag, count in tags.items():
        assert f"{tag} ({count})" in text
