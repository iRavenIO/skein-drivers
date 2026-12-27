"""The driver and its fake. The contract is in `contract.py`."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from skein import setting

from skein_drivers_openapi import OpenApiConfig, OpenApiDriver, Page, Paging, ScriptedOpenApi
from skein_drivers_youtrack.contract import YouTrack

VERSION = "0.1.0"


@dataclass(frozen=True, kw_only=True)
class SkipPaging(Paging):
    """`$skip` is the number of entries before the page. The answer is a bare list, so the end
    is a page that is empty or shorter than the first one."""

    param: str = "$skip"
    size_param: str = "$top"

    def after(self, page: Page) -> str | dict[str, Any] | None:
        if page.count == 0 or page.count < page.first:
            return None
        return {self.param: page.seen}


class YouTrackApi(YouTrack, OpenApiDriver):
    """Calls YouTrack, in the cloud or on one's own server."""

    class Config(OpenApiConfig):
        base_url: str = setting(
            doc="The address of the installation, without /api: https://example.youtrack.cloud, "
            "or one that ends in /youtrack."
        )
        user_agent: str = setting(
            f"skein-drivers-youtrack/{VERSION}", doc="The name YouTrack sees in User-Agent."
        )

    config: Config

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        # A caller who gives `top` asks for that many, not for every page of that size.
        if "$skip" not in str(self.operations[name]) or given.get("top") is not None:
            return None
        return SkipPaging()


class ScriptedYouTrack(YouTrack, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
