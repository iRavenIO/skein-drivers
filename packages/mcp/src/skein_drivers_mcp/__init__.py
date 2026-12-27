"""The mcp driver: the tools of any MCP server."""

from skein_drivers_mcp.contract import Mcp
from skein_drivers_mcp.driver import McpClient

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = [
    "Mcp",
    "McpClient",
    "SKEIN_INTERFACE",
    "__version__",
]
