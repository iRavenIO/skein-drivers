"""The jenkins driver: jobs and builds of a Jenkins server."""

from skein_drivers_jenkins.contract import Jenkins
from skein_drivers_jenkins.driver import JenkinsApi, ScriptedJenkins

SKEIN_INTERFACE = 1
__version__ = "0.1.0"

__all__ = ["SKEIN_INTERFACE", "Jenkins", "JenkinsApi", "ScriptedJenkins", "__version__"]
