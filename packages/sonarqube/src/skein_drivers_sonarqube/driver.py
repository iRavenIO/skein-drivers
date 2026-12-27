"""`SonarQubeApi` on the runtime of `skein-drivers-openapi`, and `ScriptedSonarQube`, its fake."""

from __future__ import annotations

import json
from collections.abc import Mapping
from contextvars import ContextVar
from dataclasses import dataclass
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_openapi import (
    OpenApiConfig,
    OpenApiDriver,
    Page,
    Paging,
    ScriptedOpenApi,
    values,
)
from skein_drivers_openapi.paging import at
from skein_drivers_sonarqube.contract import SonarQube

VERSION = "0.1.0"
# The most entries that one search gives, over all its pages. Asking for more is refused.
LIMIT = 10_000
BESIDE = ("components", "rules", "users")
# What stands beside the entries on the pages read so far; None: no pages are joined. Each
# thread has its own.
PAGES: ContextVar[dict[str, dict[str, Any]] | None] = ContextVar(
    "skein_drivers_sonarqube_pages", default=None
)


@dataclass(frozen=True, kw_only=True)
class SonarPaging(Paging):
    """Pages `p` of `ps` entries, with the number of all in `paging.total`."""

    param: str = "p"
    size_param: str = "ps"
    max_size: int = 500

    def start(self) -> dict[str, Any]:
        return {self.param: 1}

    def after(self, page: Page) -> str | dict[str, Any] | None:
        total = _total(page.data)
        if page.count == 0 or not isinstance(total, int) or page.seen >= total:
            return None
        # A page that would end after the limit is not asked for.
        if (page.number + 1) * page.first > LIMIT:
            return None
        return {self.param: page.number + 1}


LISTS = {
    "api_issues_search": SonarPaging(items="issues"),
    "api_hotspots_search": SonarPaging(items="hotspots"),
}


class SonarQubeApi(SonarQube, OpenApiDriver):
    """Calls SonarQube Server or SonarQube Cloud."""

    class Config(OpenApiConfig):
        base_url: str = setting(
            doc="The address of the server; https://sonarcloud.io for SonarQube Cloud."
        )
        user_agent: str = setting(
            f"skein-drivers-sonarqube/{VERSION}", doc="The name the server sees in User-Agent."
        )

    config: Config
    login_paths = ("/sessions/new",)
    fresh_secrets = {
        "POST /api/user_tokens/generate": ("token",),
        "GET /api/settings/generate_secret_key": ("secretKey",),
    }

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        return LISTS.get(name)

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        sent = {key: _joined(value) for key, value in given.items() if value is not None}
        operation = self.operations[name]
        if operation["method"] == "POST":
            return super()._operation(name, {"body": sent})
        paging = LISTS.get(name)
        beside: dict[str, dict[str, Any]] | None = None
        if paging is not None and paging.param not in sent:
            beside = {}
        token = PAGES.set(beside)
        try:
            found = super()._operation(
                name, {key: sent.get(key) for key in operation.get("params", {})}
            )
        finally:
            PAGES.reset(token)
        if paging is not None and not isinstance(found, dict):
            raise DriverError(f"{name}: the answer is not a search result", kind="unavailable")
        if paging is None or beside is None:
            return found
        found.update({key: list(entries.values()) for key, entries in beside.items()})
        total = _total(found)
        if total is None:
            self._more(f"{name} names no total: there may be more than the first page")
        elif len(found.get(paging.items) or []) < total:
            self._more(
                f"{name} found {total} entries and not all were read; SonarQube gives {LIMIT} "
                "at most: ask for less, for example by file, by rule or by date"
            )
        return found

    def _data(self, response: httpx.Response) -> Any:
        """Each page has its own `components`, `rules` and `users`: keep them all, each once."""
        data = super()._data(response)
        if (beside := PAGES.get()) is not None and isinstance(data, dict):
            for name in BESIDE:
                for entry in data.get(name) or []:
                    key = entry.get("key") or entry.get("login") or json.dumps(entry)
                    beside.setdefault(name, {})[key] = entry
        return data


class ScriptedSonarQube(SonarQube, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""


def _total(data: Any) -> int | None:
    """The number of all entries: in `paging`, or beside the list."""
    found = at(data, "paging.total")
    found = at(data, "total") if found is None else found
    return found if isinstance(found, int) else None


def _joined(value: Any) -> Any:
    """The Web API takes several names as one text with commas."""
    return ",".join(map(values.text, value)) if isinstance(value, list | tuple) else value
