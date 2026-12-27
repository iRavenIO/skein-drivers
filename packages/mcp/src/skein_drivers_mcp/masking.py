"""Secrets in what a server says (docs/mcp.md · Secrets)."""

from __future__ import annotations

import base64
import json
from collections.abc import Callable, Iterable
from typing import Any
from urllib.parse import quote

MASK = "***"
MIN_SECRET = 4  # as in the core: a shorter one would mask half of every text
MIN_LINE = 8


def masker(secrets: Iterable[str]) -> Callable[[Any], Any]:
    """A function that takes the secrets out of a JSON value: each as itself, in base64, in an
    address, in JSON, and line by line."""
    found: set[str] = set()
    for secret in secrets:
        if len(secret) < MIN_SECRET:
            continue
        raw = secret.encode(errors="surrogateescape")
        texts = [base64.b64encode(raw).decode(), base64.urlsafe_b64encode(raw).decode()]
        found |= {secret, *texts, *(text.rstrip("=") for text in texts)}
        found |= {quote(raw, safe=""), json.dumps(secret)[1:-1]}
        found |= {line for line in map(str.strip, secret.splitlines()) if len(line) >= MIN_LINE}
    # The longest first, so a form that contains another is replaced whole.
    forms = sorted(found, key=len, reverse=True)

    def mask(value: Any) -> Any:
        if isinstance(value, str):
            for form in forms:
                value = value.replace(form, MASK)
            return value
        if isinstance(value, list):
            return [mask(item) for item in value]
        if isinstance(value, dict):
            return {mask(key): mask(item) for key, item in value.items()}
        return value

    return mask if forms else lambda value: value
