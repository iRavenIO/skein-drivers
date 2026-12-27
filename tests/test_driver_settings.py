"""A setting of a driver stands in `config/drivers/<name>.yaml`: in `skein.toml` it is refused."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
# What the core reads in a `[drivers.<name>]` table.
KNOWN = {"use", "contract", "env", "options", "extends"}
TOML = re.compile(r"^```toml\n(.*?)^```$", re.S | re.M)
PAGES = sorted(
    str(path.relative_to(ROOT))
    for path in ROOT.rglob("*.md")
    if not {".venv", "tasks"} & set(path.relative_to(ROOT).parts)
)


@pytest.mark.parametrize("page", PAGES)
def test_no_page_puts_a_setting_of_a_driver_in_skein_toml(page: str) -> None:
    for block in TOML.findall((ROOT / page).read_text(encoding="utf-8")):
        try:
            tables = tomllib.loads(block).get("drivers", {})
        except tomllib.TOMLDecodeError:
            continue  # a part of a file, with marks for what goes in
        wrong = {f"{name}.{key}" for name, own in tables.items() for key in set(own) - KNOWN}
        assert not wrong, f"{page}: {sorted(wrong)} belongs in config/drivers/"


# A sentence that tells a person to write an address or an account in `skein.toml`.
SENDS = re.compile(r"(?:stands? in|(?:site|address|server)\b[^.\n]* in) `skein\.toml`")


@pytest.mark.parametrize("page", [p for p in PAGES if p.startswith(("packages/", "templates/"))])
def test_no_sentence_sends_a_setting_of_a_driver_to_skein_toml(page: str) -> None:
    text = (ROOT / page).read_text(encoding="utf-8")
    # The server of a model is a service, and a service has its settings there.
    assert page == "packages/local/README.md" or not SENDS.findall(text)
