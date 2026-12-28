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
    # The others leave it to `self.excerpt` of the core.
    assert sorted(Path(name).parts[1] for name in copies) == [
        "files",
        "forecast",
        "local",
        "model",
        "openapi",
        "s3",
        "vectors",
    ]
    assert len(set(copies.values())) == 1, copies
