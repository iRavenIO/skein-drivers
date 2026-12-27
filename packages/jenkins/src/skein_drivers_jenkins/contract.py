"""The contract: jobs, builds and the queue of a Jenkins server, and raw calls for the rest. It
says which path a job has, and which paths only read. No I/O here (docs/jenkins.md)."""

from collections.abc import Iterator
from typing import Any, ClassVar
from urllib.parse import quote, unquote

from skein import Driver, capability
from skein.sdk.driver import DriverError

NAMES = ("job", "build", "build_log", "queue_item", "start", "stop")
# What the end of a path that only reads looks like.
READS = (
    "/api/json",
    "/api/xml",
    "/api/python",
    "/consoleText",
    "/config.xml",
    "/logText/progressiveText",
    "/logText/progressiveHtml",
    "/wfapi/describe",
    "/wfapi/log",
    "/wfapi/runs",
)
# Parts of a path that make Jenkins do something, also for a GET.
ACTS = {
    "build",
    "buildwithparameters",
    "polling",
    "buildbytoken",
    "notifycommit",
    "generic-webhook-trigger",
    "logout",
    "exit",
    "safeexit",
    "restart",
    "saferestart",
    "quietdown",
}
LOGIN = ("login", "commenceLogin")
# The part after one of these is a name, which may be any word.
BEFORE_A_NAME = ("job", "view", "computer")


def job_path(path: str) -> str:
    """The path of a job: `team/app/main` is `/job/team/job/app/job/main`."""
    parts = path.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise _refused(f"{path!r} is not a job: names with / between them, none empty, . or ..")
    return "".join(f"/job/{quote(part, safe='')}" for part in parts)


def _words(parts: list[str]) -> Iterator[tuple[int, str]]:
    """The parts of a path that are no name, with their places."""
    number = 0
    while number < len(parts):
        yield number, parts[number]
        number += 2 if parts[number] in BEFORE_A_NAME else 1


def login_page(path: str) -> bool:
    """Whether the path of an address is where someone logs in."""
    parts = path.strip("/").split("/")
    return any(part in LOGIN and number == len(parts) - 1 for number, part in _words(parts))


def only_reads(path: str) -> bool:
    """Whether a GET of this path is sure to change nothing. It says no when in doubt."""
    if not path.startswith("/") or any(sign in path for sign in "?#;\\"):
        return False
    parts = [unquote(part) for part in path[1:].split("/")]
    if any(part in ("", ".", "..") or "/" in part for part in parts):
        return False
    files = False  # a file that a build kept: its name is any name
    for _, part in _words(parts):
        if part == "artifact":
            files = True
            break
        if part.lower() in ACTS:
            return False
    return files or ("/" + "/".join(parts)).endswith(READS)


class Jenkins(Driver):
    """Start and watch the builds of a Jenkins server.

    A job is named by its path, such as `team/app/main`. An answer is the one Jenkins gives."""

    # The names the runtime of the generated drivers makes methods for.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        name: {"method": "GET", "path": "/"} for name in NAMES
    }

    @capability(read_only=True)
    def job(self, path: str) -> Any:
        """A job with its last builds, or a folder with its jobs."""
        raise NotImplementedError

    @capability(read_only=True)
    def build(self, path: str, number: int) -> Any:
        """One build. `building` is true and `result` is null until it ends."""
        raise NotImplementedError

    @capability(read_only=True)
    def build_log(self, path: str, number: int) -> Any:
        """The console output of a build: `text`, its end when it is long, `size` in signs, and
        `truncated`."""
        raise NotImplementedError

    @capability(read_only=True)
    def queue_item(self, id: int) -> Any:
        """A start that waits. When the build began, `executable` has its number."""
        raise NotImplementedError

    @capability()
    def start(self, path: str, parameters: dict[str, Any] | None = None) -> Any:
        """Start a build, with `parameters` when the job has them: an empty object takes their
        defaults. It gives `queue_id` for `queue_item`. Doing it twice starts two."""
        raise NotImplementedError

    @capability()
    def stop(self, path: str, number: int) -> Any:
        """Stop a build."""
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
        """Read any page, such as `/computer/api/json`. A path that may change something is
        refused."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_head(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """The status and the headers of what `api_get` reads."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Any request that changes something. A text `body` is sent as XML, an object as a
        form."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if capability in ("api_get", "api_head"):
            path = params["path"]
            if not only_reads(path):
                text = f"{path!r} may change something: it is no page that only reads"
                raise _refused(f"{text}; call it with api_post")
            if any(name.lower() == "token" for name in params["params"] or {}):
                raise _refused("a token parameter makes Jenkins act: call it with api_post")
        elif capability in NAMES and "path" in params:
            job_path(params["path"])


def _refused(text: str) -> DriverError:
    return DriverError(text, kind="invalid_request", data={"sent": False})
