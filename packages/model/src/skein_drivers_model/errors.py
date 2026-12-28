"""Provider errors as `DriverError`, shared by every provider (docs/model.md · Errors).

The message names the provider, the model and the status code, and never the API key or the
prompt: a text from the provider is cut short and has every secret it was given removed.
"""

from __future__ import annotations

import math
import re
from collections.abc import Iterable
from datetime import datetime
from typing import Any

from skein.sdk.driver import DriverError, ModelRefusal

_KINDS = {429: "rate_limit", 408: "timeout", 401: "auth", 403: "auth"}
_BUSY = frozenset({409, 425})  # a later try can pass, as after a 5xx
PAY = "add money, or raise the limit, at the provider"
_ADMIN = "ask an administrator of the gateway to set the price"
_CEILING = "wait for the next window, or ask an administrator to raise the ceiling"
_LIMIT = "raise the limit, or wait until it starts again"
_RENEW = "renew the plan at the provider"
_OVERDUE = "pay the overdue bill at the provider"
# Answers that another try cannot change, by status and code (docs/model.md · Errors).
_FINAL: dict[tuple[int, str], str] = {
    (429, "ceiling_reached"): _CEILING,
    (503, "price_missing"): _ADMIN,
    (429, "insufficient_quota"): PAY,
    (429, "credit_balance_exhausted"): PAY,
    (429, "organization_spend_limit_exceeded"): _LIMIT,
    (429, "project_spend_limit_exceeded"): _LIMIT,
    (429, "api_key_spend_limit_exceeded"): _LIMIT,
    (429, "organization_usage_limit_exceeded"): "ask the provider for a higher usage limit",
    (429, "enforced_spend_limit_reached"): "wait for next month, or ask for a higher limit",
    (429, "exceeded_current_quota_error"): PAY,
    (429, "1113"): PAY,
    (429, "1308"): _LIMIT,
    (429, "1309"): _RENEW,
    (429, "1310"): _LIMIT,
    (429, "1311"): "choose another model, or a plan that has this one",
    (429, "1314"): _RENEW,
    (429, "1315"): "use another key: this one is for another product",
    **{(429, str(code)): _LIMIT for code in range(1316, 1322)},
    (400, "Arrearage"): PAY,
    (429, "PrepaidBillOverdue"): _OVERDUE,
    (429, "PostpaidBillOverdue"): _OVERDUE,
    (429, "CommodityNotPurchased"): "buy the workspace service at the provider",
    (429, "BudgetLimitExceeded"): "raise the budget at the provider",
}
_TIME = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d{1,9})?(Z|[+-]\d\d:\d\d)")
MAX_MESSAGE = 300
# Control characters, and the signs that turn the direction of writing. They can change what a
# terminal shows. Joiners stay, so emoji and the letters of every language stay as they are.
CONTROLS = re.compile("[\\x00-\\x1f\\x7f-\\x9f\\u061c\\u200e\\u200f\\u202a-\\u202e\\u2066-\\u2069]")
# The codes and types of an error object in an answer, besides HTTP statuses (1002, 1004: MiniMax).
_BODY_KINDS: dict[int | str, str] = {
    1002: "rate_limit",
    1004: "auth",
    "rate_limit_error": "rate_limit",
    "rate_limit_exceeded": "rate_limit",
    "authentication_error": "auth",
    "permission_error": "auth",
    "overloaded_error": "unavailable",
    "api_error": "unavailable",
}
# A message with one of these is about a value or a schema, not about a setting as such.
_ABOUT_A_VALUE = re.compile(
    r"<=|>=|\b(maximum|minimum|between|less than|greater than|at most|at least|must be|range"
    r"|schema|property|properties)\b",
    re.IGNORECASE,
)


class StatusError(DriverError):
    """A provider's answer with an error status."""

    status = 0
    said = ""  # its whole message; only searched, never shown
    param = ""  # the field the provider blames, when it says


def one_line(text: str) -> str:
    """The text on one line, without control characters. Mask it first."""
    return " ".join(CONTROLS.sub(" ", text).split())


def clean(text: str, secrets: Iterable[str] = ()) -> str:
    """`text` on one line, without any of `secrets`, cut to a short length."""
    for secret in secrets:
        # An HTTP library may quote a header with the line break of a key written out.
        for form in (secret, repr(secret)[1:-1], secret.strip()) if secret else ():
            if form:
                text = text.replace(form, "***")
    line = one_line(text)
    return line if len(line) <= MAX_MESSAGE else line[:MAX_MESSAGE] + "..."


def kind_of(status: int) -> str:
    """The core's error kind of an HTTP status (core docs/08 · Errors)."""
    if status in _BUSY or status >= 500:
        return "unavailable"
    return _KINDS.get(status, "invalid_request")


def _seconds(retry_after: str | None) -> float | None:
    """The wait of a `Retry-After` header in seconds; the header's date form is not used."""
    try:
        seconds = float(retry_after or "")
    except ValueError:
        return None
    return seconds if math.isfinite(seconds) and seconds >= 0 else None


def _time(value: Any) -> str:
    """`value` when it is a time as RFC 3339 writes it, else nothing: it is text from outside."""
    if not isinstance(value, str) or not _TIME.fullmatch(value):
        return ""
    try:
        datetime.fromisoformat(value)
    except ValueError:
        return ""
    return value


def from_status(
    provider: str,
    model: str,
    status: int,
    message: str,
    secrets: Iterable[str] = (),
    retry_after: str | None = None,
    param: str | None = None,
    body: Any = None,
    quota_is_rate: bool = False,
) -> DriverError:
    """`body` is the error object of the answer. `quota_is_rate`: the server writes
    `insufficient_quota` for a limit per minute too."""
    body = body if isinstance(body, dict) else {}
    # An SDK may quote `details` whole, so only the sentence of such an answer is shown.
    shown = str(body.get("message") or "") if "details" in body else message
    text = f"{provider} {model}: status {status}: {clean(shown, secrets)}"
    details = body.get("details")
    details = details if isinstance(details, dict) else {}
    found = (body.get("code"), body.get("type"), details.get("error_code"))
    codes = [str(code) for code in found if isinstance(code, int | str)]
    if status == 400 and "guard_refused" in codes:
        return ModelRefusal(text)
    if quota_is_rate:
        codes = [code for code in codes if code != "insufficient_quota"]
    advice = next((_FINAL[status, code] for code in codes if (status, code) in _FINAL), None)
    final = advice is not None
    if status == 402:
        advice = PAY
    resets_at = _time(details.get("resets_at"))
    if resets_at:
        text += f" (it works again at {resets_at})"
    if advice:
        text += f"; {advice}"
    error = StatusError(
        text,
        retryable=False if final else None,
        kind=kind_of(status),
        retry_after_s=None if final else _seconds(retry_after),
        data={"resets_at": resets_at} if resets_at else None,
    )
    error.status, error.said, error.param = status, message, param or ""
    return error


def names(error: DriverError, setting: str) -> bool:
    """True for a 400 that refuses the setting itself."""
    if not isinstance(error, StatusError) or error.status != 400:
        return False
    if _ABOUT_A_VALUE.search(error.said):
        return False
    if error.param:
        return setting in error.param.split(".")
    return re.search(rf"\b{re.escape(setting)}\b", error.said, re.IGNORECASE) is not None


def field(value: Any, name: str) -> Any:
    """A field of an SDK object or of a mapping; extra fields of the SDK's objects included."""
    if isinstance(value, dict):
        return value.get(name)
    found = getattr(value, name, None)
    if found is None:
        extra = getattr(value, "model_extra", None) or {}
        found = extra.get(name)
    return found


def _body_kind(code: Any) -> str | None:
    if isinstance(code, str) and code.isdecimal():
        code = int(code)
    if not isinstance(code, int | str):
        return None
    if code in _BODY_KINDS:
        return _BODY_KINDS[code]
    return kind_of(code) if isinstance(code, int) and 400 <= code < 600 else None


def check_answer(
    provider: str,
    model: str,
    answer: Any,
    name: str,
    secrets: Iterable[str] = (),
    may_be_empty: bool = False,
) -> None:
    """Raise on a status-200 answer with an `error` object, or without its `name` field."""
    error = field(answer, "error")
    if error:
        found = [_body_kind(field(error, key)) for key in ("code", "type")]
        message = str(field(error, "message") or error)
        raise DriverError(
            f"{provider} {model}: error in the answer: {clean(message, secrets)}",
            kind=next((kind for kind in found if kind), "invalid_request"),
        )
    value = field(answer, name)
    if value is None or not (value or may_be_empty):
        raise DriverError(f"{provider} {model}: the answer has no {name}", kind="invalid_request")


def not_api(provider: str, model: str) -> DriverError:
    """A status-200 body that is text or broken JSON: a web page, mostly."""
    return DriverError(
        f"{provider} {model}: the answer is not from the API (text or broken JSON); check base_url",
        kind="invalid_request",
    )


def timeout(provider: str, model: str) -> DriverError:
    return DriverError(f"{provider} {model}: the request timed out", kind="timeout")


def connection(
    provider: str, model: str, message: str = "", secrets: Iterable[str] = ()
) -> DriverError:
    detail = f": {clean(message, secrets)}" if message else ""
    return DriverError(f"{provider} {model}: connection error{detail}", kind="timeout")


def refused(provider: str, model: str, text: str, secrets: Iterable[str] = ()) -> ModelRefusal:
    return ModelRefusal(f"{provider} {model}: the model refused: {clean(text, secrets)}")


def truncated(provider: str, model: str) -> DriverError:
    return DriverError(
        f"{provider} {model}: the answer was cut at max_tokens, so the JSON is incomplete; "
        "raise max_tokens",
        kind="invalid_request",
    )


def unusable(provider: str, model: str, problem: str) -> DriverError:
    """An answer that is not JSON, or does not fit the schema. The step's retry asks again;
    with this kind the core does not repeat the call by itself."""
    return DriverError(
        f"{provider} {model}: {one_line(problem)}", retryable=True, kind="invalid_request"
    )
