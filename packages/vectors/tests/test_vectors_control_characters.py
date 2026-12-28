"""Text from outside cannot move the cursor or change colours."""

from __future__ import annotations

import re
import sqlite3
from pathlib import Path

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_vectors import SqliteVectors

# ESC, BEL, NUL, a new line, CSI, the override of the writing direction; then text to keep.
HOSTILE = "a\x1b]0;title\x07b\x00c\nd\x9b31me\u202ef Gr\u00fc\u00dfe \U0001f469\u200d\U0001f4bb"
KEPT = "Gr\u00fc\u00dfe \U0001f469\u200d\U0001f4bb"
UNSAFE = re.compile("[\x00-\x1f\x7f-\x9f\u202e]")


def safe(text: str) -> None:
    assert not UNSAFE.search(text), repr(text)
    assert KEPT in text, repr(text)


def test_a_name_in_the_file(tmp_path: Path) -> None:
    name = HOSTILE.replace("\x00", "")  # a name in SQLite holds no NUL
    file = sqlite3.connect(tmp_path / "bad.db")
    file.execute("CREATE TABLE t (x)")
    file.execute("PRAGMA writable_schema = ON")
    file.execute("UPDATE sqlite_master SET name = ?, sql = 'no statement'", (name,))
    file.commit()
    file.close()
    with pytest.raises(DriverError) as error:
        driver_for_test(SqliteVectors, root=tmp_path).count("bad.db", "notes")
    safe(error.value.message)
