"""Secrets in the output of a command (docs/shell.md · Secrets)."""

from __future__ import annotations

import base64
import json
from collections.abc import Iterable
from urllib.parse import quote

MASK = "***"
MIN_SECRET = 4  # as in the core: a shorter one would mask half of every text
MIN_LINE = 8


def forms(secrets: Iterable[str]) -> list[str]:
    """Each secret as it can appear: itself, in base64, in an address, in JSON, and line by
    line. The longest first, so a form that contains another is replaced whole."""
    found: set[str] = set()
    for secret in secrets:
        if len(secret) < MIN_SECRET:
            continue
        raw = secret.encode(errors="surrogateescape")
        encoded = [base64.b64encode(raw).decode(), base64.urlsafe_b64encode(raw).decode()]
        found |= {secret, *encoded, *(text.rstrip("=") for text in encoded)}
        found |= {quote(raw, safe=""), json.dumps(secret)[1:-1]}
        lines = [line.strip() for line in secret.splitlines()]
        found |= {line for line in lines if len(line) >= MIN_LINE}
    return sorted(found, key=len, reverse=True)


def mask(text: str, secrets: list[str], cut: bool) -> str:
    """The text without the secrets. When the text was cut, its end can hold the first part
    of a secret; that part is left out."""
    for form in secrets:
        text = text.replace(form, MASK)
    if cut:
        parts = (n for form in secrets for n in range(1, len(form)) if text.endswith(form[:n]))
        text = text[: len(text) - max(parts, default=0)]
    return text
