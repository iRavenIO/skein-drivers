"""The argo_cd driver, made from the OpenAPI description of the service."""

from skein_drivers_argo_cd.driver import ArgoCdApi, ScriptedArgoCd
from skein_drivers_argo_cd.generated import ArgoCd

SKEIN_INTERFACE = 1
__version__ = "0.1.0"

__all__ = ["SKEIN_INTERFACE", "ArgoCd", "ArgoCdApi", "ScriptedArgoCd", "__version__"]
