"""Provider errors as `DriverError`, shared by every provider (docs/model.md · Errors).

The message names the provider, the model and the status code, and never the API key or the
prompt: a text from the provider is cut short and has every secret it was given removed.
"""

from __future__ import annotations

from collections.abc import Iterable

from skein.sdk.driver import DriverError

RETRYABLE_STATUS = frozenset({408, 409, 425, 429})
MAX_MESSAGE = 300


def clean(text: str, secrets: Iterable[str] = ()) -> str:
    """`text` on one line, without any of `secrets`, cut to a short length."""
    for secret in secrets:
        if secret:
            text = text.replace(secret, "***")
    one_line = " ".join(text.split())
    return one_line if len(one_line) <= MAX_MESSAGE else one_line[:MAX_MESSAGE] + "..."


def retryable(status: int) -> bool:
    """429, 5xx, and the rest that a later try can fix (408, 409, 425) are retryable; every
    other status, 400, 401, 403, 404, 422 included, is not."""
    return status in RETRYABLE_STATUS or status >= 500


def from_status(
    provider: str, model: str, status: int, message: str, secrets: Iterable[str] = ()
) -> DriverError:
    return DriverError(
        f"{provider} {model}: status {status}: {clean(message, secrets)}",
        retryable=retryable(status),
    )


def timeout(provider: str, model: str) -> DriverError:
    return DriverError(f"{provider} {model}: the request timed out", retryable=True)


def connection(
    provider: str, model: str, message: str = "", secrets: Iterable[str] = ()
) -> DriverError:
    detail = f": {clean(message, secrets)}" if message else ""
    return DriverError(f"{provider} {model}: connection error{detail}", retryable=True)


def refused(provider: str, model: str, text: str, secrets: Iterable[str] = ()) -> DriverError:
    return DriverError(
        f"{provider} {model}: the model refused: {clean(text, secrets)}", retryable=False
    )


def truncated(provider: str, model: str) -> DriverError:
    return DriverError(
        f"{provider} {model}: the answer was cut at max_tokens, so the JSON is incomplete; "
        "raise max_tokens",
        retryable=False,
    )


def unusable(provider: str, model: str, problem: str) -> DriverError:
    """An answer that is not JSON, or does not fit the schema: asking again can fix it."""
    return DriverError(f"{provider} {model}: {problem}", retryable=True)
