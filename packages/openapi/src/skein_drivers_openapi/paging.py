"""How a service gives a long list in pages (docs/openapi.md · Pages)."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Page:
    """One answer: what a paging style looks at to find the next page."""

    data: Any
    links: Mapping[str, str]  # the addresses of the `Link` header, by their `rel`
    count: int  # the entries of this page
    first: int  # the entries of the first page
    number: int  # 1 for the first page
    seen: int  # the entries of all pages so far
    headers: Mapping[str, str] = field(default_factory=dict)  # of the answer; any capitals


@dataclass(frozen=True, kw_only=True)
class Paging:
    """`param` chooses a page: a caller that gives it gets that page only. `size_param` takes
    the setting `page_size`, or `max_size` when that is smaller. `items` is the dotted path of
    the list in an answer that is an object; empty means the only list the object has."""

    param: str = "page"
    size_param: str = "per_page"
    max_size: int = 0  # the largest page the service takes; 0: it says none
    items: str = ""

    def size(self, wanted: int) -> int:
        """The size of a page to ask for. 0 leaves it to the service."""
        return min(wanted, self.max_size) if self.max_size else wanted

    def start(self) -> dict[str, Any]:
        """The parameters that ask for the first page."""
        return {}

    def after(self, page: Page) -> str | dict[str, Any] | None:
        """The address of the next page, or the parameters that change, or None at the end."""
        raise NotImplementedError


@dataclass(frozen=True, kw_only=True)
class LinkPaging(Paging):
    """The `Link` header holds the address of the next page (GitHub, GitLab)."""

    def after(self, page: Page) -> str | dict[str, Any] | None:
        return page.links.get("next")


@dataclass(frozen=True, kw_only=True)
class NextPaging(Paging):
    """The answer holds the address of the next page at the dotted path `answer` (Bitbucket,
    Confluence). The runtime refuses one on another host."""

    answer: str

    def after(self, page: Page) -> str | dict[str, Any] | None:
        found = at(page.data, self.answer)
        return found if isinstance(found, str) and found else None


@dataclass(frozen=True, kw_only=True)
class CursorPaging(Paging):
    """The answer holds a cursor at the dotted path `answer`; `param` sends it back. The end is
    an answer without one, or with true at the dotted path `last`."""

    answer: str
    param: str = "cursor"
    size_param: str = "limit"
    last: str = ""

    def after(self, page: Page) -> str | dict[str, Any] | None:
        cursor = at(page.data, self.answer)
        if not cursor or (self.last and at(page.data, self.last) is True):
            return None
        return {self.param: cursor}


@dataclass(frozen=True, kw_only=True)
class OffsetPaging(Paging):
    """`param` is the number of entries before the page. The end is where the answer says it, at
    the dotted path `last` (true) or `total` (a number), or else a page that is empty."""

    param: str = "offset"
    size_param: str = "limit"
    last: str = ""
    total: str = "total"

    def after(self, page: Page) -> str | dict[str, Any] | None:
        last = at(page.data, self.last) if self.last else None
        total = at(page.data, self.total)
        if not isinstance(last, bool):
            last = isinstance(total, int) and page.seen >= total
        return None if last or page.count == 0 else {self.param: page.seen}


@dataclass(frozen=True, kw_only=True)
class PagePaging(Paging):
    """Pages have numbers. The last page is empty or shorter than the first one: a service
    may give fewer entries than `page_size` on every page."""

    begin: int = 1

    def start(self) -> dict[str, Any]:
        return {self.param: self.begin}

    def after(self, page: Page) -> str | dict[str, Any] | None:
        if page.count == 0 or page.count < page.first:
            return None
        return {self.param: self.begin + page.number}


def at(data: Any, path: str) -> Any:
    """The value at a dotted path, or None."""
    for name in path.split("."):
        data = data.get(name) if isinstance(data, dict) else None
    return data


def entries(data: Any, items: str) -> list[Any] | None:
    """The list of an answer, or None when it has none or more than one."""
    if isinstance(data, list):
        return data
    if items:
        found = at(data, items)
        return found if isinstance(found, list) else None
    lists = [v for v in data.values() if isinstance(v, list)] if isinstance(data, dict) else []
    return lists[0] if len(lists) == 1 else None
