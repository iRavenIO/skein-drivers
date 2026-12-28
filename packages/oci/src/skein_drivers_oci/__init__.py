"""The oci driver: images of a container registry."""

from skein_drivers_oci.contract import Oci
from skein_drivers_oci.driver import OciApi, ScriptedOci

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["SKEIN_INTERFACE", "Oci", "OciApi", "ScriptedOci", "__version__"]
