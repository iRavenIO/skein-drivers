"""The contract: the tools of a server, and two ways to call one. No I/O, no HTTP package."""

import json
from typing import Any

from skein import Driver, capability
from skein.sdk.driver import DriverError


class Mcp(Driver):
    """Use the tools of an MCP server."""

    @capability(read_only=True)
    def tools(self) -> list[dict[str, Any]]:
        """Every tool, as the server describes it: `name`, `description`, `inputSchema`,
        `annotations` and more."""
        raise NotImplementedError

    @capability(read_only=True)
    def call_read(self, tool: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
        """Call a tool that the server marks as read-only, and give `text`, `data` and
        `content`. Any other tool is refused, because this call may be repeated."""
        raise NotImplementedError

    @capability()
    def call(self, tool: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
        """Call a tool and give `text`, `data` and `content`. It may change something, so it
        is never repeated."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        """A tool has a name, and its arguments are an object that JSON can hold."""
        if capability == "tools":
            return
        tool, arguments = params["tool"], params["arguments"]
        if not isinstance(tool, str) or not tool:
            raise _refused("tool is the name of a tool")
        if arguments is None:
            return
        if not isinstance(arguments, dict) or not all(isinstance(key, str) for key in arguments):
            text = 'arguments map names to values, for example {"city": "Paris"}'
            raise _refused(text)
        try:
            json.dumps(arguments, allow_nan=False)
        except (TypeError, ValueError) as error:
            text = f"the arguments of {tool} cannot be written as JSON: {error}"
            raise _refused(text) from None


def _refused(text: str) -> DriverError:
    return DriverError(text, kind="invalid_request", data={"sent": False})
