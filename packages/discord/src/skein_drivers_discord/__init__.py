"""The discord driver, made from the OpenAPI description of the service."""

from skein_drivers_discord.driver import DiscordApi, ScriptedDiscord
from skein_drivers_discord.generated import Discord

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["SKEIN_INTERFACE", "Discord", "DiscordApi", "ScriptedDiscord", "__version__"]
