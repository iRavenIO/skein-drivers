"""`LocalShell`: starts the commands on the machine of the worker (docs/shell.md)."""

from __future__ import annotations

import codecs
import os
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryFile
from typing import IO, Any

from skein import Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_shell.contract import Shell
from skein_drivers_shell.masking import forms, mask

GRACE_S = 5.0  # between the polite signal and the one that no command can ignore
ENTRY = re.compile(r"(?!\.{1,2}$)[\w.+-]+|/[^*?\[\0]+")
VARIABLE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(:secret)?")


class LocalShell(Shell):
    """Runs the commands on the machine of the worker, without a shell."""

    class Config(Settings):
        allow_run: list[str] = setting(
            [], doc="Commands for `run`: names, or absolute paths. No patterns."
        )
        allow_read: list[str] = setting(
            [], doc="Commands for `read`: those that change nothing, whatever the arguments are."
        )
        env: list[str] = setting(
            [],
            variables=True,
            doc="The variables a command gets, by name; NAME:secret is masked in the output.",
        )
        timeout: float = setting(300.0, doc="Seconds before a command is stopped.")
        max_output: int = setting(
            1_000_000, doc="Bytes kept of stdout, and of stderr; the rest is cut off."
        )

        def __post_init__(self) -> None:
            for name, entries in (("allow_run", self.allow_run), ("allow_read", self.allow_read)):
                for entry in entries:
                    if not ENTRY.fullmatch(entry):
                        raise ValueError(
                            f"{name} holds {entry!r}: an entry is the name of a command or an "
                            "absolute path, without a pattern and without arguments"
                        )
            for entry in self.env:
                if not VARIABLE.fullmatch(entry):
                    raise ValueError(f"env holds {entry!r}: an entry is NAME or NAME:secret")
            if self.timeout <= 0 or self.max_output < 1:
                raise ValueError("timeout is above 0, and max_output is 1 or more")

    config: Config

    def run(
        self,
        command: str,
        args: list[str],
        cwd: str | None = None,
        stdin: str | None = None,
        timeout: float | None = None,
    ) -> dict[str, Any]:
        self._allowed(command, "allow_run", self.config.allow_run)
        return self._start(command, args, cwd, stdin, timeout)

    def read(
        self,
        command: str,
        args: list[str],
        cwd: str | None = None,
        stdin: str | None = None,
        timeout: float | None = None,
    ) -> dict[str, Any]:
        self._allowed(command, "allow_read", self.config.allow_read)
        return self._start(command, args, cwd, stdin, timeout)

    def _allowed(self, command: str, name: str, entries: list[str]) -> None:
        if command not in entries:
            text = f"{command!r} is not in {name} of this binding"
            raise DriverError(text, kind="invalid_request")

    def _start(
        self,
        command: str,
        args: list[str],
        cwd: str | None,
        stdin: str | None,
        timeout: float | None,
    ) -> dict[str, Any]:
        self.usage(command=command)
        environment, secrets = self._environment()
        folder = Path(self.project_root or Path.cwd(), cwd or "")
        if not folder.is_dir():
            raise DriverError(f"cwd: there is no folder {folder}", kind="invalid_request")
        limit = self.config.timeout if timeout is None else timeout
        # Files, not pipes: a child that lives on would keep a pipe open and the call waiting.
        with TemporaryFile() as out, TemporaryFile() as err:
            try:
                process = subprocess.Popen(
                    [_program(command), *args],
                    cwd=folder,
                    env=environment,
                    stdin=subprocess.DEVNULL if stdin is None else subprocess.PIPE,
                    stdout=out,
                    stderr=err,
                )
            except OSError as error:
                text = f"{command} cannot be started: {error.strerror}"
                raise DriverError(text, kind="invalid_request") from None
            try:
                process.communicate(None if stdin is None else stdin.encode(), timeout=limit)
            except subprocess.TimeoutExpired:
                text = f"{command} was stopped after {limit:g} s"
                raise DriverError(text, kind="timeout") from None
            finally:
                _stop(process)
            self.usage(code=process.returncode)
            return {
                "code": process.returncode,
                "stdout": self._text(command, "stdout", out, secrets),
                "stderr": self._text(command, "stderr", err, secrets),
            }

    def _environment(self) -> tuple[dict[str, str], list[str]]:
        """What the command gets, and what may not be seen of it."""
        found: dict[str, str] = {}
        secrets: list[str] = []
        for entry in self.config.env:
            name, _, secret = entry.partition(":")
            if name not in os.environ:
                # A run never gets here: the core looks before it starts.
                text = f"env lists {name}, which is not set in this process"
                raise DriverError(text, kind="invalid_request")
            found[name] = os.environ[name]
            if secret:
                secrets.append(found[name])
        return found, forms(secrets)

    def _text(self, command: str, name: str, file: IO[bytes], secrets: list[str]) -> str:
        size = file.seek(0, os.SEEK_END)
        file.seek(0)
        limit = self.config.max_output
        cut = size > limit
        # A letter that the cut divides is left out; other bytes that are no text become U+FFFD.
        decoder = codecs.getincrementaldecoder("utf-8")("replace")
        text = decoder.decode(file.read(limit), final=not cut)
        if cut:
            self.usage(truncated=True)
            if self.log is not None:
                self.log.warning(f"{name} was cut", command=command, bytes=size, kept=limit)
        return mask(text, secrets, cut)


def _program(command: str) -> str:
    """The file of a command. A name is looked for in the absolute folders of PATH only, so a
    file in the folder where the command runs is never taken for it."""
    if command.startswith("/"):
        return command
    folders = [one for one in os.environ.get("PATH", "").split(os.pathsep) if os.path.isabs(one)]
    found = shutil.which(command, path=os.pathsep.join(folders))
    if found is None:
        raise DriverError(f"there is no command {command} on PATH", kind="invalid_request")
    return found


def _stop(process: subprocess.Popen[bytes]) -> None:
    """End a command that still runs. It stays in the process group of the worker, so the
    executor stops it too when it stops the step."""
    if process.poll() is not None:
        return
    process.terminate()
    try:
        process.wait(GRACE_S)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait()
