"""Which operations a GraphQL document holds. The code is in `skein-drivers-openapi`, because
the drivers of services with GraphQL need it too; it does no I/O, so the contract may use it."""

from skein_drivers_openapi.document import check, operations

__all__ = ["check", "operations"]
