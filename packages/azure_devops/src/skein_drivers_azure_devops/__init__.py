"""The azure_devops driver, made from the OpenAPI description of the service."""

from skein_drivers_azure_devops.driver import AzureDevopsApi, ScriptedAzureDevops
from skein_drivers_azure_devops.generated import AzureDevops

SKEIN_INTERFACE = 1
__version__ = "0.1.0"

__all__ = ["SKEIN_INTERFACE", "AzureDevops", "AzureDevopsApi", "ScriptedAzureDevops", "__version__"]
