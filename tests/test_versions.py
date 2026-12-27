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
    "files": "0.3.2",
    "model": "0.4.1",
    "search": "0.3.3",
    "forecast": "0.2.1",
    "s3": "0.1.2",
    "vectors": "0.1.2",
    "decide": "0.1.2",
    "openapi": "0.8.0",
    "http": "0.1.1",
    "graphql": "0.1.1",
    "shell": "0.1.1",
    "email": "0.1.1",
    "mcp": "0.1.1",
    "github": "0.1.1",
    "gitlab": "0.1.1",
    "jira": "0.1.1",
    "bitbucket": "0.1.0",
    "youtrack": "0.1.0",
    "confluence": "0.1.0",
    "notion": "0.1.0",
    "slack": "0.1.1",
    "local": "0.1.1",
    "sql": "0.1.0",
    "queue": "0.1.0",
    "telegram": "0.1.0",
    "jenkins": "0.1.0",
    "linear": "0.1.0",
    "oci": "0.1.0",
    "artifactory": "0.1.0",
    "nexus": "0.1.0",
    "teams": "0.1.0",
    "azure_devops": "0.1.0",
    "snyk": "0.1.0",
    "argo_cd": "0.1.0",
    "argo_workflows": "0.1.0",
    "mattermost": "0.1.0",
    "discord": "0.1.0",
    "sentry": "0.1.0",
    "sonarqube": "0.1.0",
    "gitea": "0.1.0",
}
# The packages that use something the core got after 0.9.0. 0.9.2: the secrets of a start line,
# and the variables of a service. 0.10.0: `skein.look`.
NEWER_CORE = {"github": "0.9.2", "gitlab": "0.9.2", "local": "0.9.2", "openapi": "0.10.0"}
# What a package needs of another one that had a version for interface 0: the first for interface 1.
# `local` also needs `LocalModel` and `LocalForecast`.
OTHERS = {
    "s3": {"skein-drivers-files>=0.3.1"},
    "local": {"skein-drivers-model[openai]>=0.4.0", "skein-drivers-forecast>=0.2.0"},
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
def test_only_a_package_that_uses_core_0_10_0_asks_for_it(folder: str) -> None:
    files = sorted((ROOT / "packages" / folder / "src").rglob("*.py"))
    assert files
    uses = [path.name for path in files if needs_0_10_0(path.read_text(encoding="utf-8"))]
    assert bool(uses) == (NEWER_CORE.get(folder) == "0.10.0"), uses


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


# The packages that use what the runtime got with 0.3.0.
NEW_RUNTIME: tuple[str, ...] = ("github", "gitlab", "graphql", "http", "jira", "linear", "slack")
NEW_RUNTIME += ("notion", "youtrack")
# And those that use what it got with 0.4.0: a redirect that is done, and a path with a secret.
NEWEST_RUNTIME = ("jenkins", "oci", "teams", "telegram")
# And with 0.5.0: paging by an address in the answer, and a prefix before the paths.
PREFIXED_RUNTIME = ("bitbucket", "confluence", "argo_workflows")
# And with 0.7.0: the secrets and login pages that a driver names, and a next link marked as none.
NAMING_RUNTIME: tuple[str, ...] = ("argo_cd", "azure_devops", "discord", "gitea", "mattermost")
NAMING_RUNTIME += ("sentry", "snyk", "sonarqube")
# And with 0.8.0: `api_download`, a download through a file on disk.
FILE_RUNTIME = (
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
    "jenkins",
    "jira",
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
    runtime = "skein-drivers-openapi>=0.3.0" if folder in NEW_RUNTIME else ""
    if folder in NEWEST_RUNTIME:
        runtime = "skein-drivers-openapi>=0.4.0"
    if folder in PREFIXED_RUNTIME:
        runtime = "skein-drivers-openapi>=0.5.0"
    if folder in NAMING_RUNTIME:
        runtime = "skein-drivers-openapi>=0.7.0"
    if folder in FILE_RUNTIME:
        runtime = "skein-drivers-openapi>=0.8.0"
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
