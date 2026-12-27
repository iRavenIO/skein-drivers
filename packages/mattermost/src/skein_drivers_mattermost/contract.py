"""The contract: what a step most often asks of Mattermost, and raw calls for the rest. No I/O.
Written by hand (docs/mattermost.md). An argument has the name it has in the API."""

from typing import Any, ClassVar

from skein import Driver, capability
from skein.sdk.driver import DriverError

BYTES = "application/octet-stream"
V4 = "/api/v4"


def _get(path: str, inside: tuple[str, ...], query: tuple[str, ...] = ()) -> dict[str, Any]:
    params = {name: f"path {name}" for name in inside}
    params |= {name: f"query {name}" for name in query}
    return {"method": "GET", "path": f"{V4}{path}", "params": params}


class Mattermost(Driver):
    """Post and read messages on a Mattermost server."""

    # What the runtime of the generated drivers needs to send a call.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "create_post": {"method": "POST", "path": f"{V4}/posts", "body": "application/json"},
        "get_posts_for_channel": _get(
            "/channels/{channel_id}/posts",
            ("channel_id",),
            ("page", "per_page", "since", "before", "after"),
        ),
        "get_post_thread": _get("/posts/{post_id}/thread", ("post_id",)),
        "get_channel_by_name": _get(
            "/teams/{team_id}/channels/name/{channel_name}", ("team_id", "channel_name")
        ),
        "get_user_by_email": _get("/users/email/{email}", ("email",)),
        "upload_file": {
            "method": "POST",
            "path": f"{V4}/files",
            "params": {"channel_id": "query channel_id", "filename": "query filename"},
            "body": BYTES,
        },
    }

    @capability()
    def create_post(
        self,
        channel_id: str,
        message: str,
        root_id: str | None = None,
        file_ids: list[str] | None = None,
        props: dict[str, Any] | None = None,
    ) -> Any:
        """Post a message to a channel. With `root_id` it is a reply. `file_ids` come from
        `upload_file`. Sending it twice posts it twice."""
        raise NotImplementedError

    @capability(read_only=True)
    def get_posts_for_channel(
        self,
        channel_id: str,
        page: int | None = None,
        per_page: int | None = None,
        since: int | None = None,
        before: str | None = None,
        after: str | None = None,
    ) -> Any:
        """The posts of a channel: `order` has their ids, the newest first, and `posts` the posts
        by id. All pages, or one with `page` (from 0). `since` is a time in milliseconds."""
        raise NotImplementedError

    @capability(read_only=True)
    def get_post_thread(self, post_id: str) -> Any:
        """A post and its replies, as `order` and `posts`."""
        raise NotImplementedError

    @capability(read_only=True)
    def get_channel_by_name(self, team_id: str, channel_name: str) -> Any:
        """A channel of a team, for its id. `channel_name` is the name in the address."""
        raise NotImplementedError

    @capability(read_only=True)
    def get_user_by_email(self, email: str) -> Any:
        """The user with an address."""
        raise NotImplementedError

    @capability()
    def upload_file(
        self,
        channel_id: str,
        file: str | None = None,
        content: str | None = None,
        filename: str | None = None,
    ) -> Any:
        """Upload the file at the path `file`, or the text `content` with a `filename`, for a
        post in a channel. The answer has `file_infos`; give an id of it to `create_post`."""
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
        """Call any address that reads, such as `/api/v4/users/me`."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_head(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """The status and headers of an address."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_put(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send a `PUT`."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_delete(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send a `DELETE`."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send a `POST`."""
        raise NotImplementedError

    @capability()
    def api_patch(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send a `PATCH`."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if capability == "upload_file":
            if (params["file"] is None) == (params["content"] is None):
                raise _refused("upload_file takes a file or a content, and not both")
            if params["content"] is not None and not params["filename"]:
                raise _refused("a content needs a filename")


def _refused(text: str) -> DriverError:
    return DriverError(text, kind="invalid_request", data={"sent": False})
