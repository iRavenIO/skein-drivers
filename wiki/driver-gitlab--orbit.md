# Driver `gitlab`: Orbit

[All groups](driver-gitlab.md)

## Capabilities

### `post_orbit_query(body: dict[str, typing.Any]) -> Any`

Execute a query.

`POST /api/v4/orbit/query`

- Flags: neither
- A step that uses it is safe: no

### `post_orbit_query_by_name(name: str, body: dict[str, typing.Any] | None = None) -> Any`

Execute a named query.

`POST /api/v4/orbit/query/{name}`

- Flags: neither
- A step that uses it is safe: no

### `post_orbit_context(body: dict[str, typing.Any]) -> Any`

Get entity context.

`POST /api/v4/orbit/context`

- Flags: neither
- A step that uses it is safe: no

### `get_orbit_skills() -> Any`

List deployed Orbit skills.

`GET /api/v4/orbit/skills`

- Flags: read-only
- A step that uses it is safe: yes

### `get_orbit_skills_by_name(name: str) -> Any`

Retrieve a deployed Orbit skill.

`GET /api/v4/orbit/skills/{name}`

- Flags: read-only
- A step that uses it is safe: yes

### `get_orbit_skills_by_path(name: str, path: str) -> Any`

Retrieve a deployed Orbit skill file.

`GET /api/v4/orbit/skills/{name}/{path}`

- Flags: read-only
- A step that uses it is safe: yes
