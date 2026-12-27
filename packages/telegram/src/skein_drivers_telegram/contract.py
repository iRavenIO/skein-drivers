"""The contract: the methods of the Bot API of Telegram that the common work needs, and raw calls
for the rest. No I/O here (docs/telegram.md)."""

import re
from typing import Any, ClassVar

from skein import Driver, capability
from skein.sdk.driver import DriverError

NAMES = ("send_message", "send_document", "edit_message_text", "get_chat", "get_updates")
MAX_TEXT = 4096
MAX_CAPTION = 1024
# Their answer is the token of another bot, which nothing would keep out of an output.
GIVE_A_TOKEN = ("getmanagedbottoken", "replacemanagedbottoken")
METHOD = re.compile(r"[A-Za-z]+")  # a name of a method, and nothing that changes a path


class Telegram(Driver):
    """Send messages and files with a bot of Telegram, and read what was sent to it.

    `chat` is an id, or `@name` of a public chat. An answer is the `result` of Telegram."""

    server: ClassVar[str] = "https://api.telegram.org"
    # The names the runtime of the generated drivers makes methods for.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        name: {"method": "POST", "path": "/"} for name in NAMES
    }

    @capability()
    def send_message(
        self,
        chat: int | str,
        text: str,
        message_thread_id: int | None = None,
        reply_parameters: dict[str, Any] | None = None,
        reply_markup: dict[str, Any] | None = None,
        link_preview_options: dict[str, Any] | None = None,
        disable_notification: bool | None = None,
        protect_content: bool | None = None,
    ) -> Any:
        """Send a message of plain text, at most 4096 signs: `sendMessage`. Sending it twice
        shows it twice."""
        raise NotImplementedError

    @capability()
    def send_document(
        self,
        chat: int | str,
        file: str,
        caption: str | None = None,
        message_thread_id: int | None = None,
        disable_notification: bool | None = None,
    ) -> Any:
        """Send the file at the path `file`: `sendDocument`. The caption is plain text."""
        raise NotImplementedError

    @capability()
    def edit_message_text(self, chat: int | str, message: int, text: str) -> Any:
        """Change the text of a message that the bot sent: `editMessageText`."""
        raise NotImplementedError

    @capability(read_only=True)
    def get_chat(self, chat: int | str) -> Any:
        """The name, the kind and more of a chat: `getChat`."""
        raise NotImplementedError

    @capability()
    def get_updates(self, offset: int | None = None, limit: int | None = None) -> Any:
        """The new messages to the bot: `getUpdates`. With an `offset` Telegram forgets the
        earlier ones, so store what you got before you ask with a new one."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_download(
        self, path: str, to: str, query: dict[str, Any] | None = None, sha256: str | None = None
    ) -> Any:
        """Save what `api_get` would read into the file `to`, and give its `path`, `size` and
        `sha256`. A relative `to` stays in the project's folder."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_get(self, method: str, params: dict[str, Any] | None = None) -> Any:
        """Call a method whose name begins with `get`, but not `getUpdates`."""
        raise NotImplementedError

    @capability()
    def api_post(self, method: str, body: dict[str, Any] | None = None) -> Any:
        """Call any method, such as `sendPoll`."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if capability in ("api_get", "api_post"):
            method = params["method"]
            if not METHOD.fullmatch(method):
                raise _refused(f"{method!r} is not the name of a method")
            # Telegram takes GET for every method, and the core may repeat this call. The names
            # of its methods do not depend on capitals.
            name = method.lower()
            if name in GIVE_A_TOKEN:
                raise _refused(f"{method!r} gives the token of a bot, which this driver leaves out")
            if capability == "api_get" and (not name.startswith("get") or name == "getupdates"):
                raise _refused(f"{method!r} is no method that only reads: call it with api_post")
        elif capability in ("send_message", "edit_message_text"):
            if not 1 <= len(params["text"]) <= MAX_TEXT:
                raise _refused(f"a text has 1 to {MAX_TEXT} signs")
        elif capability == "send_document":
            if len(params.get("caption") or "") > MAX_CAPTION:
                raise _refused(f"a caption has at most {MAX_CAPTION} signs")
        elif capability == "get_updates":
            limit = params.get("limit")
            if limit is not None and not 1 <= limit <= 100:
                raise _refused("limit is 1 to 100")


def _refused(text: str) -> DriverError:
    return DriverError(text, kind="invalid_request", data={"sent": False})
