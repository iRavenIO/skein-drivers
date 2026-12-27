"""The jira driver, made from the OpenAPI description of the service."""

from skein_drivers_jira.driver import JiraApi, ScriptedJira
from skein_drivers_jira.generated import Jira

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["SKEIN_INTERFACE", "Jira", "JiraApi", "ScriptedJira", "__version__"]
