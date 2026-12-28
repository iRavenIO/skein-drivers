"""`TelegramApi`: the Bot API of Telegram on the runtime of `skein-drivers-openapi`, and
`ScriptedTelegram`, its fake (docs/telegram.md)."""

from __future__ import annotations

import logging
import re
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_openapi import OpenApiDriver, RequestConfig, ScriptedOpenApi, values
from skein_drivers_openapi.driver import MULTIPART, same_host
from skein_drivers_openapi.errors import kind_of, unsent
from skein_drivers_telegram.contract import Telegram

VERSION = "0.1.0"
MAX_FILE = 50 * 1000 * 1000  # what a bot may upload
SHAPE = re.compile(r"[A-Za-z0-9_:-]+")  # nothing that changes an address
IN_A_PATH = re.compile(r"/bot[^/\s\"']+")


class TelegramConfig(RequestConfig):
    """The settings: the token of the bot, and those of one request."""

    base_url: str = setting(Telegram.server, doc="The address of the Bot API.")
    token: str = setting(secret=True, doc="The token of the bot, from @BotFather.")
    auth: str = setting("path", doc="path: Telegram takes the token as a part of the path.")
    user_agent: str = setting(
        f"skein-drivers-telegram/{VERSION}", doc="The name Telegram sees in User-Agent."
    )

    def _check_auth(self) -> None:
        if self.auth != "path":
            raise ValueError("auth is path")
        if not SHAPE.fullmatch(self.token or ""):
            raise ValueError("token is needed: digits, a colon and letters, as @BotFather gives it")


class _NoToken(logging.Filter):
    """The libraries of HTTP log the address of every request and the headers of an answer, and
    the token can be in both."""

    def filter(self, record: logging.LogRecord) -> bool:
        said = record.getMessage()
        if "/bot" in said:
            record.msg, record.args = IN_A_PATH.sub("/bot***", said), ()
        return True


for _name in ("httpx2", "httpcore2.http11", "httpcore2.http2", "httpcore2.proxy"):
    logging.getLogger(_name).addFilter(_NoToken())


class TelegramApi(Telegram, OpenApiDriver):
    """Calls Telegram."""

    judges_json = True  # an error comes with status 200

    class Config(TelegramConfig):
        pass

    config: Config

    # ---- the capabilities -------------------------------------------------------------------

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        return getattr(self, f"_{name}")(**given)

    def _send_message(self, chat: int | str, text: str, **more: Any) -> Any:
        return self._post("sendMessage", {"chat_id": chat, "text": text, **more})

    def _send_document(self, chat: int | str, file: str, **more: Any) -> Any:
        try:
            path = Path(self.project_root or Path.cwd(), file)
            size = path.stat().st_size  # before the read: a large file is not held in memory
            data = path.read_bytes() if 0 < size <= MAX_FILE else b""
        except OSError as error:
            raise unsent(f"the file {file} cannot be read: {error.strerror}") from None
        if not 0 < len(data) <= MAX_FILE:
            text = f"{file} has {len(data) or size} bytes: a bot sends 1 to {MAX_FILE}"
            raise unsent(text)
        body = {"chat_id": chat, "document": (Path(file).name, data), **more}
        return self._post("sendDocument", body, MULTIPART)

    def _edit_message_text(self, chat: int | str, message: int, text: str) -> Any:
        return self._post("editMessageText", {"chat_id": chat, "message_id": message, "text": text})

    def _get_chat(self, chat: int | str) -> Any:
        return self._get("getChat", {"chat_id": chat})

    def _get_updates(self, offset: int | None, limit: int | None) -> Any:
        return self._post("getUpdates", {"offset": offset, "limit": limit})

    def _raw(self, method: str, given: Mapping[str, Any]) -> Any:
        if method == "GET":
            return self._get(given["method"], given["params"] or {})
        return self._post(given["method"], given["body"] or {})

    # ---- one method of Telegram ---------------------------------------------------------------

    def _get(self, method: str, params: Mapping[str, Any]) -> Any:
        query = [(k, values.text(v)) for k, v in params.items() if v is not None]
        return self._request("GET", method, query)

    def _post(self, method: str, body: Mapping[str, Any], media: str = "") -> Any:
        given = {k: v for k, v in body.items() if v is not None}
        return self._request("POST", method, [], given, media)

    def _request(
        self,
        verb: str,
        method: str,
        query: values.Pairs,
        body: Any = None,
        media: str = "",
    ) -> Any:
        with self._client() as client:
            url = self._address("", f"/bot{self.config.token}/{method}")
            return self._data(self._send(client, verb, url, query, body=body, media=media))

    # ---- the token in the path ----------------------------------------------------------------

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        return {}  # no header: the token is in the path

    def _shown(self, url: httpx.URL) -> str:
        return IN_A_PATH.sub("/bot***", super()._shown(url))

    def _clean(self, text: str, answer: str = "") -> str:
        return super()._clean(IN_A_PATH.sub("/bot***", text), IN_A_PATH.sub("/bot***", answer))

    def _refusal(self, url: httpx.URL) -> str:
        """The path holds the token, so no other host gets it, also after a redirect."""
        if same_host(url, httpx.URL(self._base())):
            return ""
        return "the token goes only to the host of base_url"

    # ---- answers ------------------------------------------------------------------------------

    def _data(self, response: httpx.Response) -> Any:
        answer = super()._data(response)
        if not isinstance(answer, dict) or not isinstance(answer.get("ok"), bool):
            text = f"{self._shown(response.request.url)}: this is not an answer of Telegram"
            raise DriverError(text, kind="unavailable", data={"status": response.status_code})
        if not answer["ok"]:
            raise self._error(response, answer, self._shown(response.request.url))
        return answer.get("result")

    def _refused(self, response: httpx.Response, shown: str) -> DriverError:
        try:
            answer = response.json()
        except ValueError:
            answer = None
        if isinstance(answer, dict) and answer.get("ok") is False:
            return self._error(response, answer, shown)
        return super()._refused(response, shown)

    def _error(self, response: httpx.Response, answer: dict[str, Any], shown: str) -> DriverError:
        status = response.status_code
        said = str(answer.get("description") or "an error without a description")
        kind = kind_of(status, response.headers)
        if status == 400 and "not found" in said.lower():
            kind = "not_found"
        more = answer.get("parameters")
        more = more if isinstance(more, dict) else {}
        held: dict[str, Any] = {"status": status}
        if "error_code" in answer:
            held["error_code"] = answer["error_code"]
        if "migrate_to_chat_id" in more:
            held["migrate_to_chat_id"] = more["migrate_to_chat_id"]
        wait = more.get("retry_after")
        return DriverError(
            self._clean(f"{shown}: status {status}: ", said),
            kind=kind,
            data=held,
            retry_after_s=float(wait) if isinstance(wait, int) else None,
        )


class ScriptedTelegram(Telegram, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
