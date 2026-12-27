"""Reads mail addresses. An address can come from outside, such as the sender of a ticket, so
one text is one address and can never add a second one."""

from __future__ import annotations

from email.headerregistry import Address
from email.policy import SMTP
from typing import Any

from skein.sdk.driver import DriverError


def one(name: str, text: Any) -> Address:
    """The address in a text, `ann@example.com` or `Ann Lee <ann@example.com>`."""
    if isinstance(text, str) and text.isprintable():
        try:
            header: Any = SMTP.header_factory("to", text)
        except IndexError:  # Python 3.11 on an address that breaks off, such as `ann@`
            header = None
        if (
            header
            and not header.defects
            and len(header.groups) == 1
            and not header.groups[0].display_name
        ):
            found: Address = header.addresses[0]
            if found.username and found.domain and found.addr_spec.isascii():
                return found
    raise DriverError(
        f"{name} holds {text!r}, which is not one address such as ann@example.com or "
        "Ann Lee <ann@example.com>; several addresses are a list, and an address has plain "
        "letters only",
        kind="invalid_request",
        data={"sent": False},
    )


def many(name: str, given: str | list[str] | None) -> list[Address]:
    """The addresses of `to`, `cc` or `bcc`."""
    if given is None:
        return []
    return [one(name, text) for text in (given if isinstance(given, list) else [given])]
