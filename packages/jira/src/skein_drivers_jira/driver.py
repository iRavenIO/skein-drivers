"""The driver and its fake. The contract is in `generated.py`."""

from __future__ import annotations

import base64
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, ClassVar

import httpx2 as httpx
from skein import setting

from skein_drivers_jira.generated import Jira
from skein_drivers_openapi import (
    CursorPaging,
    OffsetPaging,
    OpenApiConfig,
    OpenApiDriver,
    Page,
    Paging,
    ScriptedOpenApi,
)

VERSION = "0.1.1"
V3 = "/rest/api/3"
SIZE = "maxResults"
USERS = 1000  # a search for users looks at the first thousand


@dataclass(frozen=True, kw_only=True)
class RangePaging(Paging):
    """A page is what is left of a range of users after Jira took out those who do not fit. So a
    short or empty page is not the end, and the next range starts `step` later."""

    step: int
    param: str = "startAt"
    size_param: str = SIZE

    def after(self, page: Page) -> str | dict[str, Any] | None:
        answer = page.data if isinstance(page.data, dict) else {}
        start = page.number * (answer.get(SIZE) or self.step)
        return None if answer.get("isLast") or start >= USERS else {self.param: start}


def _tokens(items: str = "", within: str = "") -> CursorPaging:
    inside = f"{within}." if within else ""
    return CursorPaging(
        param="nextPageToken",
        size_param=SIZE,
        answer=f"{inside}nextPageToken",
        last="isLast",
        items=f"{inside}values" if within else items,
    )


def _offsets(items: str = "") -> OffsetPaging:
    return OffsetPaging(param="startAt", size_param=SIZE, last="isLast", items=items)


def _cursors(last: str) -> CursorPaging:
    return CursorPaging(
        param="cursor",
        size_param=SIZE,
        answer="nextPageCursor",
        last=last,
        items="values",
        max_size=50,
    )


# The lists that differ from the two usual kinds: `startAt`, and `nextPageToken`.
PAGES: dict[str, Paging | None] = {
    f"{V3}/auditing/record": OffsetPaging(items="records"),
    f"{V3}/issue/createmeta/{{projectIdOrKey}}/issuetypes": _offsets("issueTypes"),
    f"{V3}/issue/createmeta/{{projectIdOrKey}}/issuetypes/{{issueTypeId}}": _offsets("fields"),
    f"{V3}/plans/plan": _cursors("last"),
    f"{V3}/plans/plan/{{planId}}/team": _cursors("last"),
    f"{V3}/policies": _cursors("isLast"),
    f"{V3}/search": _offsets("issues"),
    f"{V3}/search/jql": _tokens("issues"),
    f"{V3}/statuses/{{statusId}}/project/{{projectId}}/issueTypeUsages": _tokens(
        within="issueTypes"
    ),
    f"{V3}/statuses/{{statusId}}/projectUsages": _tokens(within="projects"),
    f"{V3}/statuses/{{statusId}}/workflowUsages": _tokens(within="workflows"),
    f"{V3}/workflow/{{workflowId}}/project/{{projectId}}/issueTypeUsages": _tokens(
        within="issueTypes"
    ),
    f"{V3}/workflow/{{workflowId}}/projectUsages": _tokens(within="projects"),
    f"{V3}/workflow/{{workflowId}}/workflowSchemes": _tokens(within="workflowSchemes"),
    f"{V3}/workflowscheme/{{workflowSchemeId}}/projectUsages": _tokens(within="projects"),
    # Each page has two lists, the workflows and their statuses, so the pages are not joined.
    f"{V3}/workflows/search": None,
}
# The searches for users that take a range first and then those who fit.
RANGES = {
    f"{V3}/user/assignable/multiProjectSearch",
    f"{V3}/user/assignable/search",
    f"{V3}/user/permission/search",
    f"{V3}/user/search/query",
    f"{V3}/user/search/query/key",
    f"{V3}/user/viewissue/search",
}


class JiraConfig(OpenApiConfig):
    """The settings: those of every generated driver, and the account."""

    base_url: str = setting(
        doc="The address of the site: https://your-site.atlassian.net. With an OAuth token or a "
        "token with scopes: https://api.atlassian.com/ex/jira/<cloud id>."
    )
    email: str = setting("", doc="The account of the API token. Needed with auth basic.")
    auth: str = setting(
        "basic", doc="basic (email and API token), bearer (an OAuth token) or none."
    )
    user_agent: str = setting(
        f"skein-drivers-jira/{VERSION}", doc="The name Jira sees in User-Agent."
    )

    def _check_auth(self) -> None:
        super()._check_auth()
        if self.auth == "basic" and not self.email:
            raise ValueError("auth basic needs an email: the account the API token belongs to")


class JiraApi(Jira, OpenApiDriver):
    """Calls Jira Cloud."""

    class Config(JiraConfig):
        pass

    config: Config
    # Jira refuses an attachment and an avatar without it.
    headers: ClassVar[dict[str, str]] = {"X-Atlassian-Token": "no-check"}

    def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
        operation = self.operations[name]
        path, known = operation["path"], operation.get("params", {}).values()
        if path in PAGES:
            return PAGES[path]
        if path in RANGES:
            asked = given.get("max_results") or given.get("max_result") or self.config.page_size
            wire = SIZE if f"query {SIZE}" in known else "maxResult"
            return RangePaging(step=min(asked or 50, USERS), size_param=wire, max_size=USERS)
        if "query startAt" in known:
            return _offsets()
        return _tokens() if "query nextPageToken" in known else None

    def _auth(self, url: httpx.URL) -> dict[str, str]:
        found = super()._auth(url)  # it refuses a token that no header may have
        if self.config.auth == "basic":
            pair = f"{self.config.email}:{self.config.token}"
            self.secret(pair)  # in base64 nobody finds the token alone
            found = {"Authorization": f"Basic {base64.b64encode(pair.encode()).decode()}"}
        return found


class ScriptedJira(Jira, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
