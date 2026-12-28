"""A service that is not ours cannot move the cursor or change colours in an error."""

from __future__ import annotations

import re
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_s3 import S3Files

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


@contextmanager
def serving(status: int, body: bytes) -> Iterator[str]:
    """A server on this machine that gives this answer to every request."""

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_: Any) -> None:
            pass

        def do_GET(self) -> None:
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        do_POST = do_GET

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, args=(0.05,), daemon=True).start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()


# XML 1.0 has no ESC, BEL and NUL, so an error of a store cannot hold them.
XML = "<Error><Code>Nope</Code><Message>{}</Message></Error>"
READABLE = HOSTILE.replace("\x1b", "").replace("\x07", "").replace("\x00", "")


def test_the_message_of_the_store(tmp_path: Path) -> None:
    environ = {"AWS_ACCESS_KEY_ID": "made-up", "AWS_SECRET_ACCESS_KEY": "made-up-secret"}
    environ = {f"SKEIN_DRIVERS__FILES__{k.removeprefix('AWS_')}": v for k, v in environ.items()}
    with serving(400, XML.format(READABLE).encode()) as url:
        settings = {"region": "us-east-1", "endpoint_url": url, "addressing_style": "path"}
        files = driver_for_test(S3Files, root=tmp_path, settings=settings, environ=environ)
        with pytest.raises(DriverError) as error:
            files.list("s3://bucket/*")
    safe(error.value.message)
