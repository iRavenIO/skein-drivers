"""The contract: a card to a webhook, messages of a channel, the channels of a team, and raw
calls of Microsoft Graph. It says which arguments are taken. No I/O here (docs/teams.md)."""

from typing import Any, ClassVar
from urllib.parse import unquote

from skein import Driver, capability
from skein.sdk.driver import DriverError

NAMES = ("post_webhook", "post_message", "reply", "messages", "channels")
# Parts of a path whose read gives a password or a key of a device.
NOT_READ = ("devicelocalcredentials", "recoverykeys")


class Teams(Driver):
    """Post to Microsoft Teams and read its channels."""

    # The names the runtime of the generated drivers makes methods for.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        name: {"method": "GET", "path": "/"} for name in NAMES
    }

    @capability()
    def post_webhook(self, card: str | dict[str, Any]) -> Any:
        """Post to the channel of the webhook: a plain text, or an Adaptive Card. `accepted`
        means that Teams took the request, not that the message is there."""
        raise NotImplementedError

    @capability()
    def post_message(self, team: str, channel: str, text: str) -> Any:
        """Post a plain text to a channel, with the token of a person."""
        raise NotImplementedError

    @capability()
    def reply(self, team: str, channel: str, message: str, text: str) -> Any:
        """Answer a message in its thread, with the token of a person."""
        raise NotImplementedError

    @capability(read_only=True)
    def messages(self, team: str, channel: str, limit: int = 50) -> Any:
        """The messages that start a thread, `limit` at most: `messages` and `truncated`. It gives
        no replies. The order is that of the last change of the thread, a reply included, not of
        the day of the message."""
        raise NotImplementedError

    @capability(read_only=True)
    def channels(self, team: str) -> Any:
        """The channels of a team: `channels` and `truncated`."""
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
        """Read anything of Microsoft Graph, one page, such as `/me/joinedTeams`."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Any `POST` of Microsoft Graph."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if capability == "api_get":
            parts = unquote(params["path"]).lower().split("/")
            if any(part.partition("(")[0] in NOT_READ for part in parts):
                shown = self._real_path(params["path"])
                raise refused(f"{shown!r} gives a password or a key: the driver does not read it")
            return
        for name in ("team", "channel", "message"):
            if name in params and params[name] in ("", ".", ".."):
                raise refused(f"{params[name]!r} is not the id of a {name}")
        if "text" in params and not params["text"]:
            raise refused("text is empty")
        if capability == "messages" and params["limit"] < 1:
            raise refused("limit is 1 or more")
        if capability == "post_webhook":
            card = params["card"]
            kind = card.get("type") if isinstance(card, dict) else None
            if not (kind in ("AdaptiveCard", "message") or (isinstance(card, str) and card)):
                raise refused("card is a text, an AdaptiveCard or a message with attachments")

    def _real_path(self, path: str) -> str:
        """The path as it would be sent. A driver with an address adds what stands before."""
        return path


def refused(text: str, kind: str = "invalid_request") -> DriverError:
    return DriverError(text, kind=kind, data={"sent": False})
