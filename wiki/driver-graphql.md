# Driver `graphql`

Ask any GraphQL API, and change what it holds.

Package `skein-drivers-graphql` · interface 1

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

## Capabilities

### `query(document: str, variables: dict[str, typing.Any] | None = None) -> Any`

The `data` of the answer to a query. A document with a mutation is refused.

- Flags: read-only
- A step that uses it is safe: yes

### `mutate(document: str, variables: dict[str, typing.Any] | None = None) -> Any`

Run a mutation and give the `data` of its answer. Doing it twice can change
things twice.

- Flags: neither
- A step that uses it is safe: no

## Implementations

### `GraphQLApi`

Calls a GraphQL API.

```toml
[drivers.graphql]
use = "skein_drivers_graphql.driver:GraphQLApi"
```

Install: `uv add "skein-drivers-graphql @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/graphql"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | The address of the GraphQL API, for example https://api.example.com/graphql. | `base_url` | `SKEIN_DRIVERS__GRAPHQL__BASE_URL` |
| `token` | str \| None | null | yes | The token. With basic: name:password. Not needed with auth none. | none: environment only | `SKEIN_DRIVERS__GRAPHQL__TOKEN` |
| `ca_file` | str \| None | null | no | A file with certificates that are trusted beside the public ones. | `ca_file` | `SKEIN_DRIVERS__GRAPHQL__CA_FILE` |
| `client_certificate` | str \| None | null | no | A file with the certificate that shows the server who asks. | `client_certificate` | `SKEIN_DRIVERS__GRAPHQL__CLIENT_CERTIFICATE` |
| `client_key` | str \| None | null | yes | The key of client_certificate, as text. None: it is in that file. | none: environment only | `SKEIN_DRIVERS__GRAPHQL__CLIENT_KEY` |
| `auth` | str | "bearer" | no | bearer, basic, header:<name> or none. | `auth` | `SKEIN_DRIVERS__GRAPHQL__AUTH` |
| `timeout` | float | 30.0 | no | Seconds without an answer before a request gives up. | `timeout` | `SKEIN_DRIVERS__GRAPHQL__TIMEOUT` |
| `max_answer_mb` | int | 64 | no | An answer above this many MB is refused, so that it does not fill the memory. | `max_answer_mb` | `SKEIN_DRIVERS__GRAPHQL__MAX_ANSWER_MB` |
| `user_agent` | str | "skein-drivers-graphql/0.1.1" | no | The name the service sees in User-Agent. | `user_agent` | `SKEIN_DRIVERS__GRAPHQL__USER_AGENT` |

## Example fake script

```yaml
# A fake script for the GraphQL contract: scripted answers, no network.
samples:
  query:
    document: "query Book($id: ID!) { book(id: $id) { title } }"
    variables: {id: "7"}
  mutate:
    document: "mutation Rename($id: ID!) { rename(id: $id) { title } }"
    variables: {id: "7"}
answers:
  query:
    book: {title: "Moby-Dick"}
  mutate:
    rename: {title: "The Whale"}
```
