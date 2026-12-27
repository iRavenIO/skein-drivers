"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_openapi import (
    NextPaging,
    OpenApiConfig,
    OpenApiDriver,
    Page,
    Paging,
    ScriptedOpenApi,
)
from skein_drivers_openapi.errors import unsent
from skein_drivers_openapi.paging import at
from skein_drivers_snyk.generated import Snyk

# The lists that take `limit` but answer without `links.next`: a full answer may be cut.
NO_NEXT = tuple(
    f"get_{kind}_{level}"
    for kind in ("filter_fields", "filter_values", "group_fields", "group_values")
    for level in ("group", "org", "tenant")
)
# What an answer may hold that nobody should read.
SECRETS = ("access_token", "api_key", "client_secret", "refresh_token", "token")


@dataclass(frozen=True, kw_only=True)
class SnykPaging(NextPaging):
    """`links.next` holds the address of the next page, as text or as `{"href": …}`."""

    answer: str = "links.next"
    param: str = "starting_after"
    size_param: str = "limit"
    max_size: int = 100
    items: str = "data"
    step: int = 10  # `limit` is a multiple of it

    def size(self, wanted: int) -> int:
        return max(self.step, min(wanted, self.max_size) // self.step * self.step) if wanted else 0

    def after(self, page: Page) -> str | dict[str, Any] | None:
        found = at(page.data, self.answer)
        if isinstance(found, dict):
            found = found.get("href")
        return found if isinstance(found, str) and found else None


class SnykApi(Snyk, OpenApiDriver):
    """Calls Snyk."""

    class Config(OpenApiConfig):
        base_url: str = setting(
            Snyk.server, doc="The address of the API of your region, ending in /rest."
        )
        auth: str = setting("token", doc="token: an API key. bearer: a token of OAuth.")
        api_version: str = setting(
            "2026-09-09", doc="The version of the API, sent as the parameter version."
        )

        def _check_auth(self) -> None:
            if self.auth not in ("token", "bearer", "none"):
                raise ValueError("auth is token, bearer or none")
            if self.auth != "none" and not self.token:
                raise ValueError(f"auth {self.auth} needs a token: set its variable")

        def __post_init__(self) -> None:
            super().__post_init__()
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}(~beta|~experimental)?", self.api_version):
                raise ValueError("api_version is a date of Snyk, such as 2026-09-09")

    config: Config

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        if self.config.auth != "token":
            return super()._auth(url)
        token = self.config.token or ""
        if not (token.isascii() and token.isprintable()):
            text = "the token holds a character no header may have, such as a line break"
            raise unsent(text, "auth")
        return {"Authorization": f"token {token}"}

    def _send(
        self,
        client: httpx.Client,
        method: str,
        url: str,
        query: list[tuple[str, str]],
        headers: Mapping[str, str] | None = None,
        body: Any = None,
        media: str = "",
        unsafe: bool = False,
    ) -> httpx.Response:
        # Every request says its version; the address of a next page may say it already.
        if "version" not in (name for name, _ in query) and "version=" not in url:
            if "?" in url:
                url = f"{url}&version={self.config.api_version}"
            else:
                query = [*query, ("version", self.config.api_version)]
        return super()._send(client, method, url, query, headers, body, media, unsafe)

    def _check_answer(self, response: httpx.Response, head: bytes, asked: httpx.URL) -> None:
        # The API never answers with a page: it is the sign-in of a proxy in front of it.
        if response.headers.get("content-type", "").lower().startswith("text/html"):
            shown = f"{response.request.method} {self._shown(response.request.url)}"
            text = f"{shown}: a web page came back, not the API: sign in failed"
            raise DriverError(text, kind="auth", data={"status": response.status_code})

    def _next(self, response: httpx.Response, address: str) -> str:
        # Snyk writes some addresses without the `/rest` that stands before every path.
        prefix = httpx.URL(self._base()).path.rstrip("/")
        if prefix and address.startswith("/") and not address.startswith((f"{prefix}/", "//")):
            address = prefix + address
        return super()._next(response, address)

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        if name in NO_NEXT:
            return None
        # By the name of the parameter: `query.csv starting_after` is one too.
        params = self.operations[name].get("params", {}).values()
        known = {place.partition(" ")[2] for place in params}
        if name == "get_issues_per_purl":
            return SnykPaging(param="offset")
        if "cursor" in known:
            return SnykPaging(param="cursor", size_param="size", items="data.items", step=1)
        return SnykPaging() if "starting_after" in known else None

    def _answer(self, name: str, given: Mapping[str, Any]) -> Any:
        if name not in NO_NEXT:
            return super()._answer(name, given)
        limit = given.get("limit") or SnykPaging().size(self.config.page_size) or 100
        data = super()._answer(name, {**given, "limit": limit})
        found = data.get("data") if isinstance(data, dict) else None
        if isinstance(found, list) and len(found) >= int(limit):
            self._more(f"{name} gave {len(found)} entries, as many as asked: there may be more")
        return data

    def _secret_names(self, response: httpx.Response) -> set[str]:
        return set(SECRETS)


class ScriptedSnyk(Snyk, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
