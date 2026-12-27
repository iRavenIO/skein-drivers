"""The contract: the methods of Slack's Web API that the common work needs, and a raw call for the
rest. No I/O (docs/slack.md)."""

import re
from typing import Any, ClassVar

from skein import Driver, capability
from skein.sdk.driver import DriverError

FORM = "application/x-www-form-urlencoded"
# What the last word of a method that only reads looks like, such as `pins.list`.
READS = re.compile(
    r"/(search(\.[a-zA-Z]+)+"
    r"|([a-zA-Z]+\.)+"
    r"(get|get[A-Z]\w*|list|list[A-Z]\w*|info|\w*Info|lookup|lookup[A-Z]\w*|search|test"
    r"|history|replies|members|conversations|identity|accessLogs|integrationLogs))"
)
NO_READ = {"/files.getUploadURLExternal"}  # it opens an upload


def _get(method: str, *names: str) -> dict[str, Any]:
    params = {name: f"query {name}" for name in names}
    return {"method": "GET", "path": f"/{method}", "params": params}


def _post(method: str) -> dict[str, Any]:
    return {"method": "POST", "path": f"/{method}", "body": FORM}


class Slack(Driver):
    """Send messages and files to Slack, and read channels.

    An argument has the name it has in Slack's reference, and an answer is the one Slack gives."""

    server: ClassVar[str] = "https://slack.com/api"
    # What the runtime of the generated drivers needs to send a call.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "chat_post_message": _post("chat.postMessage"),
        "chat_update": _post("chat.update"),
        "files_upload": _post("files.completeUploadExternal"),
        "conversations_history": _get(
            "conversations.history",
            *("channel", "oldest", "latest", "inclusive", "include_all_metadata"),
            *("limit", "cursor"),
        ),
        "conversations_replies": _get(
            "conversations.replies",
            *("channel", "ts", "oldest", "latest", "inclusive", "include_all_metadata"),
            *("limit", "cursor"),
        ),
        "conversations_list": _get(
            "conversations.list", "types", "exclude_archived", "team_id", "limit", "cursor"
        ),
        "users_lookup_by_email": _get("users.lookupByEmail", "email"),
    }

    @capability()
    def chat_post_message(
        self,
        channel: str,
        text: str | None = None,
        blocks: list[dict[str, Any]] | None = None,
        thread_ts: str | None = None,
        reply_broadcast: bool | None = None,
        markdown_text: str | None = None,
        attachments: list[dict[str, Any]] | None = None,
        metadata: dict[str, Any] | None = None,
        mrkdwn: bool | None = None,
        unfurl_links: bool | None = None,
        unfurl_media: bool | None = None,
        username: str | None = None,
        icon_emoji: str | None = None,
        icon_url: str | None = None,
    ) -> Any:
        """Post a message: `chat.postMessage`. `channel` is an id. With `thread_ts` it is a reply.
        The `ts` of the answer names the message. Sending it twice posts it twice."""
        raise NotImplementedError

    @capability()
    def chat_update(
        self,
        channel: str,
        ts: str,
        text: str | None = None,
        blocks: list[dict[str, Any]] | None = None,
        markdown_text: str | None = None,
        attachments: list[dict[str, Any]] | None = None,
        metadata: dict[str, Any] | None = None,
        reply_broadcast: bool | None = None,
    ) -> Any:
        """Change a message that the same app posted: `chat.update`."""
        raise NotImplementedError

    @capability()
    def files_upload(
        self,
        file: str | None = None,
        content: str | None = None,
        filename: str | None = None,
        title: str | None = None,
        channel: str | None = None,
        thread_ts: str | None = None,
        initial_comment: str | None = None,
        snippet_type: str | None = None,
        alt_txt: str | None = None,
    ) -> Any:
        """Upload one file, and show it in a channel when there is one. It is the path `file`, or
        the text `content` with a `filename`. It makes the three requests that Slack asks for and
        gives the answer of the last one, `files.completeUploadExternal`."""
        raise NotImplementedError

    @capability(read_only=True)
    def conversations_history(
        self,
        channel: str,
        oldest: str | None = None,
        latest: str | None = None,
        inclusive: bool | None = None,
        include_all_metadata: bool | None = None,
        limit: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """The messages of a channel, the newest first: `conversations.history`. All of them, or
        with `limit` at most so many."""
        raise NotImplementedError

    @capability(read_only=True)
    def conversations_replies(
        self,
        channel: str,
        ts: str,
        oldest: str | None = None,
        latest: str | None = None,
        inclusive: bool | None = None,
        include_all_metadata: bool | None = None,
        limit: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """The messages of a thread, the first one included: `conversations.replies`. All of
        them, or with `limit` at most so many."""
        raise NotImplementedError

    @capability(read_only=True)
    def conversations_list(
        self,
        types: str | list[str] | None = None,
        exclude_archived: bool | None = None,
        team_id: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
    ) -> Any:
        """The channels: `conversations.list`. All of them, or with `limit` at most so many.
        `types` are `public_channel` (as usual), `private_channel`, `mpim` and `im`."""
        raise NotImplementedError

    @capability(read_only=True)
    def users_lookup_by_email(self, email: str) -> Any:
        """The user with an address: `users.lookupByEmail`."""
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
        """Call any method that only reads, such as `/pins.list`. Another one is refused."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Call any method, such as `/reactions.add`. `params` and `body` are sent as one form."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if capability == "api_get":
            path = params["path"]
            if not READS.fullmatch(path) or path in NO_READ:
                # Slack takes GET for every method, and the core may repeat this call.
                raise _refused(f"{path!r} is no method that only reads: call it with api_post")
        if capability == "files_upload":
            if (params["file"] is None) == (params["content"] is None):
                raise _refused("files_upload takes a file or a content, and not both")
            if params["content"] is not None and not params["filename"]:
                raise _refused("a content needs a filename")
            if not params["channel"] and (params["thread_ts"] or params["initial_comment"]):
                raise _refused("thread_ts and initial_comment need a channel")


def _refused(text: str) -> DriverError:
    return DriverError(text, kind="invalid_request", data={"sent": False})
