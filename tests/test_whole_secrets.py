"""A secret is masked before a text is made short, so no message shows a part of one. Every driver
leaves both to `self.excerpt` of the core."""

from __future__ import annotations

import ast
import json
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any
from urllib.parse import quote

import pytest
from skein.env.masking import Masker
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_decide.typesafe import TypeSafeDecide
from skein_drivers_email import SmtpEmail
from skein_drivers_forecast import LocalForecast
from skein_drivers_mcp import McpClient
from skein_drivers_model.openai import OpenAIModel
from skein_drivers_openapi import OpenApiDriver
from skein_drivers_telegram import TelegramApi

ROOT = Path(__file__).resolve().parent.parent
OWN = 'qJ7"vX/2 kW<9zR>4'
OF_ANOTHER = 'tB5"hN/8 mL<3cY>6'
FORMS: list[Callable[[str], str]] = [
    str,
    lambda secret: json.dumps(secret)[1:-1],
    lambda secret: quote(secret, safe=""),
    lambda secret: json.dumps(json.dumps(secret))[1:-1],
]
# The files that cut a text themselves, and why no part of a secret can be left there.
MAY_CUT = {
    "openapi/src/skein_drivers_openapi/errors.py",  # compares with the text that is masked whole
    "mcp/src/skein_drivers_mcp/stdio.py",  # takes the end of a text that is masked whole
}


def _made(cls: type[Any], name: str, root: Path, settings: dict[str, Any], field: str) -> Any:
    # Telegram takes no other kind of token; its driver is told OWN as a secret it made.
    value = "123456:" + "A" * 35 if name == "telegram" else OWN
    environ = {f"SKEIN_DRIVERS__{name.upper()}__{field}": value}
    driver = driver_for_test(cls, root, settings, environ)
    _in_a_job(driver)
    driver.secret(OWN)
    return driver


def _in_a_job(driver: Any) -> None:
    """As the worker does it: one masker knows every secret of the job."""
    masker = Masker([OWN, OF_ANOTHER])
    driver.job_excerpt = masker.excerpt
    driver.hide_with(masker.add)


def _cleaners(root: Path) -> dict[str, Callable[[str], str]]:
    pets = _made(OpenApiDriver, "generated", root, {"base_url": "http://a.invalid"}, "TOKEN")
    bot = _made(TelegramApi, "telegram", root, {}, "TOKEN")
    mail = {"host": "a.invalid", "from_address": "a@a.invalid", "username": "u"}
    return {
        "openapi": pets._clean,
        "openapi, an answer": lambda text: pets._clean("GET /x: status 500: ", text),
        "telegram": lambda text: bot._clean("getMe: ", text),
        "decide": _made(TypeSafeDecide, "decide", root, {"model": "m"}, "API_KEY")._clean,
        "email": _made(SmtpEmail, "email", root, mail, "PASSWORD")._clean,
        "model": _made(OpenAIModel, "model", root, {"model": "m"}, "API_KEY")._excerpt,
    }


NAMES = ["openapi", "openapi, an answer", "telegram", "decide", "email", "model"]


def _parts(secret: str) -> set[str]:
    return {secret[at : at + 3] for at in range(len(secret) - 2)}


@pytest.mark.parametrize("secret", [OWN, OF_ANOTHER], ids=["own", "of another driver"])
@pytest.mark.parametrize("name", NAMES)
def test_no_part_of_a_secret_at_any_place(tmp_path: Path, name: str, secret: str) -> None:
    clean = _cleaners(tmp_path)[name]
    for form in FORMS:
        written = form(secret)
        parts = _parts(secret)
        for at in [*range(255, 305), *range(3960, 4005)]:
            # The blanks become one, so what a cut in the long text leaves would be seen.
            before = "e" * at if at < 1000 else "e" + " " * (at - 1)
            shown = clean(f"{before} {written} and more " + "z" * 400)
            assert not any(part in shown for part in parts), (at, written, shown[-40:])


def test_a_secret_that_begins_with_another_one(tmp_path: Path) -> None:
    driver = _made(OpenApiDriver, "generated", tmp_path, {"base_url": "http://a.invalid"}, "TOKEN")
    driver.secret("short-one")
    driver.secret("short-one-and-its-rest")
    assert driver._clean("it says short-one-and-its-rest now") == "it says *** now"


def test_the_error_of_a_forecast_server(tmp_path: Path) -> None:
    settings = {"base_url": "http://127.0.0.1:1"}
    driver: Any = driver_for_test(LocalForecast, tmp_path, settings, {})
    driver.job_excerpt = Masker([OF_ANOTHER]).excerpt
    for at in range(270, 305):
        said = json.dumps({"error": "e" * at + f" {OF_ANOTHER}"}).encode()
        message = driver._refused(500, said).message
        assert not any(part in message for part in _parts(OF_ANOTHER)), message[-40:]


SERVER = """
import os, sys
sys.stderr.write(os.environ["SAYS"].replace("|", chr(10)))
sys.exit(3)
"""


def _ended(root: Path, says: str, monkeypatch: pytest.MonkeyPatch) -> str:
    monkeypatch.setenv("SAYS", says)
    monkeypatch.setenv("KEY", OWN)
    settings = {"command": sys.executable, "args": ["-c", SERVER], "env": ["SAYS", "KEY:secret"]}
    driver: Any = driver_for_test(McpClient, root, settings, {})
    _in_a_job(driver)
    with pytest.raises(DriverError) as error:
        driver.tools()
    return error.value.message


@pytest.mark.parametrize("secret", [OWN, OF_ANOTHER], ids=["own", "of another driver"])
def test_the_last_words_of_a_tool_server(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, secret: str
) -> None:
    for rest in (128, 135, 142, 149):
        message = _ended(tmp_path, f"it said {secret}" + "e" * rest, monkeypatch)
        assert "eee" in message
        assert not any(part in message for part in _parts(secret)), message


def test_a_line_that_the_reading_cut_is_left_out(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("skein_drivers_mcp.stdio.MAX_READ", 20)
    message = _ended(tmp_path, f"it said {OWN}|the end", monkeypatch)
    assert message.endswith(": the end")


def _cuts(tree: ast.AST) -> list[int]:
    """The lines that shorten a text to a fixed length, or write the dots of a cut."""
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Slice):
            for end in (node.lower, node.upper):
                end = end.operand if isinstance(end, ast.UnaryOp) else end
                if isinstance(end, ast.Name) and end.id.startswith(("MAX_", "LIMIT")):
                    found.append(end.lineno)
                if isinstance(end, ast.Constant) and isinstance(end.value, int) and end.value > 99:
                    found.append(end.lineno)
        elif isinstance(node, ast.BinOp) and ast.unparse(node.right) == "'...'":
            found.append(node.lineno)
    return found


def test_no_driver_cuts_a_text_by_itself() -> None:
    for path in sorted((ROOT / "packages").glob("*/src/**/*.py")):
        name = path.relative_to(ROOT / "packages").as_posix()
        lines = _cuts(ast.parse(path.read_text(encoding="utf-8")))
        assert not lines or name in MAY_CUT, f"{name}:{lines}: use self.excerpt(text)"


@pytest.mark.parametrize("code", ["t[:MAX_MESSAGE]", "t[-MAX_SAID:]", "t[:300]", "t + '...'"])
def test_the_search_for_cuts_finds_them(code: str) -> None:
    assert _cuts(ast.parse(code)) == [1]
