"""An implementation: how the driver does it."""

from skein import Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_example.contract import Example


class LocalExample(Example):
    """Echoes in-process."""

    class Config(Settings):
        prefix: str = setting("", doc="Text put in front of every answer.")

    config: Config  # the core sets it before a capability runs

    def echo(self, text: str) -> str:
        if not text:
            raise DriverError("nothing to echo", kind="invalid_request")
        assert self.log is not None and self.metrics is not None
        self.log.debug("echo", length=len(text))
        self.metrics.add("example_calls", 1)
        return f"{self.config.prefix}{text}"
