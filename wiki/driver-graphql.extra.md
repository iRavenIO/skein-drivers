## How to use

```toml
# skein.toml
[drivers.graphql]
use = "skein_drivers_graphql:GraphQLApi"
```

```yaml
# config/drivers/graphql.yaml
base_url: https://api.example.com/graphql
```

The token comes from the environment: `SKEIN_DRIVERS__GRAPHQL__TOKEN`. Documents, errors and settings: [docs/graphql.md](../docs/graphql.md).
