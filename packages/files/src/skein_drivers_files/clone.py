"""A copy-on-write clone of a file, where the file system can make one."""

from __future__ import annotations

import contextlib
import ctypes
import ctypes.util
import os
import sys
from pathlib import Path

FICLONE = 0x40049409  # Linux ioctl: share the blocks of the source (Btrfs, XFS)


def _ficlone(source: Path, target: Path) -> None:
    import fcntl

    with source.open("rb") as src, target.open("wb") as dst:
        fcntl.ioctl(dst.fileno(), FICLONE, src.fileno())


def _clonefile(source: Path, target: Path) -> None:
    """macOS `clonefile(2)` from libSystem (APFS)."""
    library = ctypes.CDLL(ctypes.util.find_library("System") or "libSystem.dylib", use_errno=True)
    function = library.clonefile
    function.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int]
    if function(os.fsencode(source), os.fsencode(target), 0) != 0:
        number = ctypes.get_errno()
        raise OSError(number, os.strerror(number))


def clone(src: str | Path, dst: str | Path) -> bool:
    """Clone `src` to `dst`. True when `dst` is a copy-on-write clone of `src`; False when
    this system or file system cannot (then no file is left at `dst`)."""
    source, target = Path(src), Path(dst)
    try:
        if sys.platform == "darwin":
            _clonefile(source, target)
        elif sys.platform.startswith("linux"):
            _ficlone(source, target)
        else:
            return False
    except (OSError, AttributeError, ImportError):
        with contextlib.suppress(OSError):
            target.unlink()
        return False
    return True
