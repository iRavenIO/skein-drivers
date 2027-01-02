"""Every package is at its version and at interface 1, in its metadata and in its module, and asks
for what it needs of the core and of the other packages."""

from __future__ import annotations

import ast
import importlib
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PACKAGES = {
    "agent": "skein_drivers_agent",
    "files": "skein_drivers_files",
    "model": "skein_drivers_model",
    "search": "skein_drivers_search",
    "s3": "skein_drivers_s3",
    "vectors": "skein_drivers_vectors",
    "forecast": "skein_drivers_forecast",
    "decide": "skein_drivers_decide",
    "openapi": "skein_drivers_openapi",
    "http": "skein_drivers_http",
    "graphql": "skein_drivers_graphql",
    "shell": "skein_drivers_shell",
    "email": "skein_drivers_email",
    "mcp": "skein_drivers_mcp",
    "github": "skein_drivers_github",
    "gitlab": "skein_drivers_gitlab",
    "jira": "skein_drivers_jira",
    "bitbucket": "skein_drivers_bitbucket",
    "youtrack": "skein_drivers_youtrack",
    "confluence": "skein_drivers_confluence",
    "notion": "skein_drivers_notion",
    "slack": "skein_drivers_slack",
    "local": "skein_drivers_local",
    "sql": "skein_drivers_sql",
    "queue": "skein_drivers_queue",
    "telegram": "skein_drivers_telegram",
    "jenkins": "skein_drivers_jenkins",
    "linear": "skein_drivers_linear",
    "oci": "skein_drivers_oci",
    "artifactory": "skein_drivers_artifactory",
    "nexus": "skein_drivers_nexus",
    "teams": "skein_drivers_teams",
    "azure_devops": "skein_drivers_azure_devops",
    "snyk": "skein_drivers_snyk",
    "argo_cd": "skein_drivers_argo_cd",
    "argo_workflows": "skein_drivers_argo_workflows",
    "mattermost": "skein_drivers_mattermost",
    "discord": "skein_drivers_discord",
    "sentry": "skein_drivers_sentry",
    "sonarqube": "skein_drivers_sonarqube",
    "gitea": "skein_drivers_gitea",
}
VERSIONS = {
    "agent": "0.1.0",
    "files": "0.3.4",
    "model": "0.6.0",
    "search": "0.3.4",
    "forecast": "0.2.3",
    "s3": "0.1.4",
    "vectors": "0.1.4",
    "decide": "0.1.4",
    "openapi": "0.9.0",
    "http": "0.1.3",
    "graphql": "0.1.3",
    "shell": "0.1.2",
    "email": "0.1.3",
    "mcp": "0.1.3",
    "github": "0.1.3",
    "gitlab": "0.1.3",
    "jira": "0.1.3",
    "bitbucket": "0.1.2",
    "youtrack": "0.1.2",
    "confluence": "0.1.2",
    "notion": "0.1.2",
    "slack": "0.1.3",
    "local": "0.1.3",
    "sql": "0.1.1",
    "queue": "0.1.1",
    "telegram": "0.1.2",
    "jenkins": "0.1.2",
    "linear": "0.1.2",
    "oci": "0.1.2",
    "artifactory": "0.1.2",
    "nexus": "0.1.2",
    "teams": "0.1.2",
    "azure_devops": "0.1.2",
    "snyk": "0.1.2",
    "argo_cd": "0.1.2",
    "argo_workflows": "0.1.2",
    "mattermost": "0.1.2",
    "discord": "0.1.2",
    "sentry": "0.1.2",
    "sonarqube": "0.1.2",
    "gitea": "0.1.2",
}
# The packages that use something the core got after 0.9.0. 0.9.2: the secrets of a start line,
# and the variables of a service. 0.10.0: `skein.look`. 0.11.3: `Driver.excerpt`.
NEWER_CORE = {
    "agent": "0.11.3",
    "github": "0.9.2",
    "gitlab": "0.9.2",
    "local": "0.9.2",
    "openapi": "0.11.3",
    "model": "0.11.3",
    "decide": "0.11.3",
    "email": "0.11.3",
    "mcp": "0.11.3",
    "forecast": "0.11.3",
}
# What a package needs of another one that had a version for interface 0: the first for interface 1.
# `local` needs the model and the forecast driver that show no part of a secret in an error.
OTHERS = {
    "s3": {"skein-drivers-files>=0.3.1"},
    "local": {"skein-drivers-model[openai]>=0.5.0", "skein-drivers-forecast>=0.2.3"},
}


@pytest.mark.parametrize("folder", list(PACKAGES))
def test_the_version_and_the_interface_of_a_package(folder: str) -> None:
    project = tomllib.loads((ROOT / "packages" / folder / "pyproject.toml").read_text())["project"]
    module = importlib.import_module(PACKAGES[folder])
    assert project["version"] == module.__version__ == VERSIONS[folder]
    assert module.SKEIN_INTERFACE == 1
    assert project["name"] == f"skein-drivers-{folder.replace('_', '-')}"
    assert f"skein-core>={NEWER_CORE.get(folder, '0.9')},<2" in project["dependencies"]


def names_of_the_core(source: str) -> set[str]:
    """What a module imports from the core, as `skein.look` or `skein.testing.run_step`."""
    found: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found |= {name.name for name in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            found |= {node.module} | {f"{node.module}.{name.name}" for name in node.names}
    return {name for name in found if name.partition(".")[0] == "skein"}


def needs_0_10_0(source: str) -> bool:
    new = {"look", "run_step", "otherwise", "Otherwise", "Skip"}
    return any(new & set(name.split(".")) for name in names_of_the_core(source))


@pytest.mark.parametrize("folder", list(PACKAGES))
def test_a_package_asks_for_the_first_core_that_has_what_it_uses(folder: str) -> None:
    files = sorted((ROOT / "packages" / folder / "src").rglob("*.py"))
    assert files
    sources = [path.read_text(encoding="utf-8") for path in files]
    if any("self.excerpt" in source for source in sources):
        needs = "0.11.3"
    elif any(needs_0_10_0(source) for source in sources):
        needs = "0.10.0"
    else:
        needs = "0.9.2" if NEWER_CORE.get(folder) == "0.9.2" else "0.9"
    assert NEWER_CORE.get(folder, "0.9") == needs


@pytest.mark.parametrize(
    ("source", "needs"),
    [
        ("from skein import look", True),
        ("import skein.look", True),
        ("from skein.look import say", True),
        ("from skein.testing import run_step", True),
        ("from skein.sdk import Then, otherwise", True),
        ("from skein.sdk import Then", False),
        ("from .skein import look", False),
        ("from other import look", False),
    ],
)
def test_a_name_of_core_0_10_0_is_seen(source: str, needs: bool) -> None:
    assert needs_0_10_0(source) is needs


# The packages that use the runtime for HTTP. All of them ask for 0.9.0: a runtime before it has
# not every function that they use, and can leave a part of a secret in an error.
RUNTIME = (
    "argo_cd",
    "argo_workflows",
    "artifactory",
    "azure_devops",
    "bitbucket",
    "confluence",
    "discord",
    "gitea",
    "github",
    "gitlab",
    "graphql",
    "http",
    "jenkins",
    "jira",
    "linear",
    "mattermost",
    "nexus",
    "notion",
    "oci",
    "sentry",
    "slack",
    "snyk",
    "sonarqube",
    "teams",
    "telegram",
    "youtrack",
)


@pytest.mark.parametrize("folder", list(PACKAGES))
def test_what_a_package_needs_of_the_other_packages(folder: str) -> None:
    project = tomllib.loads((ROOT / "packages" / folder / "pyproject.toml").read_text())["project"]
    extras = project.get("optional-dependencies", {}).values()
    needs = {need for group in (project["dependencies"], *extras) for need in group}
    found = {need for need in needs if need.startswith("skein-drivers-")}
    runtime = "skein-drivers-openapi>=0.9.0" if folder in RUNTIME else ""
    assert found == OTHERS.get(folder, set()) | ({runtime} - {""})


def test_the_lock_file_has_the_packages_at_their_versions() -> None:
    lock = tomllib.loads((ROOT / "uv.lock").read_text())["package"]
    found = {p["name"]: p["version"] for p in lock if p["name"].startswith("skein-drivers-")}
    for name, version in VERSIONS.items():
        assert found[f"skein-drivers-{name.replace('_', '-')}"] == version


def test_the_changelog_has_an_entry_for_each_package() -> None:
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    for name in ("skein-drivers-files", "skein-drivers-model", "skein-drivers-search"):
        assert f"{name} 0.1.0" in text
    assert "skein-drivers-model 0.2.0" in text
    for name, version in VERSIONS.items():
        assert f"### skein-drivers-{name.replace('_', '-')} {version}" in text
    assert "not released" not in text
    # What is not in a version yet stands above every version, in one part.
    parts = [line for line in text.splitlines() if line.startswith("## ")]
    assert "## Unreleased" not in parts[1:]
    assert "in work" not in text and "next version" not in text
