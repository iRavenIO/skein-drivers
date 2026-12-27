"""The contract: a query and a mutation. No I/O, no HTTP package."""

from typing import Any

from skein import Driver, capability

from skein_drivers_graphql.document import check


class GraphQL(Driver):
    """Ask any GraphQL API, and change what it holds."""

    @capability(read_only=True)
    def query(self, document: str, variables: dict[str, Any] | None = None) -> Any:
        """The `data` of the answer to a query. A document with a mutation is refused."""
        raise NotImplementedError

    @capability()
    def mutate(self, document: str, variables: dict[str, Any] | None = None) -> Any:
        """Run a mutation and give the `data` of its answer. Doing it twice can change
        things twice."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        check(params["document"], reads=capability == "query", other="mutate")
