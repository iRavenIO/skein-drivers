"""The graphql driver: queries and mutations of any GraphQL API."""

from skein_drivers_graphql.contract import GraphQL
from skein_drivers_graphql.driver import GraphQLApi

SKEIN_INTERFACE = 1
__version__ = "0.1.3"

__all__ = ["GraphQL", "GraphQLApi", "SKEIN_INTERFACE", "__version__"]
