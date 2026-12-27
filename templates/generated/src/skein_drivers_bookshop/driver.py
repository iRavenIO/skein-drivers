"""The driver and its fake. The contract is in `generated.py`."""

from typing import ClassVar

from skein import setting

from skein_drivers_bookshop.generated import Bookshop
from skein_drivers_openapi import OpenApiConfig, OpenApiDriver, Paging, ScriptedOpenApi


class BookshopApi(Bookshop, OpenApiDriver):
    """Calls the service."""

    class Config(OpenApiConfig):
        base_url: str = setting(Bookshop.server, doc="The address of the service.")

    config: Config
    # How the service gives a long list: LinkPaging(), CursorPaging(answer=...) or PagePaging().
    # None: every call gives one page.
    paging: ClassVar[Paging | None] = None


class ScriptedBookshop(Bookshop, ScriptedOpenApi):
    """The fake: answers from `fixtures/<capability>.json`."""
