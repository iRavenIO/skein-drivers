"""Every capability with its flag. A wrong flag makes the core repeat a call that must not be
repeated: read a change of this table with care."""

from skein_drivers_bookshop import Bookshop
from skein_drivers_openapi import flags

FLAGS = {
    "list_books": "read_only",
    "get_book": "read_only",
    "create_order": "",
    "cancel_order": "idempotent",
    "api_get": "read_only",
    "api_head": "read_only",
    "api_download": "idempotent",
    "api_put": "idempotent",
    "api_delete": "idempotent",
    "api_post": "",
    "api_patch": "",
}


def test_the_flag_of_every_capability() -> None:
    assert flags(Bookshop) == FLAGS
