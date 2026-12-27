"""`LinearApi`: Linear's GraphQL API on the runtime of `skein-drivers-openapi`, and
`ScriptedLinear`, its fake (docs/linear.md)."""

from __future__ import annotations

import hashlib
import time
import uuid
from collections.abc import Mapping
from typing import Any

import httpx2 as httpx
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_linear import contract
from skein_drivers_openapi import OpenApiConfig, OpenApiDriver, ScriptedOpenApi, graphql
from skein_drivers_openapi.errors import kind_of, wait_of

VERSION = "0.1.0"
MAX_PAGE = 250  # the most that Linear gives at once
# The codes of Linear that the runtime does not know.
CODES = {**graphql.CODES, "AUTHENTICATION_ERROR": "auth"}


class LinearConfig(OpenApiConfig):
    """The settings: those of every driver on the runtime."""

    base_url: str = setting(contract.Linear.server, doc="The address of the API.")
    token: str = setting(secret=True, doc="A personal API key, or an OAuth token with auth bearer.")
    auth: str = setting("header:Authorization", doc="header:Authorization for a key, or bearer.")
    page_size: int = setting(50, doc="Issues of one page. 0: as Linear likes.")
    user_agent: str = setting(
        f"skein-drivers-linear/{VERSION}", doc="The name Linear sees in User-Agent."
    )


class LinearApi(contract.Linear, OpenApiDriver):
    """Calls Linear."""

    class Config(LinearConfig):
        pass

    config: Config

    # ---- the capabilities -------------------------------------------------------------------

    def _operation(self, name: str, given: Mapping[str, Any]) -> Any:
        return getattr(self, f"_{name}")(**given)

    def _issue(self, id: str) -> Any:
        return self._ask(contract.ISSUE_QUERY, {"id": id})["issue"]

    def _issues(self, filter: dict[str, Any] | None, limit: int | None) -> Any:
        found: list[Any] = []
        after: str | None = None
        number = 0
        while True:
            number += 1
            left = limit and limit - len(found)
            sizes = [self.config.page_size or None, left]
            first = min((size for size in sizes if size), default=None)
            first = first and min(first, MAX_PAGE)
            variables = {"filter": filter, "first": first, "after": after}
            page = self._ask(contract.ISSUES_QUERY, variables)["issues"]
            found += page["nodes"]
            info = page["pageInfo"]
            if not info["hasNextPage"] or (limit and len(found) >= limit):
                break
            if number >= self.config.max_pages:
                self._more(f"more than max_pages ({number}) pages of issues: the rest is left out")
                break
            after = info.get("endCursor")
            if not after:
                text = "Linear says there is a next page, but gives no cursor for it"
                raise DriverError(text, kind="unavailable")
        if number > 1:
            self.usage(pages=number)
        return found[:limit] if limit else found

    def _create_issue(self, team: str, title: str, **fields: Any) -> Any:
        names = {"state": "stateId", "assignee": "assigneeId", "labels": "labelIds"}
        names["project"] = "projectId"
        given = {**self._id(), "teamId": self._team(team), "title": title}
        given |= {names.get(k, k): v for k, v in fields.items() if v is not None}
        return self._change(contract.CREATE_ISSUE_QUERY, {"input": given}, "issue")

    def _update_issue(self, id: str, changes: dict[str, Any]) -> Any:
        return self._change(contract.UPDATE_ISSUE_QUERY, {"id": id, "input": changes}, "issue")

    def _create_comment(self, issue: str, body: str) -> Any:
        given = {"input": {**self._id(), "issueId": issue, "body": body}}
        return self._change(contract.CREATE_COMMENT_QUERY, given, "comment")

    def _id(self) -> dict[str, str]:
        """The id of what is made, when the line has a key against doing a thing twice: Linear
        takes a UUID of the caller. A second thing of a step gets another one."""
        if not self.once_key:
            return {}
        self._keys_sent += 1
        number = f"-{self._keys_sent}" if self._keys_sent > 1 else ""
        digest = hashlib.sha256(f"{self.once_key}{number}".encode()).digest()
        return {"id": str(uuid.UUID(bytes=digest[:16], version=4))}

    def _team(self, team: str) -> str:
        """The id of a team: Linear takes only the id when an issue is opened."""
        try:
            return str(uuid.UUID(team))
        except ValueError:
            pass
        found = self._ask(contract.TEAM_QUERY, {"key": team})["teams"]["nodes"]
        if not found:
            raise DriverError(f"there is no team with the key {team!r}", kind="not_found")
        return str(found[0]["id"])

    def _change(self, document: str, variables: dict[str, Any], name: str) -> Any:
        (payload,) = self._ask(document, variables).values()
        if not payload["success"]:
            text = f"Linear answered success: false for the {name}"
            raise DriverError(text, kind="invalid_request")
        return payload[name]

    def _ask(self, document: str, variables: dict[str, Any]) -> Any:
        return graphql.ask(self, self._graphql_address(), document, variables)

    # ---- errors -----------------------------------------------------------------------------

    def _data(self, response: httpx.Response) -> Any:
        """Linear reports an error in `errors`, with status 200."""
        answer = super()._data(response)
        if isinstance(answer, dict) and answer.get("errors"):
            raise self._error(response, answer)
        return answer

    def _refused(self, response: httpx.Response, shown: str) -> DriverError:
        """And with status 400, a rate limit too."""
        try:
            answer = response.json()
        except ValueError:
            answer = None
        if isinstance(answer, dict) and answer.get("errors"):
            return self._error(response, answer)
        return super()._refused(response, shown)

    def _error(self, response: httpx.Response, answer: dict[str, Any]) -> DriverError:
        errors = answer["errors"] if isinstance(answer["errors"], list) else [answer["errors"]]
        status = response.status_code
        said, kinds = [], []
        for error in errors:
            found = error if isinstance(error, dict) else {"message": error}
            message = str(found.get("message") or "an error without a message")
            said.append(message)
            extensions = found.get("extensions")
            code = str(extensions.get("code") if isinstance(extensions, dict) else "")
            if message.startswith("Entity not found"):
                kinds.append("not_found")
            elif code.upper() in CODES:
                kinds.append(CODES[code.upper()])
        kind = kinds[0] if kinds else kind_of(status, response.headers)
        if status < 400 and not kinds:
            kind = "invalid_request"
        held: dict[str, Any] = {"status": status, "errors": errors}
        if answer.get("data") is not None:
            held["data"] = answer["data"]  # a part of a mutation may have been done
        text = self._clean(f"Linear gave an error: {'; '.join(said)}")
        return DriverError(text, kind=kind, data=held, retry_after_s=_wait(kind, response.headers))


def _wait(kind: str, headers: Mapping[str, str]) -> float | None:
    """The seconds to wait. Linear gives the time of the reset in milliseconds."""
    if kind == "rate_limit":
        for limit in ("requests", "complexity"):
            reset = headers.get(f"x-ratelimit-{limit}-reset", "")
            if headers.get(f"x-ratelimit-{limit}-remaining") == "0" and reset.isdecimal():
                return max(0.0, int(reset) / 1000 - time.time())
    return wait_of(kind, headers)


class ScriptedLinear(contract.Linear, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
