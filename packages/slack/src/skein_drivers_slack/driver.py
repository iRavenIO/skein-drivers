"""`SlackApi`: Slack's Web API on the runtime of `skein-drivers-openapi`, and `ScriptedSlack`, its
fake (docs/slack.md)."""

from __future__ import annotations

import logging
import threading
from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_openapi import (
    CursorPaging,
    OpenApiConfig,
    OpenApiDriver,
    Paging,
    ScriptedOpenApi,
    values,
)
from skein_drivers_openapi.connection import possible_host, same_host
from skein_drivers_openapi.errors import wait_of
from skein_drivers_slack.contract import FORM, Slack
from skein_drivers_slack.errors import details, kind_of

VERSION = "0.1.1"
LISTS = {
    "conversations_history": "messages",
    "conversations_replies": "messages",
    "conversations_list": "channels",
}
_quiet = threading.local()  # set while a file is uploaded


class _NoTicket(logging.Filter):
    """The libraries of HTTP log the address of a request and the headers of an answer, and who
    has the address of an upload can send a file."""

    def filter(self, record: logging.LogRecord) -> bool:
        if getattr(_quiet, "on", False):
            record.msg, record.args = "the upload of a file", ()
        return True


for _name in ("httpx2", "connection", "http11", "http2", "proxy", "socks"):
    _full = _name if _name == "httpx2" else f"httpcore2.{_name}"
    logging.getLogger(_full).addFilter(_NoTicket())


@contextmanager
def _unlogged() -> Iterator[None]:
    _quiet.on = True
    try:
        yield
    finally:
        _quiet.on = False


class SlackConfig(OpenApiConfig):
    """The settings: those of every driver on the runtime."""

    base_url: str = setting(Slack.server, doc="The address of the Web API.")
    # Needed, because nothing works without one.
    token: str = setting(secret=True, doc="The token of the app: xoxb-... for a bot.")
    page_size: int = setting(200, doc="Entries of one page of a list. 0: as Slack likes.")
    user_agent: str = setting(
        f"skein-drivers-slack/{VERSION}", doc="The name Slack sees in User-Agent."
    )


class SlackApi(Slack, OpenApiDriver):
    """Calls Slack."""

    judges_json = True  # an error comes with status 200

    class Config(SlackConfig):
        pass

    config: Config

    # ---- one method of Slack ----------------------------------------------------------------

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        operation = self.operations[name]
        if operation["method"] == "POST":
            return self._call(operation["path"], given)
        found = super()._operation(name, {key: _joined(value) for key, value in given.items()})
        if name == "conversations_replies":  # the first message can be on every page
            found["messages"] = _once(found.get("messages") or [])
        return found

    def _raw(self, method: str, given: Mapping[str, Any]) -> Any:
        params = given["params"] or {}
        if method == "GET":
            joined = {key: _joined(value) for key, value in params.items()}
            return super()._raw(method, {"path": given["path"], "params": joined})
        body = given["body"] or {}
        if not isinstance(body, dict):
            text = "the body of a method of Slack is an object with its arguments"
            raise DriverError(text, kind="invalid_request", data={"sent": False})
        return self._call(values.raw_path(given["path"]), {**params, **body})

    def _call(self, path: str, given: Mapping[str, Any]) -> Any:
        """A method with its arguments as a form, which every method of Slack takes."""
        form = {k: values.text(_joined(v)) for k, v in given.items() if v is not None}
        with self._client() as client:
            url = self._address("", path)
            return self._data(self._send(client, "POST", url, [], body=form, media=FORM))

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        """All pages, unless the caller says how many entries, or where to go on."""
        if name not in LISTS or given["limit"] is not None or given["cursor"] is not None:
            return None
        return CursorPaging(answer="response_metadata.next_cursor", items=LISTS[name], max_size=999)

    def _data(self, response: httpx.Response) -> Any:
        """The answer. Slack reports an error with status 200, so this looks for it."""
        answer = super()._data(response)
        method = response.request.url.path.rpartition("/")[2]
        if not isinstance(answer, dict) or not isinstance(answer.get("ok"), bool):
            text = f"{method}: this is not an answer of Slack"
            raise DriverError(text, kind="unavailable", data={"status": response.status_code})
        if not answer["ok"]:
            code = str(answer.get("error") or "an error without a code")
            kind = kind_of(code)
            more = {name: answer[name] for name in ("needed", "arg") if answer.get(name)}
            raise DriverError(
                self._clean(f"{method}: ", f"{code}{details(answer)}"),
                kind=kind,
                data={"status": response.status_code, "error": code, **more},
                retry_after_s=wait_of(kind, response.headers),
            )
        if answer.get("warning") and self.log is not None:
            text = self._clean(f"{method}: Slack warns: ", str(answer["warning"]))
            self.log.warning(text.replace("%", "%%"))
        return answer

    # ---- files --------------------------------------------------------------------------------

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
        name = filename or Path(file or "").name
        data = self._read(file) if file is not None else (content or "").encode()
        if not data:
            raise DriverError(f"{name} is empty", kind="invalid_request", data={"sent": False})
        about = {"filename": name, "length": len(data)}
        about |= {"snippet_type": snippet_type, "alt_txt": alt_txt}
        try:
            ticket = self._call("/files.getUploadURLExternal", about)
            self._put(str(ticket.get("upload_url")), data)
        except DriverError as error:
            # Slack throws away a file that the last request does not name.
            raise DriverError(
                error.message,
                kind=error.kind,
                data={**error.data, "sent": False},
                retry_after_s=error.retry_after_s,
            ) from None
        shown = {
            "files": [{"id": ticket.get("file_id"), "title": title or name}],
            "channel_id": channel,
            "thread_ts": thread_ts,
            "initial_comment": initial_comment,
        }
        return self._call("/files.completeUploadExternal", shown)

    def _read(self, path: str) -> bytes:
        try:
            return Path(self.project_root or Path.cwd(), path).read_bytes()
        except OSError as error:
            text = f"the file {path} cannot be read: {error.strerror}"
            raise DriverError(text, kind="invalid_request", data={"sent": False}) from None

    def _put(self, address: str, data: bytes) -> None:
        """The file, to the address that Slack gave for it. The address is a ticket: it gets no
        token, and no message and no record holds it."""
        shown = "the upload of the file"
        try:
            url = httpx.URL(address)
        except httpx.InvalidURL:
            url = httpx.URL("")
        safe = url.scheme == "https" and url.host
        if not safe and not same_host(url, httpx.URL(self._base())):
            text = f"{shown}: Slack gave no https address for it"
            raise DriverError(text, kind="unavailable")
        if not possible_host(url):
            text = f"{shown}: Slack gave an address that is none"
            raise DriverError(text, kind="unavailable")
        headers = {
            "User-Agent": self.config.user_agent,
            "Content-Type": "application/octet-stream",
        }
        with _unlogged(), self._client() as client:
            request = client.build_request("POST", url, content=data, headers=headers)
            response = self._try(client, request, shown)
        if response.status_code >= 300:
            raise self._refused(response, shown)


class ScriptedSlack(Slack, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""


def _joined(value: Any) -> Any:
    """Slack takes a list of names as one text with commas. Any other list is JSON."""
    plain = isinstance(value, list | tuple) and value
    if plain and not any(isinstance(item, dict | list | tuple) for item in value):
        return ",".join(map(values.text, value))
    return value


def _once(messages: list[Any]) -> list[Any]:
    seen: set[Any] = set()
    found = []
    for message in messages:
        if message.get("ts") not in seen:
            seen.add(message.get("ts"))
            found.append(message)
    return found
