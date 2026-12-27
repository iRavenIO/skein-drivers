"""The telegram driver: a bot of Telegram."""

from skein_drivers_telegram.contract import Telegram
from skein_drivers_telegram.driver import ScriptedTelegram, TelegramApi

SKEIN_INTERFACE = 1
__version__ = "0.1.1"

__all__ = ["SKEIN_INTERFACE", "ScriptedTelegram", "Telegram", "TelegramApi", "__version__"]
