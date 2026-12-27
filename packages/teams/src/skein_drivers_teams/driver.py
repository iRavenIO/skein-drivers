"""`TeamsApi`: a webhook of the Workflows app and Microsoft Graph on the runtime of
`skein-drivers-openapi`, and `ScriptedTeams`, its fake (docs/teams.md)."""

from __future__ import annotations

import json
import logging
import threading
from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from typing import Any
from urllib.parse import quote

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_openapi import OpenApiDriver, RequestConfig, ScriptedOpenApi, login
from skein_drivers_openapi.driver import NOT_MADE, same_host
from skein_drivers_openapi.errors import kind_of, unsent, wait_of
from skein_drivers_teams.contract import Teams, refused

VERSION = "0.1.0"
GRAPH = "https://graph.microsoft.com/v1.0"
SCOPE = "https://graph.microsoft.com/.default"
PAGE = 50  # messages of one page at most
LOCAL_HOSTS = ("localhost", "127.0.0.1", "::1")
CARD = "application/vnd.microsoft.card.adaptive"
# The names under which Graph gives a secret that it has just made, or takes one back.
SECRET_NAMES = (
    "secretText",
    "secretKey",
    "clientSecret",
    "clientState",
    "password",
    "newPassword",
    "passwordBase64",
    "temporaryAccessPass",
    "passcode",
    "inviteRedeemUrl",
    "accessToken",
    "access_token",
    "refreshToken",
    "refresh_token",
    "idToken",
    "id_token",
)

_quiet = threading.local()


class _NoWebhook(logging.Filter):
    """The libraries of HTTP log the address of a request. The address of a webhook is a secret,
    so what they say while one is called is left out."""

    def filter(self, record: logging.LogRecord) -> bool:
        if getattr(_quiet, "on", False):
            record.msg, record.args = "a request to the webhook", ()
        return True


for _name in (
    "httpx2",
    "httpcore2.connection",
    "httpcore2.http11",
    "httpcore2.http2",
    "httpcore2.proxy",
):
    logging.getLogger(_name).addFilter(_NoWebhook())


@contextmanager
def _unlogged() -> Iterator[None]:
    _quiet.on = True
    try:
        yield
    finally:
        _quiet.on = False


class TeamsConfig(RequestConfig):
    """The settings: the webhook, and who asks Graph."""

    base_url: str = setting(GRAPH, doc="The address of Microsoft Graph.")
    webhook_url: str | None = setting(
        None, secret=True, doc="The whole address of a webhook of the Workflows app."
    )
    token: str | None = setting(None, secret=True, doc="A token of a person for Graph.")
    tenant: str | None = setting(None, doc="The tenant of the app, with client_secret.")
    client_id: str | None = setting(None, doc="The id of the app, with client_secret.")
    client_secret: str | None = setting(None, secret=True, doc="The secret of the app.")
    max_pages: int = setting(100, doc="Pages of one list at most; more are left out.")
    user_agent: str = setting(
        f"skein-drivers-teams/{VERSION}", doc="The name Teams sees in User-Agent."
    )

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.max_pages < 1:
            raise ValueError("max_pages is 1 or more")
        if self.webhook_url is not None and not _web(self.webhook_url):
            # The address is a secret: it is not said.
            raise ValueError("webhook_url is an https address")

    def _check_auth(self) -> None:
        if self.auth != "bearer":
            raise ValueError("auth is bearer")
        if self.client_secret:
            login.require(self, "tenant", "client_id")


def _web(address: str) -> bool:
    try:
        url = httpx.URL(address)
    except (httpx.InvalidURL, ValueError):
        return False
    secure = url.scheme == "https" or (url.scheme == "http" and url.host in LOCAL_HOSTS)
    return secure and bool(url.host) and not url.userinfo


class TeamsApi(Teams, OpenApiDriver):
    """Calls Microsoft Teams."""

    class Config(TeamsConfig):
        pass

    config: Config

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        return getattr(self, f"_do_{name}")(**given)

    def _real_path(self, path: str) -> str:
        return httpx.URL(self._base()).path.rstrip("/") + path

    # ---- the webhook ------------------------------------------------------------------------

    def _do_post_webhook(self, card: str | dict[str, Any]) -> Any:
        address = self.config.webhook_url
        if not address:
            raise unsent("post_webhook needs webhook_url: set it in the environment", "auth")
        self.secret(address)
        where = "POST the webhook"
        try:
            content = json.dumps(_message(card), allow_nan=False).encode()
        except (TypeError, ValueError, RecursionError):
            raise refused("card is no valid JSON: texts, numbers, lists and objects") from None
        try:
            with _unlogged(), self._login_client(address) as client:
                said = {"User-Agent": self.config.user_agent, "Content-Type": "application/json"}
                response = client.post(address, content=content, headers=said)
        # What the library says may hold the address, so only the kind of its error is said.
        except NOT_MADE as error:
            text = f"{where}: cannot connect ({type(error).__name__})"
            raise unsent(text, "unavailable") from None
        except httpx.TimeoutException:
            raise DriverError(f"{where}: no answer in time", kind="timeout") from None
        except (httpx.HTTPError, httpx.InvalidURL, ValueError, TypeError) as error:
            text = f"{where}: the request failed ({type(error).__name__})"
            raise DriverError(text, kind="unavailable") from None
        status = response.status_code
        self.usage(method="POST", path="/webhook", status=status)
        if status not in (200, 202):
            if 300 <= status < 400:
                kind = "auth"
            else:
                kind = kind_of(status, response.headers) if status >= 400 else "unavailable"
            raise DriverError(
                f"{where}: status {status}: see webhook_url",
                kind=kind,
                data={"status": status},
                retry_after_s=wait_of(kind, response.headers),
            )
        return {"accepted": True, "status": status}

    # ---- Graph ------------------------------------------------------------------------------

    def _login(self) -> login.Login | None:
        config = self.config
        if config.token or not config.client_secret:
            return None
        assert config.tenant and config.client_id  # `_check_auth` saw to it
        return login.ClientCredentials(config.tenant, config.client_id, config.client_secret, SCOPE)

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        if not (self.config.token or self.config.client_secret):
            text = "Graph needs token, or tenant, client_id and client_secret: set them"
            raise unsent(text, "auth")
        if not same_host(url, httpx.URL(self._base())):
            return {}
        return super()._auth(url)

    def _do_post_message(self, team: str, channel: str, text: str) -> Any:
        return self._say(f"{_channel(team, channel)}/messages", text)

    def _do_reply(self, team: str, channel: str, message: str, text: str) -> Any:
        return self._say(f"{_channel(team, channel)}/messages/{_part(message)}/replies", text)

    def _say(self, path: str, text: str) -> Any:
        if not self.config.token:
            said = (
                "Graph does not let a program post to a channel: use post_webhook with "
                "webhook_url, or the token of a person in token"
            )
            raise refused(said, "auth")
        # Plain text: nothing in it is read as HTML or as a mention.
        body = {"body": {"contentType": "text", "content": text}}
        with self._client() as client:
            response = self._send(client, "POST", self._address("", path), [], body=body)
        found = self._json(response)
        if response.status_code != 201 or not (isinstance(found, dict) and found.get("id")):
            raise self._wrong(response, "the answer does not say that the message was made")
        return {"id": found["id"]}

    def _do_messages(self, team: str, channel: str, limit: int) -> Any:
        query = [("$top", str(min(limit, PAGE)))]
        found, cut = self._list(f"{_channel(team, channel)}/messages", query, limit)
        return {"messages": found, "truncated": cut}

    def _do_channels(self, team: str) -> Any:
        found, cut = self._list(f"/teams/{_part(team)}/channels", [], None)
        return {"channels": found, "truncated": cut}

    def _list(
        self, path: str, query: list[tuple[str, str]], limit: int | None
    ) -> tuple[list[Any], bool]:
        """The entries of the pages that `@odata.nextLink` names, and whether some are left."""
        url = self._address("", path)
        found: list[Any] = []
        seen: set[str] = set()
        pages = 0
        while True:
            with self._client() as client:
                response = self._send(client, "GET", url, query)
            data = self._json(response)
            if response.status_code != 200 or not (
                isinstance(data, dict) and isinstance(data.get("value"), list)
            ):
                raise self._wrong(response, "the answer is no page of a list")
            found += data["value"]
            pages += 1
            seen.add(str(response.request.url.copy_with(query=None)))
            seen.add(str(response.request.url))
            following = data.get("@odata.nextLink")
            enough = limit is not None and len(found) >= limit
            if not following or enough:
                cut = bool(following) or (limit is not None and len(found) > limit)
                break
            if pages >= self.config.max_pages:
                self._more(f"{path} has more than max_pages ({pages}) pages: the rest is left out")
                cut = True
                break
            url, query = self._next(response, str(following)), []
            if url in seen:
                raise self._wrong(response, "the next page was read already")
        if pages > 1:
            self.usage(pages=pages)
        if cut:
            self.usage(truncated=True)
        return found[:limit], cut

    def _json(self, response: httpx.Response) -> Any:
        try:
            return response.json()
        except ValueError:
            raise self._wrong(response, "the answer is not JSON") from None

    def _wrong(self, response: httpx.Response, text: str) -> DriverError:
        shown = f"{response.request.method} {self._shown(response.request.url)}"
        return DriverError(self._clean(f"{shown}: {text}"), kind="unavailable")

    def _data(self, response: httpx.Response) -> Any:
        """A raw answer may hold a secret that Graph made: the core is told, so it is masked."""
        found = super()._data(response)
        self._tell(found)
        return found

    def _tell(self, found: Any) -> None:
        if isinstance(found, dict):
            for name, value in found.items():
                if name in SECRET_NAMES and isinstance(value, str):
                    self.secret(value)
                else:
                    self._tell(value)
        elif isinstance(found, list):
            for value in found:
                self._tell(value)


def _part(value: str) -> str:
    return quote(value, safe="")


def _channel(team: str, channel: str) -> str:
    return f"/teams/{_part(team)}/channels/{_part(channel)}"


def _message(card: str | dict[str, Any]) -> dict[str, Any]:
    """What a workflow of Teams takes. A text becomes a run of text, in which no Markdown is
    read, so nothing in it makes a link or a mention."""
    if isinstance(card, str):
        run = {"type": "TextRun", "text": card}
        card = {
            "type": "AdaptiveCard",
            "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
            "version": "1.4",
            "body": [{"type": "RichTextBlock", "inlines": [run]}],
        }
    if card["type"] == "message":
        return card
    return {"type": "message", "attachments": [{"contentType": CARD, "content": card}]}


class ScriptedTeams(Teams, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
