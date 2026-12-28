"""Text from outside cannot move the cursor or change colours."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from skein.sdk.driver import DriverError

from skein_drivers_files import LocalFiles

# ESC, BEL, NUL, a new line, CSI, the override of the writing direction; then text to keep.
HOSTILE = "a\x1b]0;title\x07b\x00c\nd\x9b31me\u202ef Gr\u00fc\u00dfe \U0001f469\u200d\U0001f4bb"
KEPT = "Gr\u00fc\u00dfe \U0001f469\u200d\U0001f4bb"
UNSAFE = re.compile("[\x00-\x1f\x7f-\x9f\u202e]")


def safe(text: str) -> None:
    assert not UNSAFE.search(text), repr(text)
    assert KEPT in text, repr(text)


def test_a_parser_that_quotes_the_file(local_files: LocalFiles, tmp_path: Path) -> None:
    target = tmp_path / "bad.json"
    target.write_text('{"a": \x1b]0;title\x07\u202e}', encoding="utf-8")
    with pytest.raises(DriverError) as error:
        list(local_files.rows("bad.json"))
    assert not UNSAFE.search(error.value.message), repr(error.value.message)
