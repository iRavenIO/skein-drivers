"""What the real driver and its fake share: the methods of the contract, from its table."""

from __future__ import annotations

import inspect
import re
from collections.abc import Callable, Mapping
from typing import Any, ClassVar
from urllib.parse import unquote

from skein.sdk.driver import Driver

from skein_drivers_openapi.document import check
from skein_drivers_openapi.errors import unsent

RAW = {f"api_{m}": m.upper() for m in ("get", "head", "put", "delete", "post", "patch")}
# For a service that has GraphQL too: a document may hold a mutation, so only the second is safe.
GRAPHQL = {"graphql": "", "graphql_read": "read_only"}
DOWNLOAD = "api_download"  # `api_get` into a file
READ_ONLY = ("GET", "HEAD")
IDEMPOTENT = ("PUT", "DELETE")


def flag_of(method: str) -> str:
    """What the core may do with a call again, from the HTTP method (design D61)."""
    if method in READ_ONLY:
        return "read_only"
    return "idempotent" if method in IDEMPOTENT else ""


def forms(path: str) -> set[str]:
    """The ways in which a server may read a path: as it stands, with its letters decoded, and
    with an encoded `/` too."""

    def decoded(found: str) -> str:
        while (further := unquote(found)) != found:
            found = further
        return found

    kept = "%2F".join(decoded(part) for part in re.split("%2f", path, flags=re.IGNORECASE))
    return {_plain(path), _plain(kept), _plain(decoded(path))}


def _plain(path: str) -> str:
    """Without what many servers do not look at: empty and `-` parts, and `;` in a part."""
    parts = (part.partition(";")[0] for part in path.split("/"))
    return "/" + "/".join(part for part in parts if part not in ("", ".", "-"))


def fits(template: str, path: str) -> bool:
    """Whether a path may mean the operation of this template. It says yes when in doubt: a
    refused raw call costs nothing, a repeated one may."""
    parts = re.split(r"\{[^{}]*\}", _plain(template))
    pattern = "[^/]+".join(map(re.escape, parts)) + r"(\.\w+)?"
    return any(re.fullmatch(pattern, form, re.IGNORECASE) for form in forms(path))


def flags(contract: type[Driver]) -> dict[str, str]:
    """The flag of every capability, for the test that lists them."""
    return {
        found.name: "read_only" if found.read_only else "idempotent" if found.idempotent else ""
        for found in contract.contract().capabilities
    }


class Generated(Driver):
    """Gives a subclass of a generated contract a method for each capability; each one calls
    `_answer`. A capability written by hand in the subclass is kept."""

    # The table of the contract: capability -> method, path, params, body, server.
    operations: ClassVar[dict[str, dict[str, Any]]] = {}
    server: ClassVar[str] = ""  # the address in the description
    graphql_path: ClassVar[str] = ""  # where GraphQL is; empty: the contract has none
    path_prefix: ClassVar[str] = ""  # what stands before the paths of the table
    # Method and path of the operations that are not safe to repeat and were left out.
    left_out: ClassVar[list[list[str]]] = []

    def __init_subclass__(cls, **kwargs: Any) -> None:
        _download_rules(cls)
        for name in [*cls.operations, *RAW, DOWNLOAD, *GRAPHQL]:
            owner = next((base for base in cls.__mro__ if name in base.__dict__), None)
            if owner is not None and not issubclass(owner, Generated):
                setattr(cls, name, _method(name, owner.__dict__[name]))
        super().__init_subclass__(**kwargs)

    def _answer(self, name: str, given: Mapping[str, Any]) -> Any:
        """The answer of a capability; `given` holds every argument, with defaults."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if capability in GRAPHQL:
            check(params["query"], reads=capability == "graphql_read", other="graphql")
        elif capability in RAW and flag_of(RAW[capability]):
            self._refuse_unsafe(RAW[capability], params["path"])

    def _refuse_unsafe(self, method: str, path: str) -> None:
        """A raw call has the flag of its method, so it must not reach an operation that the
        flag is wrong for. A server answers HEAD by running what it runs for GET."""
        sent = READ_ONLY if method == "HEAD" else (method,)
        for name, row in self.operations.items():
            if (
                row.get("unsafe")
                and row["method"] in sent
                and fits(self.path_prefix + row["path"], path)
            ):
                text = f"{path!r} is not safe to repeat: call {name}"
                raise unsent(text)
        prefix = self.path_prefix
        if any(found in sent and fits(prefix + left, path) for found, left in self.left_out):
            text = f"{path!r} is not safe to repeat, and this driver leaves the operation out"
            raise unsent(text)

    def api(
        self,
        method: str,
        path: str,
        params: dict[str, Any] | None = None,
        body: Any = None,
    ) -> Any:
        """One request to any path. A step calls the capability of the method, `api_get` to
        `api_patch`, because a step may only call what it declares."""
        name = f"api_{method.lower()}"
        if name not in RAW or not hasattr(self, name):
            known = ", ".join(sent for raw, sent in RAW.items() if hasattr(self, raw))
            text = f"api knows {known or 'no method here'}, not {method!r}"
            raise unsent(text)
        given = {"path": path, "params": params, "body": body}
        if RAW[name] in READ_ONLY:
            del given["body"]
        return getattr(self, name)(**given)


def _download_rules(cls: type[Generated]) -> None:
    """`api_download` is checked as the `api_get` that it stands for: the same paths are
    refused, and the same secrets are told."""
    declared = cls.precheck
    if not hasattr(cls, DOWNLOAD) or getattr(declared, "_as_api_get", False):
        return
    first = list(inspect.signature(cls.api_get).parameters)[1]  # type: ignore[attr-defined]

    def precheck(self: Generated, capability: str, params: dict[str, Any]) -> None:
        if capability == DOWNLOAD:
            declared(self, "api_get", {first: params["path"], "params": params["query"]})
        else:
            declared(self, capability, params)

    precheck._as_api_get = True  # type: ignore[attr-defined]
    cls.precheck = precheck  # type: ignore[method-assign]


def _method(name: str, declared: Callable[..., Any]) -> Callable[..., Any]:
    """The implementation of a capability, with the signature the contract declares."""
    signature = inspect.signature(declared)

    def call(self: Generated, *args: Any, **kwargs: Any) -> Any:
        bound = signature.bind(self, *args, **kwargs)
        bound.apply_defaults()
        return self._answer(name, dict(list(bound.arguments.items())[1:]))

    call.__name__, call.__doc__ = name, declared.__doc__
    call.__dict__["__signature__"] = signature
    return call
