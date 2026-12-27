"""`GraphQLApi`: GraphQL over HTTP, on the runtime of `skein-drivers-openapi`
(docs/graphql.md)."""

from __future__ import annotations

from typing import Any

from skein import setting

from skein_drivers_graphql.contract import GraphQL
from skein_drivers_openapi import OpenApiDriver, RequestConfig, graphql

VERSION = "0.1.1"


class GraphQLConfig(RequestConfig):
    """The settings: those of one request."""

    base_url: str = setting(
        doc="The address of the GraphQL API, for example https://api.example.com/graphql."
    )
    user_agent: str = setting(
        f"skein-drivers-graphql/{VERSION}", doc="The name the service sees in User-Agent."
    )


class GraphQLApi(GraphQL, OpenApiDriver):
    """Calls a GraphQL API."""

    class Config(GraphQLConfig):
        pass

    def query(self, document: str, variables: dict[str, Any] | None = None) -> Any:
        return self._ask(document, variables)

    def mutate(self, document: str, variables: dict[str, Any] | None = None) -> Any:
        return self._ask(document, variables)

    def _ask(self, document: str, variables: dict[str, Any] | None) -> Any:
        return graphql.ask(self, self._base(), document, variables)
