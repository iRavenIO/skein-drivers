"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

import contextlib
import hashlib
import json
import re
from collections.abc import Mapping
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_discord.generated import Discord
from skein_drivers_openapi import (
    OpenApiConfig,
    OpenApiDriver,
    ScriptedOpenApi,
)
from skein_drivers_openapi.errors import unsent
from skein_drivers_openapi.methods import RAW
from skein_drivers_openapi.paging import entries
from skein_drivers_openapi.values import normal_path, raw_path

VERSION = "0.1.0"
# The addresses that carry a token of their own, so the bot's token is not sent with them.
OWN_TOKEN = re.compile(r"/(?:webhooks|interactions)/[^/?#]+/([^/?#].*)", re.IGNORECASE | re.DOTALL)
NOBODY: dict[str, list[str]] = {"parse": []}
# The paths whose body is a message, holds one in `message`, or holds one in `data`.
MESSAGE = re.compile(
    r"/(channels/[^/]+/messages(/(?!bulk-delete)[^/]+)?|lobbies/[^/]+/messages"
    r"|webhooks/[^/]+/[^/]+/messages/[^/]+)/*$",
    re.IGNORECASE,
)
EXECUTE = re.compile(r"/webhooks/+[^/]+/+[^/]+/*$", re.IGNORECASE)
THREAD = re.compile(r"/channels/[^/]+/(messages/[^/]+/)?threads/*$", re.IGNORECASE)
CALLBACK = re.compile(r"/interactions/[^/]+/[^/]+/callback/*$", re.IGNORECASE)
# It takes a text that can call everybody, and no `allowed_mentions`.
SLACK = re.compile(r"/webhooks/+[^/]+/+[^/]+/+slack/*$", re.IGNORECASE)
PAGE = 100  # the most messages that Discord gives at once
# The other lists with a `limit`, and the most each gives. One call is one request.
LIMITS = {
    "get_entitlements": 100,
    "list_pins": 50,
    "list_message_reactions_by_emoji": 100,
    "get_answer_voters": 100,
    "list_thread_members": 100,
    "list_private_archived_threads": 100,
    "list_public_archived_threads": 100,
    "thread_search": 25,
    "list_my_private_archived_threads": 100,
    "list_guild_audit_log_entries": 100,
    "list_guild_bans": 1000,
    "list_guild_members": 1000,
    "search_guild_members": 1000,
    "guild_search": 25,
    "get_guild_join_requests": 100,
    "list_guild_scheduled_event_users": 100,
    "list_guild_scheduled_event_exception_users": 100,
    "get_lobby_messages": 200,
    "get_sku_subscriptions": 100,
    "list_my_guilds": 200,
}
# Where the entries of an answer are, when it is an object with more than one list.
ENTRIES = {"list_guild_audit_log_entries": "audit_log_entries"}


class DiscordApi(Discord, OpenApiDriver):
    """Calls Discord as a bot."""

    class Config(OpenApiConfig):
        base_url: str = setting(Discord.server, doc="The address of the API.")
        auth: str = setting("bot", doc="bot, bearer or none.")
        user_agent: str = setting(
            f"DiscordBot (https://github.com/iRavenIO/skein-drivers, {VERSION})",
            doc="The name Discord sees in User-Agent; it asks for this form.",
        )

        def _check_auth(self) -> None:
            # A webhook needs no token of a bot, so `bot` may be without one until a call.
            if self.auth != "bot":
                super()._check_auth()

    config: Config
    secret_path = OWN_TOKEN
    login_paths = ("/login",)
    fresh_secrets = {
        **dict.fromkeys(
            (
                "list_channel_webhooks",
                "create_webhook",
                "get_guild_webhooks",
                "get_webhook",
                "update_webhook",
                "get_webhook_by_token",
                "update_webhook_by_token",
                "list_guild_audit_log_entries",
            ),
            ("token",),
        ),
        **dict.fromkeys(
            ("partner_sdk_token", "bot_partner_sdk_token"),
            ("access_token", "id_token", "refresh_token"),
        ),
    }

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        """A raw path that the call would refuse is refused here too."""
        super().precheck(capability, params)
        if capability in RAW:
            try:
                self._check_raw(RAW[capability], params["path"])
            except DriverError as error:
                raise unsent(self._clean(str(error))) from None

    def _check_raw(self, method: str, path: str) -> None:
        self._tell_path(path)
        if method not in ("GET", "HEAD") and SLACK.search(normal_path(path)[0].partition("?")[0]):
            raise unsent("this webhook cannot be told to mention nobody: use execute_webhook")
        raw_path(path)
        if any(char.isascii() and not char.isprintable() for char in path):
            raise unsent(f"{path!r} holds a character no address may have")

    def _tell_given(self, capability: str, params: Mapping[str, Any]) -> None:
        super()._tell_given(capability, params)
        for name in ("webhook_token", "interaction_token"):
            if params.get(name):
                self._tell(params[name])

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        if self._tell_path(url.raw_path.decode("ascii")):
            return {}
        if self.config.auth != "bot":
            return super()._auth(url)
        token = self.config.token or ""
        if not token:
            text = "this call needs the token of a bot: set SKEIN_DRIVERS__DISCORD__TOKEN"
            raise unsent(text, "auth")
        if not (token.isascii() and token.isprintable()):
            text = "the token holds a character no header may have, such as a line break"
            raise unsent(text, "auth")
        return {"Authorization": f"Bot {token}"}

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        operation = self.operations[name]
        body = given.get("body")
        if body is not None:
            body = _quiet(operation["method"], operation["path"], body)
            if name == "create_message":
                body = {**self._nonce(), **body}
            given = {**given, "body": body}
        if name == "list_messages":
            return self._messages(name, given)
        if name in LIMITS:
            return self._listed(name, given)
        return super()._operation(name, given)

    def _listed(self, name: str, given: Mapping[str, Any]) -> Any:
        """A list is asked for in full, and an answer that may be cut is said so."""
        asked = given["limit"]
        found = super()._operation(name, {**given, "limit": asked or LIMITS[name]})
        rows = entries(found, ENTRIES.get(name, ""))
        more = isinstance(found, dict) and found.get("has_more") is True
        if more or (asked is None and len(rows or []) >= LIMITS[name]):
            self._more(f"{name}: there may be more: ask for the next with before or after")
        return found

    def _messages(self, name: str, given: Mapping[str, Any]) -> Any:
        """The messages of a channel, the newest first: all, or `limit` of them, going back
        from `before`, or on from `after`. `around` is one request."""
        wanted = given["limit"]
        if sum(given[key] is not None for key in ("before", "after", "around")) > 1:
            raise unsent("list_messages takes one of before, after and around")
        if given["around"] is not None:
            found = super()._operation(name, {**given, "limit": min(wanted or PAGE, PAGE)})
            if (wanted or PAGE) >= PAGE and len(found) >= PAGE or (wanted or 0) > PAGE:
                self._more(f"around a message Discord gives {PAGE} messages at most")
            return found
        way = "after" if given["after"] is not None else "before"
        size = min(self.config.page_size or PAGE, PAGE)
        cursor, pages, seen = given[way], 0, dict[str, Any]()
        while True:
            asked = min(size, wanted - len(seen)) if wanted else size
            here = super()._operation(name, {**given, way: cursor, "limit": asked})
            pages += 1
            if not isinstance(here, list):
                raise DriverError("the answer holds no list of messages", kind="unavailable")
            new = {one["id"]: one for one in here if one["id"] not in seen}
            if here and not new:
                raise DriverError("a page of messages came again", kind="unavailable")
            seen |= new
            if len(here) < asked or (wanted and len(seen) >= wanted):
                break
            if pages >= self.config.max_pages:
                self._more(f"the channel has more than max_pages ({pages}) pages of messages")
                break
            cursor = (max if way == "after" else min)(new, key=int)
        if pages > 1:
            self.usage(pages=pages)
        return [seen[key] for key in sorted(seen, key=int, reverse=True)]

    def _raw(self, method: str, given: Mapping[str, Any]) -> Any:
        path = given["path"]
        try:
            self._check_raw(method, path)
        except DriverError as error:
            raise unsent(self._clean(str(error))) from None
        if given.get("body") is not None:
            given = {**given, "body": _quiet(method, path, given["body"])}
        return super()._raw(method, given)

    def _nonce(self) -> dict[str, Any]:
        """Discord gives the first message back for the same `nonce`, for a few minutes."""
        if not self.once_key:
            return {}
        self._keys_sent += 1
        number = f"-{self._keys_sent}" if self._keys_sent > 1 else ""
        nonce = hashlib.sha256(f"{self.once_key}{number}".encode()).hexdigest()[:25]
        return {"nonce": nonce, "enforce_nonce": True}

    def _refused(self, response: httpx.Response, shown: str) -> DriverError:
        error = super()._refused(response, shown)
        if response.status_code == 429:
            # Without it in the body, the header says it.
            with contextlib.suppress(ValueError, KeyError, TypeError):
                error.retry_after_s = float(response.json()["retry_after"])
        return error


class ScriptedDiscord(Discord, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""


def _quiet(method: str, path: str, body: Any) -> Any:
    """The body of a message with nobody to mention, unless it says who."""
    if method not in ("POST", "PATCH") or not isinstance(body, dict):
        return body
    if isinstance(body.get("payload_json"), str):
        try:
            inner = json.loads(body["payload_json"])
        except ValueError:
            raise unsent("payload_json is not JSON") from None
        return {**body, "payload_json": json.dumps(_quiet(method, path, inner))}
    at = normal_path(path)[0]  # as a server may read it
    for pattern, part in ((THREAD, "message"), (CALLBACK, "data")):
        if pattern.search(at):
            inner = body.get(part)
            return {**body, part: _nobody(inner)} if isinstance(inner, dict) else body
    if MESSAGE.search(at) or (method == "POST" and EXECUTE.search(at)):
        return _nobody(body)
    return body


def _nobody(message: dict[str, Any]) -> dict[str, Any]:
    if message.get("allowed_mentions") is not None:
        return message
    return {**message, "allowed_mentions": NOBODY}
