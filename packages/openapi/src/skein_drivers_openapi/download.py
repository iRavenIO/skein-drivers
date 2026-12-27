"""A file on disk for what is downloaded (docs/openapi.md · Files).

The content goes into a part file beside the target, which only its owner can read, and the
part gets the target's name when everything is there."""

from __future__ import annotations

import hashlib
import os
import secrets
import stat
from collections.abc import Callable, Iterable
from contextvars import ContextVar
from dataclasses import dataclass
from pathlib import Path

import httpx2 as httpx

CHUNK = 1 << 20


@dataclass
class Sink:
    """Where the content of the next good answer goes, for one call of one thread."""

    take: Callable[[httpx.Response], None]
    by_name: bool = False  # a capability that downloads: no login page is told by its name
    stop: bool = False  # the file is all the call wants: nothing else is done with the answer
    part: Path | None = None  # the file that `take` writes
    last: httpx.Response | None = None  # the answer that came last
    taken: bool = False  # `take` got the answer


class Saved(BaseException):
    """The answer is in the file: what would read it as data is left out. It is no
    `Exception`, so that nothing on the way takes it for a failure."""


SINK: ContextVar[Sink | None] = ContextVar("skein_drivers_openapi_sink", default=None)
A_FILE: ContextVar[bool] = ContextVar("skein_drivers_openapi_a_file", default=False)


def new_part(target: Path) -> tuple[Path, Path]:
    """A private part file, and the file it becomes: where `target` leads when it is a link.
    The part is beside that one, whose folder is made when it is not there."""
    real = Path(os.path.realpath(target))
    real.parent.mkdir(parents=True, exist_ok=True)
    if real.is_dir():
        raise OSError("it is a folder: name a file")
    part = real.parent / f".{secrets.token_hex(12)}.part"
    os.close(os.open(part, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600))
    return part, real


def write(response: httpx.Response, part: Path, names: Iterable[str]) -> tuple[dict[str, str], int]:
    """The content of an answer into `part`: its checksums and its size."""
    digests = {name: hashlib.new(name) for name in names}
    size = 0
    with part.open("wb") as out:
        for chunk in response.iter_bytes(CHUNK):
            out.write(chunk)
            size += len(chunk)
            for digest in digests.values():
                digest.update(chunk)
    return {name: digest.hexdigest() for name, digest in digests.items()}, size


def finish(part: Path, target: Path) -> None:
    """`part` becomes `target`, with the mode of the file it replaces or of a new one."""
    os.chmod(part, _mode(target, Path(f"{part}.mode")))
    os.replace(part, target)


def _mode(target: Path, probe: Path) -> int:
    """The mode of the file that is replaced, else that of a new file by the umask, which a
    file made at `probe` shows: `os.umask` would change it for every thread."""
    if target.exists():
        return stat.S_IMODE(target.stat().st_mode)
    os.close(os.open(probe, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666))
    try:
        return stat.S_IMODE(probe.stat().st_mode)
    finally:
        probe.unlink()
