"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

import base64
from collections.abc import Mapping
from typing import Any, ClassVar

import httpx2 as httpx
from skein import setting

from skein_drivers_confluence.generated import Confluence
from skein_drivers_openapi import (
    CursorPaging,
    NextPaging,
    OpenApiConfig,
    OpenApiDriver,
    Paging,
    ScriptedOpenApi,
)

VERSION = "0.1.0"
THUMBNAIL = "get_attachment_thumbnail_by_id"
# The next cursor stands in the field `cursor`, not in `_links`.
CURSORS = {"list_space_permission_combinations"}


class ConfluenceApi(Confluence, OpenApiDriver):
    """Calls Confluence Cloud."""

    class Config(OpenApiConfig):
        base_url: str = setting(
            doc="The address of the site: https://your-site.atlassian.net. With an OAuth token or "
            "a token with scopes: https://api.atlassian.com/ex/confluence/<cloud id>."
        )
        email: str = setting("", doc="The account of the API token. Needed with auth basic.")
        auth: str = setting(
            "basic", doc="basic (email and API token), bearer (an OAuth token) or none."
        )
        user_agent: str = setting(
            f"skein-drivers-confluence/{VERSION}", doc="The name Confluence sees in User-Agent."
        )

        def _check_auth(self) -> None:
            super()._check_auth()
            if self.auth == "basic" and not self.email:
                raise ValueError("auth basic needs an email: the account the API token belongs to")

    config: Config
    # The next page is an address in `_links.next`. 250 is the largest page.
    paging: ClassVar[Paging | None] = NextPaging(
        answer="_links.next", param="cursor", size_param="limit", max_size=250, items="results"
    )

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        if name == THUMBNAIL:
            return None
        if name in CURSORS:
            return CursorPaging(answer="cursor", max_size=250, items="results")
        return self.paging

    def _as_it_is(self, name: str, given: Mapping[str, Any]) -> bool:
        return name == THUMBNAIL

    def _answer(self, name: str, given: Mapping[str, Any]) -> Any:
        found = super()._answer(name, given)
        # The ancestors of a thing have no next page, only a limit.
        if name.endswith("_ancestors") and isinstance(found, dict):
            limit = given.get("limit") or min(self.config.page_size, 250) or 25
            if len(found.get("results") or []) >= limit:
                self._more(f"{name} gave {limit} entries, its limit: ask again from the first one")
        return found

    def _next(self, response: httpx.Response, address: str) -> str:
        # The address starts at the site. Behind the gateway a path stands before it.
        if address.startswith("/wiki/"):
            address = f"{self._base()}{address}"
        return super()._next(response, address)

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        found = super()._auth(url)  # it refuses a token that no header may have
        if self.config.auth == "basic":
            pair = f"{self.config.email}:{self.config.token}"
            self.secret(pair)  # in base64 nobody finds the token alone
            found = {"Authorization": f"Basic {base64.b64encode(pair.encode()).decode()}"}
        return found


class ScriptedConfluence(Confluence, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
