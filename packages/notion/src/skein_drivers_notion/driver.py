"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date
from typing import Any

from skein import setting

from skein_drivers_notion.generated import Notion
from skein_drivers_openapi import (
    CursorPaging,
    OpenApiConfig,
    OpenApiDriver,
    Page,
    Paging,
    ScriptedOpenApi,
)

VERSION = "0.1.0"


@dataclass(frozen=True, kw_only=True)
class NotionPaging(CursorPaging):
    """`next_cursor` goes back in `start_cursor`, until `has_more` is false."""

    answer: str = "next_cursor"
    param: str = "start_cursor"
    size_param: str = "page_size"
    max_size: int = 100
    items: str = "results"

    def after(self, page: Page) -> str | dict[str, Any] | None:
        if isinstance(page.data, dict) and page.data.get("has_more") is False:
            return None
        return super().after(page)


class NotionApi(Notion, OpenApiDriver):
    """Calls Notion."""

    class Config(OpenApiConfig):
        base_url: str = setting(Notion.server, doc="The address of the API of Notion.")
        api_version: str = setting(
            "2026-12-01", doc="The version of the API, sent in the header Notion-Version."
        )
        user_agent: str = setting(
            f"skein-drivers-notion/{VERSION}", doc="The name Notion sees in User-Agent."
        )

        def __post_init__(self) -> None:
            super().__post_init__()
            try:
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", self.api_version):
                    raise ValueError
                date.fromisoformat(self.api_version)
            except ValueError:
                raise ValueError("api_version is a date of Notion, such as 2026-12-01") from None

    config: Config

    def _headers(self) -> dict[str, str]:
        return self.headers | {"Notion-Version": self.config.api_version}

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        known = self.operations[name].get("params", {}).values()
        items = "templates" if name == "list_data_source_templates" else "results"
        return NotionPaging(items=items) if "query start_cursor" in known else None


class ScriptedNotion(Notion, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
