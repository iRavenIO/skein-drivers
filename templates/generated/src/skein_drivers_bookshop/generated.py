"""Written by `python -m skein_drivers_openapi.generate`: change the choice in
`vendor/VERSION` or the description, not this file."""

# ruff: noqa: E501, E741

from typing import Any, ClassVar

from skein import Driver, capability


class Bookshop(Driver):
    """Bookshop API, version 1.0.

    4 operations, by tag, and a raw call for each method:

    - books: list_books, get_book
    - orders: create_order, cancel_order
    """

    server: ClassVar[str] = "https://api.bookshop.example/v1"

    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "list_books": {
            "method": "GET",
            "path": "/books",
            "params": {
                "subject": "query subject",
                "page": "query page",
                "per_page": "query per_page",
            },
        },
        "get_book": {"method": "GET", "path": "/books/{isbn}", "params": {"isbn": "path isbn"}},
        "create_order": {"method": "POST", "path": "/orders", "body": "application/json"},
        "cancel_order": {"method": "DELETE", "path": "/orders/{id}", "params": {"id": "path id"}},
    }

    @capability(read_only=True)
    def list_books(
        self, subject: str | None = None, page: int | None = None, per_page: int | None = None
    ) -> Any:
        """The books of the shop.

        `GET /books`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def get_book(self, isbn: str) -> Any:
        """One book.

        `GET /books/{isbn}`
        """
        raise NotImplementedError

    @capability()
    def create_order(self, body: dict[str, Any]) -> Any:
        """Order a book.

        `POST /orders`
        """
        raise NotImplementedError

    @capability(idempotent=True)
    def cancel_order(self, id: int) -> Any:
        """Cancel an order.

        `DELETE /orders/{id}`
        """
        raise NotImplementedError

    @capability(read_only=True)
    def api_get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Send one `GET` request to any path."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_head(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Send one `HEAD` request to any path."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_put(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `PUT` request to any path."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_delete(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `DELETE` request to any path."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `POST` request to any path."""
        raise NotImplementedError

    @capability()
    def api_patch(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `PATCH` request to any path."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_download(
        self, path: str, to: str, query: dict[str, Any] | None = None, sha256: str | None = None
    ) -> Any:
        """Save what `api_get` would read into the file `to`, and give its `path`, `size` and
        `sha256`. A relative `to` stays in the project's folder.
        """
        raise NotImplementedError
