"""The contract: one capability for each HTTP method. No I/O, no HTTP package."""

from typing import Any

from skein import Driver, capability


class Http(Driver):
    """Send one request to any REST API.

    `headers` go with this request only. With `full` the answer is
    `{"status": …, "headers": {…}, "body": …}`, and without it the body alone."""

    @capability(read_only=True)
    def get(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        """Read what is at an address: a path below `base_url`, or a whole address."""
        raise NotImplementedError

    @capability(read_only=True)
    def head(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        """The status and the headers of an address: `{"status": …, "headers": {…}}`. With
        `full` there is a `body` too, which is always None."""
        raise NotImplementedError

    @capability(idempotent=True)
    def put(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        body: Any = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        """Put data at an address, in place of what is there. `body` is sent as JSON."""
        raise NotImplementedError

    @capability(idempotent=True)
    def delete(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        body: Any = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        """Delete what is at an address."""
        raise NotImplementedError

    @capability()
    def post(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        body: Any = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        """Send data to an address. Sending it twice can do the thing twice."""
        raise NotImplementedError

    @capability()
    def patch(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        body: Any = None,
        headers: dict[str, str] | None = None,
        full: bool = False,
    ) -> Any:
        """Change a part of what is at an address."""
        raise NotImplementedError
