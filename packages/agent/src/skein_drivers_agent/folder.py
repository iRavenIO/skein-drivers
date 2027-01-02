"""The folder of one run of `CommandAgent`. The driver and the process beside it share it:

- `in`: what was asked, as the program reads it.
- `task.json`: how the program is started. With it the run exists.
- `lock`: held by the process beside the run for as long as it lives.
- `begun`: the program was started. It is never started a second time.
- `out`, `err`: what the program writes.
- `stop`: somebody has asked for the end.
- `end.json`: how the program ended. Nothing changes after it."""

from __future__ import annotations

import fcntl
import json
import os
import tempfile
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

TASK, IN, LOCK, BEGUN, OUT, ERR, STOP, END = (
    "task.json",
    "in",
    "lock",
    "begun",
    "out",
    "err",
    "stop",
    "end.json",
)


def write_once(path: Path, value: Any) -> bool:
    """Write a JSON file whole, unless it is there. It says whether this call wrote it."""
    handle, name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}-")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as file:
            json.dump(value, file, allow_nan=False)
            file.flush()
            os.fsync(file.fileno())
        try:
            os.link(name, path)
        except FileExistsError:
            return False
        return True
    finally:
        os.unlink(name)


def read(path: Path) -> Any:
    """A JSON file, or None if it is not there."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None


@contextmanager
def held(folder: Path, wait: float = 0.0) -> Iterator[bool]:
    """Try to hold the lock of a run for `wait` seconds. It gives whether that went well. A run
    that has begun is not waited for."""
    limit = time.monotonic() + wait
    with (folder / LOCK).open("a") as file:
        while True:
            try:
                fcntl.flock(file, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= limit or (folder / BEGUN).exists():
                    yield False
                    return
                time.sleep(0.02)
        yield True
