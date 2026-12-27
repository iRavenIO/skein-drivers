"""The argo_workflows driver, made from the OpenAPI description of the service."""

from skein_drivers_argo_workflows.driver import ArgoWorkflowsApi, ScriptedArgoWorkflows
from skein_drivers_argo_workflows.generated import ArgoWorkflows

SKEIN_INTERFACE = 1
__version__ = "0.1.0"

__all__ = [
    "SKEIN_INTERFACE",
    "ArgoWorkflows",
    "ArgoWorkflowsApi",
    "ScriptedArgoWorkflows",
    "__version__",
]
