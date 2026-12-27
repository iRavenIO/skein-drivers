"""Compile SQLite's extension vec1 into the wheel (docs/vectors.md · The library).

Without a C compiler the package installs all the same, without the library: the driver then
says what to do when it is first used."""

from __future__ import annotations

import os
import platform
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from hatchling.builders.hooks.plugin.interface import BuildHookInterface

FLAGS = ["-O3", "-DNDEBUG", "-fPIC"]


def compile_library(vendor: Path, target: Path) -> str:
    """Build the library at `target`. The answer is what went wrong, or an empty text.

    On x86-64 the source is compiled twice, as vec1's own Makefile does: with and without AVX2.
    The library then chooses on the machine it runs on. ARM needs one build."""
    compiler = shlex.split(os.environ.get("CC", "cc"))
    x86 = platform.machine().lower() in ("x86_64", "amd64")
    parts = (
        {"vec1": []}
        if not x86
        else {
            "scalar": ["-DVEC1SIMD=SCALAR"],
            "avx2": ["-DVEC1SIMD=AVX2", "-mavx2", "-mfma"],
        }
    )
    with tempfile.TemporaryDirectory() as folder:
        objects = [str(Path(folder) / f"{name}.o") for name in parts]
        commands = [
            [*compiler, *FLAGS, *flags, "-c", str(vendor / "vec1.c"), "-o", made]
            for flags, made in zip(parts.values(), objects, strict=True)
        ]
        built = Path(folder) / target.name
        commands.append([*compiler, *objects, "-shared", "-o", str(built), "-lm", "-lpthread"])
        for command in commands:
            try:
                done = subprocess.run(command, capture_output=True, text=True, check=False)
            except OSError as error:
                return f"cannot run {compiler[0]}: {error.strerror or error}"
            if done.returncode != 0:
                return done.stderr.strip()[-500:] or f"{compiler[0]} failed"
        target.write_bytes(built.read_bytes())
    return ""


class VectorsHook(BuildHookInterface):  # type: ignore[type-arg]
    PLUGIN_NAME = "custom"

    def initialize(self, version: str, build_data: dict[str, Any]) -> None:
        root = Path(self.root)
        suffix = {"darwin": "dylib", "win32": "dll"}.get(sys.platform, "so")
        target = root / "src" / "skein_drivers_vectors" / f"vec1.{suffix}"
        target.unlink(missing_ok=True)
        problem = compile_library(root / "vendor", target)
        if problem:
            self.app.display_warning(f"vec1 was not compiled: {problem}")
            return
        build_data["artifacts"].append(str(target.relative_to(root)))
        build_data["pure_python"] = False
        build_data["infer_tag"] = True
