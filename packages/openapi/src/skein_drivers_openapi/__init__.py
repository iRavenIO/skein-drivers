"""Drivers made from the OpenAPI description of a service: the base class and the generator."""

from skein_drivers_openapi.driver import OpenApiConfig, OpenApiDriver, RequestConfig
from skein_drivers_openapi.methods import flags
from skein_drivers_openapi.paging import (
    CursorPaging,
    LinkPaging,
    NextPaging,
    OffsetPaging,
    Page,
    PagePaging,
    Paging,
)
from skein_drivers_openapi.scripted import ScriptedOpenApi

SKEIN_INTERFACE = 1
__version__ = "0.9.0"

__all__ = [
    "SKEIN_INTERFACE",
    "CursorPaging",
    "LinkPaging",
    "NextPaging",
    "OffsetPaging",
    "OpenApiConfig",
    "OpenApiDriver",
    "Page",
    "PagePaging",
    "Paging",
    "RequestConfig",
    "ScriptedOpenApi",
    "__version__",
    "flags",
]
