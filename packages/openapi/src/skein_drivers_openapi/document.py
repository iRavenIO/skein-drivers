"""Which operations a GraphQL document holds. This is no full parser: it reads as much as is
needed to tell a query from a mutation, and the service checks the rest. No I/O here: a
contract may import this module."""

from __future__ import annotations

import re

from skein.sdk.driver import DriverError

from skein_drivers_openapi.errors import unsent

KINDS = ("query", "mutation", "subscription")
# In this order: a comment, a block text, a text, a name, a bracket, and a quote that is left.
TOKEN = re.compile(
    r"#[^\n\r]*"
    r'|"""(?:\\"""|(?!""")[\s\S])*"""'
    r'|"(?!"")(?:\\.|[^"\\\n\r])*"'
    r"|[_0-9A-Za-z]+"
    r'|[{}()\[\]"]'
)


def operations(document: str) -> list[str]:
    """The kind of each operation, in order: `query`, `mutation` or `subscription`."""
    found: list[str] = []
    depth = 0
    start = True  # whether the next token begins a definition
    for token in TOKEN.findall(document):
        if token == '"':
            raise _unread("a text is not closed")
        if token[0] in '#"':
            continue
        if token in ("}", ")", "]"):
            depth -= 1
            if depth < 0:
                raise _unread("a bracket is not opened")
            start = start or (depth == 0 and token == "}")
            continue
        if depth == 0 and start:
            kind = "query" if token == "{" else token
            if kind != "fragment" and kind not in KINDS:
                raise _unread(f"{kind!r} begins no operation")
            if kind != "fragment":
                found.append(kind)
            start = False
        if token in ("{", "(", "["):
            depth += 1
    if depth:
        raise _unread("a bracket is not closed")
    if not found:
        raise _unread("it holds no operation")
    return found


def check(document: str, reads: bool, other: str) -> None:
    """Refuse a document that this call cannot take. A call that `reads` may be repeated, so
    nothing that changes data may pass through it; `other` is the call that takes a mutation.
    A subscription has no single answer."""
    found = operations(document)
    if "subscription" in found:
        text = "the document holds a subscription, which this driver cannot follow"
        raise unsent(text)
    if reads and "mutation" in found:
        text = f"the document holds a mutation: call {other}, which may change data"
        raise unsent(text)


def _unread(why: str) -> DriverError:
    return unsent(f"the GraphQL document cannot be used: {why}")
