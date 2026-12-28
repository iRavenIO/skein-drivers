"""A server that is a process: one message on each line of its input and output."""

from __future__ import annotations

import contextlib
import json
import os
import queue
import shutil
import subprocess
import threading
import time
from collections.abc import Callable, Mapping
from pathlib import Path
from tempfile import TemporaryFile
from typing import IO, Any

from skein.sdk.driver import DriverError

from skein_drivers_mcp.errors import ServerEnded
from skein_drivers_mcp.transport import Message, messages

GRACE_S = 2.0  # after the end of its input, and again after the polite signal
MAX_READ = 1_000_000  # bytes of what a server wrote to its error output
MAX_SAID = 150  # letters of it in a message: the last ones say why it ended


class StdioTransport:
    http = False

    def __init__(
        self,
        command: str,
        args: list[str],
        folder: Path,
        environment: Mapping[str, str],
        mask: Callable[[str], str],
    ) -> None:
        self._mask = mask
        self._name = Path(command).name
        self._command, self._args = command, args
        self._folder, self._environment = folder, environment
        self._running: _Running | None = None

    def exchange(
        self,
        message: Message,
        headers: Mapping[str, str],
        timeout: float,
        accept: Callable[[Message], bool],
        reply: Callable[[Message], Message] | None,
    ) -> Message:
        running = self._started()
        if running.ended:
            raise self._gone(running, {"sent": False})
        running.write(message)
        end = time.monotonic() + timeout
        while (left := end - time.monotonic()) > 0:
            try:
                line = running.lines.get(timeout=left)
            except queue.Empty:
                break
            if line is None:
                raise self._gone(running, {})
            for found in messages(line):
                if "method" in found:
                    if reply is not None and "id" in found:
                        running.write(reply(found))
                elif accept(found):
                    return found
        raise DriverError(f"{self._name}: no answer in {timeout:g} s", kind="timeout")

    def notify(self, message: Message, headers: Mapping[str, str], timeout: float) -> None:
        self._started().write(message)

    def reset(self) -> bool:
        return False  # a process has no session

    def close(self) -> None:
        running, self._running = self._running, None
        if running is not None:
            running.stop()

    def _gone(self, running: _Running, data: dict[str, Any]) -> ServerEnded:
        """The error for a process that ended. The next call starts a new one."""
        self._running = None
        code, said = running.stop()
        said = self._mask(said)[-MAX_SAID:]  # masked before the cut
        text = f"{self._name} ended with code {code}: {said or 'it said nothing'}"
        return ServerEnded(text, kind="unavailable", data=data)

    def _started(self) -> _Running:
        if self._running is None:
            self._running = _Running(self._popen())
        return self._running

    def _popen(self) -> tuple[subprocess.Popen[bytes], IO[bytes]]:
        said = TemporaryFile()  # noqa: SIM115  # it is closed with the process
        try:
            # In the process group of the worker, so the executor stops it with the step.
            process = subprocess.Popen(
                [_program(self._command), *self._args],
                cwd=self._folder,
                env=dict(self._environment),
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=said,
            )
        except (OSError, ValueError) as error:
            said.close()
            text = f"{self._command} cannot be started: {getattr(error, 'strerror', error)}"
            raise DriverError(text, kind="invalid_request", data={"sent": False}) from None
        return process, said


class _Running:
    """A process, and a thread for each direction, so that nothing waits longer than it should.
    `lines` ends with None."""

    def __init__(self, started: tuple[subprocess.Popen[bytes], IO[bytes]]) -> None:
        self.process, self._said = started
        self.lines: queue.Queue[bytes | None] = queue.Queue()
        self._out: queue.Queue[bytes | None] = queue.Queue()
        assert self.process.stdin is not None and self.process.stdout is not None
        writer = threading.Thread(target=_send, args=(self.process.stdin, self._out), daemon=True)
        self._reader = threading.Thread(
            target=_receive, args=(self.process.stdout, self.lines), daemon=True
        )
        writer.start()
        self._reader.start()

    @property
    def ended(self) -> bool:
        """Whether no answer can come any more: the process closed its output."""
        return not self._reader.is_alive()

    def write(self, message: Message) -> None:
        self._out.put(json.dumps(message, allow_nan=False).encode() + b"\n")

    def stop(self) -> tuple[int, str]:
        """End the process: close its input, then ask, then force. Gives its code and the end of
        what it wrote to its error output."""
        self._out.put(None)
        for push in (self.process.terminate, self.process.kill):
            with contextlib.suppress(subprocess.TimeoutExpired):
                self.process.wait(GRACE_S)
                break
            push()
        code = self.process.wait()
        with self._said as stream:
            start = max(0, stream.seek(0, os.SEEK_END) - MAX_READ)
            stream.seek(start)
            said = stream.read()
        if start:  # the first line may begin in the middle of a secret
            said = said.partition(b"\n")[2]
        return code, said.decode(errors="replace").strip()


def _send(stream: IO[bytes], items: queue.Queue[bytes | None]) -> None:
    # A broken pipe says that the process is gone, and `_receive` sees that too.
    with contextlib.suppress(OSError), stream:
        for line in iter(items.get, None):
            stream.write(line)
            stream.flush()


def _receive(stream: IO[bytes], items: queue.Queue[bytes | None]) -> None:
    with contextlib.suppress(OSError), stream:
        for line in stream:
            items.put(line)
    items.put(None)


def _program(command: str) -> str:
    """The file of a command. A name is looked for in the absolute folders of PATH only, so a
    file in the folder where the server runs is never taken for it."""
    if command.startswith("/"):
        return command
    folders = [one for one in os.environ.get("PATH", "").split(os.pathsep) if os.path.isabs(one)]
    found = shutil.which(command, path=os.pathsep.join(folders))
    if found is None:
        raise ValueError("there is no such command on PATH")
    return found
