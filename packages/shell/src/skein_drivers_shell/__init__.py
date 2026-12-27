"""The shell driver: commands that the binding allows."""

from skein_drivers_shell.contract import Shell
from skein_drivers_shell.local import LocalShell

SKEIN_INTERFACE = 1
__version__ = "0.1.1"

__all__ = ["LocalShell", "SKEIN_INTERFACE", "Shell", "__version__"]
