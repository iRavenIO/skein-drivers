"""The contract: what the driver can do. No I/O, no provider SDK."""

from skein import Driver, capability


class Example(Driver):
    """Echo text back. Replace this with what your driver does."""

    @capability(read_only=True)
    def echo(self, text: str) -> str:
        """The text, with the configured prefix in front."""
        raise NotImplementedError
