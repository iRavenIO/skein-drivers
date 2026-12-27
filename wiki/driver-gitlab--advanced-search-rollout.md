# Driver `gitlab`: Advanced search rollout

[All groups](driver-gitlab.md)

## Capabilities

### `put_elasticsearch_indexed_namespaces_rollout(body: dict[str, typing.Any]) -> Any`

Rollout namespaces to be indexed up to n%.

`PUT /api/v4/elasticsearch_indexed_namespaces/rollout`

- Flags: idempotent
- A step that uses it is safe: yes

### `put_elasticsearch_indexed_namespaces_rollback(body: dict[str, typing.Any]) -> Any`

Rollback namespaces to be indexed down to n%.

`PUT /api/v4/elasticsearch_indexed_namespaces/rollback`

- Flags: idempotent
- A step that uses it is safe: yes
