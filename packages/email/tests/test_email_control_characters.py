"""A service that is not ours cannot move the cursor or change colours in an error."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from mail_server import Rules, mail_server
from skein.sdk.driver import DriverError
from test_email import make

# ESC, BEL, NUL, a new line, CSI, the override of the writing direction, DEL; then text to keep.
HOSTILE = (
    "a\x1b]0;title\x07b\x00c\nd\x9b31me\u202ef\x7fg "
    "Gr\u00fc\u00dfe \u05e9\u05dc\u05d5\u05dd \U0001f469\u200d\U0001f4bb"
)
KEPT = "Gr\u00fc\u00dfe \u05e9\u05dc\u05d5\u05dd \U0001f469\u200d\U0001f4bb"
UNSAFE = re.compile("[\x00-\x1f\x7f-\x9f\u202e]")


def safe(text: str) -> None:
    assert not UNSAFE.search(text), repr(text)
    assert KEPT in text, repr(text)


def test_the_answer_of_the_server(tmp_path: Path) -> None:
    # A reply of SMTP is one line: a new line ends it, so it cannot be inside.
    reply = "550 " + HOSTILE.replace("\n", " ")
    with mail_server(Rules(replies={"MAIL": reply})) as server:
        mail = make(tmp_path, server.port)
        with pytest.raises(DriverError) as error:
            mail.send(["ann@example.com"], "Hello", "Text")
    safe(error.value.message)
