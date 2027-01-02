"""The process beside a run of `CommandAgent`: `python -m skein_drivers_agent.beside <folder>`.

It starts the program, waits for it, and writes how it ended. It outlives the job that started
it, and a crash of it leaves the lock free, so that the driver can tell."""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

from skein_drivers_agent import folder as files

GRACE_S = 5.0  # between the polite signal and the one that no program can ignore
LOOK_S = 0.1
WAIT_S = 2.0  # for the lock, which somebody who only looks holds for a moment


def main(folder: Path) -> None:
    with files.held(folder, WAIT_S) as mine:
        if not mine or (folder / files.BEGUN).exists():
            return
        # The first process ends here, and the second keeps the lock. So once the driver sees
        # the first one end, the run is held or over.
        if os.fork():
            os._exit(0)
        if (folder / files.STOP).exists():
            files.write_once(folder / files.END, {"stopped": True})
            return
        task = files.read(folder / files.TASK)
        (folder / files.BEGUN).touch()
        files.write_once(folder / files.END, _run(folder, task))


def _run(folder: Path, task: dict[str, Any]) -> dict[str, Any]:
    limit = time.monotonic() + task["timeout"]
    with (
        (folder / files.IN).open("rb") as given,
        (folder / files.OUT).open("wb") as out,
        (folder / files.ERR).open("wb") as err,
    ):
        try:
            # A session of its own, so that a stop also meets what the program has started.
            process = subprocess.Popen(
                task["command"],
                cwd=task["cwd"],
                stdin=given,
                stdout=out,
                stderr=err,
                start_new_session=True,
            )
        except OSError as error:
            return {"not_started": error.strerror}
        while True:
            try:
                return {"code": process.wait(LOOK_S)}
            except subprocess.TimeoutExpired:
                pass
            if (folder / files.STOP).exists():
                _end(process)
                return {"stopped": True}
            if time.monotonic() > limit:
                _end(process)
                return {"timeout": task["timeout"]}


def _end(process: subprocess.Popen[bytes]) -> None:
    for sign in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(process.pid, sign)
        except ProcessLookupError:
            break
        try:
            process.wait(GRACE_S)
        except subprocess.TimeoutExpired:
            continue
    process.wait()


if __name__ == "__main__":
    main(Path(sys.argv[1]))
