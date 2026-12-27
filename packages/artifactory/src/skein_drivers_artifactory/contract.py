"""The contract: files, their properties and a search of an Artifactory server, and raw calls for
the rest. It says which paths, queries and properties are taken. No I/O here
(docs/artifactory.md)."""

import re
from typing import Any, ClassVar
from urllib.parse import unquote

from skein import Driver, capability
from skein.sdk.driver import DriverError

NAMES = ("item", "properties", "search", "download", "deploy", "set_properties", "delete")
# The start of a query of AQL that reads. AQL has no other kind, and the driver asks for this.
QUERY = re.compile(r"\s*(items|builds|entries|artifacts|modules|releases)\.find\s*\(")
# What a GET may not reach: a plugin does what its code says, and two pages give passwords.
NOT_READ = ("api/plugins/execute", "api/security/encryptedpassword", "api/system/configuration")


class Artifactory(Driver):
    """Read, store and mark the files of a JFrog Artifactory server.

    A `path` starts with the repository, such as `libs-release/com/acme/app.jar`."""

    # The names the runtime of the generated drivers makes methods for.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        name: {"method": "GET", "path": "/"} for name in NAMES
    }

    @capability(read_only=True)
    def item(self, path: str) -> Any:
        """A file with its checksums and its size, or a folder with its children."""
        raise NotImplementedError

    @capability(read_only=True)
    def properties(self, path: str) -> Any:
        """The `properties` of a file or folder: a list of values for each name."""
        raise NotImplementedError

    @capability(read_only=True)
    def search(self, aql: str) -> Any:
        """A query of AQL, such as `items.find({"repo": "libs"})`: `results`, `range` and
        `truncated`."""
        raise NotImplementedError

    @capability(idempotent=True)
    def download(self, path: str, to: str) -> Any:
        """A file to `to`, a file or a folder that is there. Its SHA-256 is checked first."""
        raise NotImplementedError

    @capability(idempotent=True)
    def deploy(self, file: str, path: str, properties: dict[str, Any] | None = None) -> Any:
        """Store a file as `path`, with its checksums and with `properties`."""
        raise NotImplementedError

    @capability(idempotent=True)
    def set_properties(self, path: str, properties: dict[str, Any]) -> Any:
        """Set properties of one item. A value is a text or a list of texts."""
        raise NotImplementedError

    @capability(idempotent=True)
    def delete(self, path: str) -> Any:
        """Remove a file. A folder and a repository are refused."""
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
        """Read any page, such as `/api/repositories`."""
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
        if capability in ("api_get", "api_head"):
            parts = [part.partition(";")[0] for part in unquote(params["path"]).split("/")]
            clean = "/".join(filter(None, parts)).lower()
            if any(clean.startswith(start) for start in NOT_READ):
                shown = self._real_path(params["path"])
                text = f"{shown!r} is not for a read: it may change something or give a password"
                raise refused(text)
        elif capability == "search":
            if not QUERY.match(params["aql"]):
                raise refused("aql is a query that reads, such as items.find(...)")
        elif capability in NAMES:
            check_path(params["path"])
            if capability == "delete" and "/" not in params["path"]:
                raise refused("delete takes a file, not a repository")
            if capability in ("deploy", "set_properties"):
                given = params["properties"]
                if given or capability == "set_properties":
                    check_properties(given)

    def _real_path(self, path: str) -> str:
        """The path as it would be sent. A driver with an address adds what stands before."""
        return path


def check_path(path: str) -> None:
    """A path of an item: repository and names. `;` begins properties in Artifactory, so a path
    from outside could set some."""
    parts = path.split("/")
    if any(part in ("", ".", "..") for part in parts) or any(
        sign in ";?\\" or not sign.isprintable() for sign in path
    ):
        raise refused(f"{path!r} is not a path: repository/name, without .., ; or ?")


def check_properties(given: Any) -> None:
    if not given:
        raise refused("properties has at least one name")
    for name, value in given.items():
        values = value if isinstance(value, list) else [value]
        texts = [name, *values]
        if not values or not all(
            isinstance(t, str) and t and ";" not in t and t.isprintable() for t in texts
        ):
            raise refused(f"property {name!r}: a name and texts, none empty and without ;")


def refused(text: str) -> DriverError:
    return DriverError(text, kind="invalid_request", data={"sent": False})
