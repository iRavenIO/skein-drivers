"""The contract: the capabilities of YouTrack that the common work needs, and raw calls for the
rest. Written by hand from the reference of the REST API (docs/youtrack.md). No I/O."""

from typing import Any, ClassVar

from skein import Driver, capability

JSON = "application/json"
PAGE = {"skip": "query $skip", "top": "query $top"}
ID = {"id": "path id"}
FIELDS = {"fields": "query fields"}


def _get(path: str, *parts: dict[str, str]) -> dict[str, Any]:
    return {"method": "GET", "path": path, "params": {k: v for p in parts for k, v in p.items()}}


def _post(path: str, *parts: dict[str, str]) -> dict[str, Any]:
    return _get(path, *parts) | {"method": "POST", "body": JSON}


class YouTrack(Driver):
    """Read and open issues of YouTrack, comment on them, and read articles.

    YouTrack gives only `id` and `$type` of a thing unless `fields` names what else you want,
    such as `idReadable,summary`."""

    # What the runtime of the generated drivers needs to send a call.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "get_issues": _get("/api/issues", {"query": "query query"}, FIELDS, PAGE),
        "get_issues_by_id": _get("/api/issues/{id}", ID, FIELDS),
        "get_issues_comments": _get("/api/issues/{id}/comments", ID, FIELDS, PAGE),
        "post_issues": _post("/api/issues", FIELDS),
        "post_issues_comments": _post("/api/issues/{id}/comments", ID, FIELDS),
        "post_commands": _post("/api/commands", FIELDS),
        "get_articles": _get("/api/articles", FIELDS, PAGE),
    }

    @capability(read_only=True)
    def get_issues(
        self,
        query: str | None = None,
        fields: str | None = None,
        skip: int | None = None,
        top: int | None = None,
    ) -> Any:
        """The issues that match `query`, written as in the search field of YouTrack. All of
        them; with `skip` or `top` one page."""
        raise NotImplementedError

    @capability(read_only=True)
    def get_issues_by_id(self, id: str, fields: str | None = None) -> Any:
        """One issue. `id` is such as `EX-1`."""
        raise NotImplementedError

    @capability(read_only=True)
    def get_issues_comments(
        self, id: str, fields: str | None = None, skip: int | None = None, top: int | None = None
    ) -> Any:
        """The comments of an issue."""
        raise NotImplementedError

    @capability()
    def post_issues(self, body: dict[str, Any], fields: str | None = None) -> Any:
        """Open an issue: `{"project": {"id": "0-1"}, "summary": "..."}`."""
        raise NotImplementedError

    @capability()
    def post_issues_comments(self, id: str, body: dict[str, Any], fields: str | None = None) -> Any:
        """Comment on an issue: `{"text": "..."}`."""
        raise NotImplementedError

    @capability()
    def post_commands(self, body: dict[str, Any], fields: str | None = None) -> Any:
        """Run a command, such as `{"query": "State Fixed", "issues": [{"idReadable": "EX-1"}]}`."""
        raise NotImplementedError

    @capability(read_only=True)
    def get_articles(
        self, fields: str | None = None, skip: int | None = None, top: int | None = None
    ) -> Any:
        """The articles of the knowledge base."""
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
        """Read a path below the address, such as `/api/users/me`."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_head(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """The status and the headers of a path."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Create or change something. YouTrack changes with `POST` too."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_delete(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Delete something."""
        raise NotImplementedError
