# Driver `github`: dependency-graph

[All groups](driver-github.md)

## Capabilities

### `dependency_graph_diff_range(owner: str, repo: str, basehead: str, name: str | None = None) -> Any`

Get a diff of the dependencies between commits.

`GET /repos/{owner}/{repo}/dependency-graph/compare/{basehead}`

- Flags: read-only
- A step that uses it is safe: yes

### `dependency_graph_export_sbom(owner: str, repo: str) -> Any`

Export a software bill of materials (SBOM) for a repository. Deprecated.

`GET /repos/{owner}/{repo}/dependency-graph/sbom`

- Flags: read-only
- A step that uses it is safe: yes

### `dependency_graph_fetch_sbom_report(owner: str, repo: str, sbom_uuid: str) -> Any`

Fetch a software bill of materials (SBOM) for a repository.

`GET /repos/{owner}/{repo}/dependency-graph/sbom/fetch-report/{sbom_uuid}`

- Flags: read-only
- A step that uses it is safe: yes

### `dependency_graph_generate_sbom_report(owner: str, repo: str) -> Any`

Request generation of a software bill of materials (SBOM) for a repository.

`GET /repos/{owner}/{repo}/dependency-graph/sbom/generate-report`

Not safe to repeat.

- Flags: neither
- A step that uses it is safe: no

### `dependency_graph_create_repository_snapshot(owner: str, repo: str, body: dict[str, typing.Any]) -> Any`

Create a snapshot of dependencies for a repository.

`POST /repos/{owner}/{repo}/dependency-graph/snapshots`

- Flags: neither
- A step that uses it is safe: no
