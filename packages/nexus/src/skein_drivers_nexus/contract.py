"""The contract: repositories, components and assets of a Nexus Repository, and raw calls for the
rest. It says which arguments are taken. No I/O here (docs/nexus.md)."""

import re
from typing import Any, ClassVar

from skein import Driver, capability
from skein.sdk.driver import DriverError

NAMES = (
    "list_repositories",
    "list_search",
    "list_components",
    "list_search_assets",
    "list_search_assets_download",
    "create_components",
    "delete_components",
    "list_status",
)
# A field of the form of an upload, such as `raw.directory` or `maven2.asset1.extension`.
FIELD = re.compile(r"[a-z0-9]+\.[A-Za-z0-9._-]+")


class Nexus(Driver):
    """Search, store and remove the components of a Sonatype Nexus Repository.

    The names of the capabilities are those of the official description."""

    # The names the runtime of the generated drivers makes methods for.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        name: {"method": "GET", "path": "/"} for name in NAMES
    }

    @capability(read_only=True)
    def list_repositories(self) -> Any:
        """The repositories."""
        raise NotImplementedError

    @capability(read_only=True)
    def list_search(
        self,
        q: str | None = None,
        repository: str | None = None,
        params: dict[str, Any] | None = None,
    ) -> Any:
        """The components that match: `items` and `truncated`. `params` has the other fields
        of the search, such as `name`, `version` or `maven.groupId`."""
        raise NotImplementedError

    @capability(read_only=True)
    def list_components(self, repository: str) -> Any:
        """The components of a repository: `items` and `truncated`."""
        raise NotImplementedError

    @capability(read_only=True)
    def list_search_assets(
        self,
        q: str | None = None,
        repository: str | None = None,
        params: dict[str, Any] | None = None,
    ) -> Any:
        """The files that match, with their checksums: `items` and `truncated`."""
        raise NotImplementedError

    @capability(idempotent=True)
    def list_search_assets_download(
        self,
        to: str,
        q: str | None = None,
        repository: str | None = None,
        params: dict[str, Any] | None = None,
    ) -> Any:
        """The one file that matches, written to the file `to` after its checksum fits."""
        raise NotImplementedError

    @capability()
    def create_components(
        self, repository: str, files: dict[str, str], fields: dict[str, str] | None = None
    ) -> Any:
        """Upload one component. `files` maps a field to a file, `fields` has the others, such
        as `{"raw.asset1": "out/a.txt"}` and `{"raw.directory": "docs"}`."""
        raise NotImplementedError

    @capability(idempotent=True)
    def delete_components(self, id: str) -> Any:
        """Remove one component."""
        raise NotImplementedError

    @capability(read_only=True)
    def list_status(self) -> Any:
        """Whether the server answers reads: `available`."""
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
        """Read any page, such as `/service/rest/v1/tasks`."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_head(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """The status and the headers of what `api_get` reads."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_put(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Any `PUT`."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_delete(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Any `DELETE`."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Any `POST`."""
        raise NotImplementedError

    @capability()
    def api_patch(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Any `PATCH`."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if "continuationToken" in (params.get("params") or {}) and capability in NAMES:
            raise refused("continuationToken is the driver's: it follows the pages itself")
        for name in ("q", "repository"):
            if name in (params.get("params") or {}) and params.get(name) is not None:
                raise refused(f"params holds {name}, which the argument {name} gives already")
        if capability == "delete_components" and params["id"] in ("", ".", ".."):
            raise refused(f"{params['id']!r} is not an id of a component")
        if capability == "create_components":
            names = [*params["files"], *(params["fields"] or {})]
            if not params["files"] or not all(FIELD.fullmatch(name) for name in names):
                raise refused(
                    "files and fields are named as the form names them, such as raw.asset1, "
                    "and files has at least one"
                )


def refused(text: str) -> DriverError:
    return DriverError(text, kind="invalid_request", data={"sent": False})
