"""`MattermostApi` on the runtime of `skein-drivers-openapi`, and `ScriptedMattermost`, its fake."""

from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_mattermost.contract import Mattermost
from skein_drivers_openapi import OpenApiConfig, OpenApiDriver, ScriptedOpenApi
from skein_drivers_openapi.errors import unsent
from skein_drivers_openapi.values import normal_path

VERSION = "0.1.0"
PAGE, MOST = 60, 200  # the entries of a page: what the server gives by itself, and at most
SINCE = 1000  # the most posts that the server gives for `since`
# The words that call many people at once.
EVERYBODY = re.compile(r"(?<![A-Za-z0-9])@(all|channel|here)(?![A-Za-z0-9])", re.IGNORECASE)


class MattermostApi(Mattermost, OpenApiDriver):
    """Calls a Mattermost server."""

    class Config(OpenApiConfig):
        base_url: str = setting(
            doc="The address of the server, such as https://chat.example.com, without /api/v4."
        )
        mentions: bool = setting(
            False, doc="Whether @all, @channel and @here in a text call people."
        )
        user_agent: str = setting(
            f"skein-drivers-mattermost/{VERSION}", doc="The name the server sees in User-Agent."
        )

    config: Config
    login_paths = ("/login",)
    # The id of an incoming webhook is all that one needs to post with it.
    secret_path = re.compile(
        r"/hooks/(?:(?:incoming|commands)/|(?!(?:incoming|outgoing|commands)(?![^/?#])))"
        r"([^/?#].*)",
        re.IGNORECASE | re.DOTALL,
    )
    fresh_secrets = {
        "POST /api/v4/users/{user_id}/tokens": ("token",),
        "GET /api/v4/hooks/outgoing": ("token",),
        "POST /api/v4/hooks/outgoing": ("token",),
        "GET /api/v4/hooks/outgoing/{hook_id}": ("token",),
        "PUT /api/v4/hooks/outgoing/{hook_id}": ("token",),
        "POST /api/v4/hooks/outgoing/{hook_id}/regen_token": ("token",),
        "GET /api/v4/hooks/incoming": ("id",),
        "POST /api/v4/hooks/incoming": ("id",),
        "GET /api/v4/hooks/incoming/{hook_id}": ("id",),
        "PUT /api/v4/hooks/incoming/{hook_id}": ("id",),
        "POST /api/v4/oauth/apps": ("client_secret",),
        "POST /api/v4/oauth/apps/{app_id}/regen_secret": ("client_secret",),
    }

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        self._tell_given(capability, params)
        super().precheck(capability, params)

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        """An incoming webhook says by its address who posts: the token stays away."""
        path = url.raw_path.decode("ascii")
        base = httpx.URL(self._base()).raw_path.decode("ascii").rstrip("/")
        below = path.removeprefix(base)  # base_url may itself hold `/api/`
        if not normal_path(below)[0].lower().startswith("/api/") and self._tell_path(below):
            return {}
        return super()._auth(url)

    def _raw(self, method: str, given: Mapping[str, Any]) -> Any:
        if method in ("POST", "PUT", "PATCH"):
            given = {**given, "body": self._quiet(given.get("body"))}
        return super()._raw(method, given)

    def _quiet(self, body: Any) -> Any:
        """Without `mentions`, no text calls everybody: a space of no width after the `@`."""
        if self.config.mentions:
            return body
        if isinstance(body, str):
            return EVERYBODY.sub("@\u200b\\1", body)
        if isinstance(body, dict):
            return {key: self._quiet(value) for key, value in body.items()}
        return [self._quiet(value) for value in body] if isinstance(body, list) else body

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        if name == "create_post":
            body = {key: value for key, value in given.items() if value is not None}
            body |= {key: self._quiet(body[key]) for key in ("message", "props") if key in body}
            return super()._operation(name, {"body": body})
        if name == "upload_file":
            return self._send_file(name, given)
        if name == "get_posts_for_channel" and given["page"] is None and given["since"] is None:
            return self._posts(name, given)
        found = super()._operation(name, given)
        if isinstance(found, dict):
            since = name == "get_posts_for_channel" and given["since"] is not None
            cut = name == "get_post_thread" and found.get("has_next")
            if cut or (since and len(found.get("order") or []) >= SINCE):
                self._more(f"{name}: there are more posts than the answer holds")
        return found

    def _posts(self, name: str, given: Mapping[str, Any]) -> Any:
        """Every page of posts as one answer. The runtime joins one list, and this answer has
        a list, `order`, and an object, `posts`."""
        size = min(given["per_page"] or self.config.page_size or PAGE, MOST)
        order: dict[str, None] = {}  # a new post moves the pages, so an id can come twice
        posts: dict[str, Any] = {}
        number = 0
        while True:
            found = super()._operation(name, {**given, "page": number, "per_page": size})
            number += 1
            if not isinstance(found, dict) or not isinstance(found.get("order"), list):
                raise DriverError("the answer holds no list of posts", kind="unavailable")
            here = found["order"]
            order.update(dict.fromkeys(here))
            posts.update(found.get("posts") or {})
            if len(here) < size:
                break
            if number >= self.config.max_pages:
                self._more(f"the channel has more than max_pages ({number}) pages of posts")
                break
        if number > 1:
            self.usage(pages=number)
        return {**found, "order": list(order), "posts": posts}

    def _send_file(self, name: str, given: Mapping[str, Any]) -> Any:
        """The file is read as it is sent, not into memory first."""
        channel = {"channel_id": given["channel_id"]}
        if given["content"] is not None:
            body = given["content"].encode()
            return super()._operation(
                name, {**channel, "filename": given["filename"], "body": body}
            )
        path = self._local(given["file"])
        try:
            handle = path.open("rb")
        except OSError as error:
            raise unsent(f"cannot read {path}: {error.strerror}") from None
        with handle:
            filename = given["filename"] or path.name
            return super()._operation(name, {**channel, "filename": filename, "body": handle})


class ScriptedMattermost(Mattermost, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
