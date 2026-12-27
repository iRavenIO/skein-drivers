"""The contract: what a step most often asks of SonarQube, and raw calls for the rest. No I/O.
Written by hand (docs/sonarqube.md). An argument has the name it has in the Web API."""

from typing import Any, ClassVar

from skein import Driver, capability

FORM = "application/x-www-form-urlencoded"


def _get(path: str, *names: str) -> dict[str, Any]:
    return {"method": "GET", "path": path, "params": {name: f"query {name}" for name in names}}


def _post(path: str) -> dict[str, Any]:
    return {"method": "POST", "path": path, "body": FORM}


class SonarQube(Driver):
    """Read the quality gate, issues and measures of a project, and answer to issues."""

    # What the runtime of the generated drivers needs to send a call.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "api_qualitygates_project_status": _get(
            "/api/qualitygates/project_status",
            "projectKey",
            "projectId",
            "analysisId",
            "branch",
            "pullRequest",
        ),
        "api_issues_search": _get(
            "/api/issues/search",
            "components",
            "componentKeys",
            "organization",
            "issueStatuses",
            "statuses",
            "resolved",
            "resolutions",
            "impactSeverities",
            "impactSoftwareQualities",
            "severities",
            "types",
            "rules",
            "tags",
            "languages",
            "assignees",
            "createdAfter",
            "branch",
            "pullRequest",
            "s",
            "asc",
            "additionalFields",
            "facets",
            "p",
            "ps",
        ),
        "api_measures_component": _get(
            "/api/measures/component",
            "component",
            "metricKeys",
            "additionalFields",
            "branch",
            "pullRequest",
        ),
        "api_hotspots_search": _get(
            "/api/hotspots/search",
            "project",
            "projectKey",
            "hotspots",
            "files",
            "status",
            "resolution",
            "branch",
            "pullRequest",
            "onlyMine",
            "p",
            "ps",
        ),
        "api_ce_task": _get("/api/ce/task", "id", "additionalFields"),
        "api_issues_add_comment": _post("/api/issues/add_comment"),
        "api_issues_do_transition": _post("/api/issues/do_transition"),
    }

    @capability(read_only=True)
    def api_qualitygates_project_status(
        self,
        projectKey: str | None = None,
        projectId: str | None = None,
        analysisId: str | None = None,
        branch: str | None = None,
        pullRequest: str | None = None,
    ) -> Any:
        """Whether a project passes its quality gate. Name it with `projectKey`, `projectId` or
        `analysisId`; the answer is `projectStatus`."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_issues_search(
        self,
        components: str | list[str] | None = None,
        componentKeys: str | list[str] | None = None,
        organization: str | None = None,
        issueStatuses: str | list[str] | None = None,
        statuses: str | list[str] | None = None,
        resolved: bool | None = None,
        resolutions: str | list[str] | None = None,
        impactSeverities: str | list[str] | None = None,
        impactSoftwareQualities: str | list[str] | None = None,
        severities: str | list[str] | None = None,
        types: str | list[str] | None = None,
        rules: str | list[str] | None = None,
        tags: str | list[str] | None = None,
        languages: str | list[str] | None = None,
        assignees: str | list[str] | None = None,
        createdAfter: str | None = None,
        branch: str | None = None,
        pullRequest: str | None = None,
        s: str | None = None,
        asc: bool | None = None,
        additionalFields: str | list[str] | None = None,
        facets: str | list[str] | None = None,
        p: int | None = None,
        ps: int | None = None,
    ) -> Any:
        """The issues, all pages up to 10000. A Server names the project with `components`, a Cloud
        with `componentKeys` and `organization`. Open ones: `issueStatuses="OPEN,CONFIRMED"`."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_measures_component(
        self,
        component: str,
        metricKeys: str | list[str],
        additionalFields: str | list[str] | None = None,
        branch: str | None = None,
        pullRequest: str | None = None,
    ) -> Any:
        """Measures of a project or a file, such as `metricKeys="coverage"`."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_hotspots_search(
        self,
        project: str | None = None,
        projectKey: str | None = None,
        hotspots: str | list[str] | None = None,
        files: str | list[str] | None = None,
        status: str | None = None,
        resolution: str | None = None,
        branch: str | None = None,
        pullRequest: str | None = None,
        onlyMine: bool | None = None,
        p: int | None = None,
        ps: int | None = None,
    ) -> Any:
        """The security hotspots a person should look at, all pages up to 10000. A Server names the
        project with `project`, the Cloud with `projectKey`."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_ce_task(
        self,
        id: str,
        additionalFields: str | list[str] | None = None,
    ) -> Any:
        """A task of the compute engine: `task.status` says whether an analysis is finished."""
        raise NotImplementedError

    @capability()
    def api_issues_add_comment(
        self,
        issue: str,
        text: str,
    ) -> Any:
        """Add a comment to an issue. Sending it twice adds it twice."""
        raise NotImplementedError

    @capability()
    def api_issues_do_transition(
        self,
        issue: str,
        transition: str,
        comment: str | None = None,
    ) -> Any:
        """Change the state of an issue: `accept`, `falsepositive`, `reopen`, and more. `comment` is
        taken by the Cloud."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_download(
        self, path: str, to: str, query: dict[str, Any] | None = None, sha256: str | None = None
    ) -> Any:
        """Save what `api_get` would read into the file `to`, and give its `path`, `size` and
        `sha256`. A relative `to` stays in the project's folder."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Call any address that reads, such as `/api/webservices/list`."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_head(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """The status and headers of an address."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_put(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send a `PUT`, for version 2 of the Web API."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_delete(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send a `DELETE`, for version 2 of the Web API."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send a `POST`. Version 1 takes its values in `params`."""
        raise NotImplementedError

    @capability()
    def api_patch(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send a `PATCH`, for version 2 of the Web API."""
        raise NotImplementedError
