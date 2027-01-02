"""The `agent` driver: hand a piece of work to an agent, and come back for the result."""

from skein_drivers_agent.command import CommandAgent
from skein_drivers_agent.contract import (
    Agent,
    AgentFailure,
    AgentQuestion,
    AgentRead,
    AgentRun,
    AgentState,
)
from skein_drivers_agent.scripted import ScriptedAgent

SKEIN_INTERFACE = 1
__version__ = "0.1.0"

__all__ = [
    "SKEIN_INTERFACE",
    "Agent",
    "AgentFailure",
    "AgentQuestion",
    "AgentRead",
    "AgentRun",
    "AgentState",
    "CommandAgent",
    "ScriptedAgent",
    "__version__",
]
