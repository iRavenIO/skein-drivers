"""The gitlab driver, made from the OpenAPI description of the service."""

from skein_drivers_gitlab.driver import GitLabApi, ScriptedGitLab
from skein_drivers_gitlab.generated import GitLab

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["SKEIN_INTERFACE", "GitLab", "GitLabApi", "ScriptedGitLab", "__version__"]
