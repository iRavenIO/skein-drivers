"""A GraphQL document over HTTP, for a driver of a service that has GraphQL and for the driver
`graphql` (docs/graphql.md)."""

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any

from skein.sdk.driver import DriverError

from skein_drivers_openapi.errors import bare, wait_of

if TYPE_CHECKING:
    from skein_drivers_openapi.driver import OpenApiDriver

# GraphQL has no standard names for the kind of an error. These are the ones that services
# use, in `extensions.code` or `type`; any other one is a request that the service refused.
CODES = {
    "UNAUTHENTICATED": "auth",
    "UNAUTHORIZED": "auth",
    "FORBIDDEN": "auth",
    "INSUFFICIENT_SCOPES": "auth",
    "NOT_FOUND": "not_found",
    "RATE_LIMITED": "rate_limit",
    "RATELIMITED": "rate_limit",
    "RATE_LIMIT": "rate_limit",
    "THROTTLED": "rate_limit",
    "TIMEOUT": "timeout",
    "INTERNAL_SERVER_ERROR": "unavailable",
    "SERVICE_UNAVAILABLE": "unavailable",
}


def ask(driver: OpenApiDriver, url: str, document: str, variables: dict[str, Any] | None) -> Any:
    """The `data` of the answer. GraphQL reports an error with status 200, so this looks for it."""
    body: dict[str, Any] = {"query": document}
    if variables is not None:
        body["variables"] = variables
    with driver._client() as client:
        response = driver._send(client, "POST", url, [], body=body)
        answer = driver._data(response)
    if not isinstance(answer, dict) or not ("data" in answer or answer.get("errors")):
        text = driver._clean(f"{bare(url)}: this is not a GraphQL answer")
        raise DriverError(text, kind="unavailable", data={"status": response.status_code})
    if errors := answer.get("errors"):
        raise _failed(driver, errors, answer.get("data"), response.status_code, response.headers)
    return answer["data"]


def _failed(
    driver: OpenApiDriver, errors: Any, data: Any, status: int, headers: Mapping[str, str]
) -> DriverError:
    """An answer with errors. What the service could answer goes along in `data`: a part of a
    mutation may have been done."""
    found = errors if isinstance(errors, list) else [errors]
    kinds = [kind for error in found if (kind := _kind(error))]
    kind = kinds[0] if kinds else "invalid_request"
    said = "; ".join(_message(error) for error in found)
    held: dict[str, Any] = {"status": status, "errors": found}
    if data is not None:
        held["data"] = data
    text = driver._clean(f"the GraphQL API gave an error: {said}")
    return DriverError(text, kind=kind, data=held, retry_after_s=wait_of(kind, headers))


def _kind(error: Any) -> str | None:
    if not isinstance(error, dict):
        return None
    extensions = error.get("extensions")
    code = extensions.get("code") if isinstance(extensions, dict) else None
    names = [name.upper() for name in (code, error.get("type")) if isinstance(name, str)]
    return next((CODES[name] for name in names if name in CODES), None)


def _message(error: Any) -> str:
    found = error.get("message") if isinstance(error, dict) else error
    return found if isinstance(found, str) else "an error without a message"
