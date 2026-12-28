"""Each package that cleans a foreign text has its own copy of the characters. They are one."""

from pathlib import Path

ROOT = Path(__file__).parents[1]


def test_every_copy_is_the_same() -> None:
    copies = {
        str(path.relative_to(ROOT)): line
        for path in ROOT.glob("packages/*/src/**/*.py")
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.startswith("CONTROLS = ")
    }
    assert len(copies) >= 10, sorted(copies)
    assert len(set(copies.values())) == 1, copies
